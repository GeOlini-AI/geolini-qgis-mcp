from qgis.core import Qgis
import json

from qgis.PyQt.QtCore import QObject
from qgis.PyQt.QtNetwork import QTcpServer, QHostAddress

from .utilidades import log


class ServidorSocket(QObject):
    def __init__(self, procesar, puerto=9876, parent=None):
        super().__init__(parent)
        self.procesar = procesar          # función: dict -> dict
        self.puerto = puerto
        self.servidor = QTcpServer(self)  # 'self' como padre: vive y muere con este objeto
        self.servidor.newConnection.connect(self._nueva_conexion)
        self.clientes = []                # referencias para que Python no los destruya

    def iniciar(self):
        if self.servidor.listen(QHostAddress.LocalHost, self.puerto):
            log(f"Escuchando en 127.0.0.1:{self.puerto}")
            return True
        log(f"No se puede abrir el puerto {self.puerto}: {self.servidor.errorString()}", Qgis.Critical)
        return False


    def detener(self):
        for cliente in list(self.clientes):
            cliente.close()
        self.clientes.clear()
        self.servidor.close()
        log("Servidor detenido")

    def _nueva_conexion(self):
        while self.servidor.hasPendingConnections():
            socket = self.servidor.nextPendingConnection()
            self.clientes.append(socket)

            socket.readyRead.connect(lambda s=socket: self._leer(s))
            socket.disconnected.connect(lambda s=socket: self._desconectado(s))


    def _leer(self, socket):

        while socket.canReadLine():
            linea = bytes(socket.readLine()).decode("utf-8").strip()
            if not linea:
                continue
            respuesta = self._atender(linea)
            texto = json.dumps(respuesta, ensure_ascii=False) + "\n"
            socket.write(texto.encode("utf-8"))


    def _atender(self, linea):
        """Texto -> dict de respuesta. SIEMPRE devuelve un dict, nunca truena."""
        # 1) ¿Es JSON válido?
        try:
            peticion = json.loads(linea)
        except json.JSONDecodeError:
            return {"id": None, "ok": False, "error": "El mensaje no es JSON válido."}

        # 2) ¿Es un objeto? (alguien podría mandar una lista o un número)
        if not isinstance(peticion, dict):
            return {"id": None, "ok": False, "error": "La petición debe ser un objeto JSON."}

        # 3) Procesar, atrapando cualquier error del comando
        try:
            return self.procesar(peticion)
        except Exception as e:
            log(f"Error en '{peticion.get('comando')}': {e}", Qgis.Critical)
            return {"id": peticion.get("id"), "ok": False, "error": str(e)}

    def _desconectado(self, socket):
        if socket in self.clientes:
            self.clientes.remove(socket)
        socket.deleteLater()              # Qt lo libera cuando sea seguro