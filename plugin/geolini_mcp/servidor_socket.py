import json

from qgis.PyQt.QtCore import QObject
from qgis.PyQt.QtNetwork import QTcpServer, QHostAddress

from .plugin import log  # o desde utilidades.py si lo moviste ahí


class ServidorSocket(QObject):
    def __init__(self, procesar, puerto=9876, parent=None):
        super().__init__(parent)
        self.procesar = procesar          # función: dict -> dict
        self.puerto = puerto
        self.servidor = QTcpServer(self)  # 'self' como padre: vive y muere con este objeto
        self.servidor.newConnection.connect(self._nueva_conexion)
        self.clientes = []                # referencias para que Python no los destruya

    def iniciar(self):
        # TODO: llamar a self.servidor.listen(QHostAddress.LocalHost, self.puerto)
        if self.servidor.listen(QHostAddress.LocalHost, self.puerto):
            log("Conectado a servidor")
        else:
            log("Servidor detenido")


    def detener(self):
        # TODO: cerrar cada socket de self.clientes (socket.close()), vaciar la lista
        # y cerrar el servidor (self.servidor.close()).
        for cliente in self.clientes:
            cliente.detener()
            self.clientes.remove(cliente)
        self.servidor.close()

    def _nueva_conexion(self):
        # TODO: mientras self.servidor.hasPendingConnections():
        #   socket = self.servidor.nextPendingConnection()
        #   agregarlo a self.clientes
        #   conectar socket.readyRead     -> self._leer(socket)
        #   conectar socket.disconnected  -> self._desconectado(socket)
        if self.servidor.hasPendingConnections():
            socket = self.servidor.nextPendingConnection()
            self.clientes.append(socket)


    def _leer(self, socket):
        # TODO: mientras socket.canReadLine():
        #   linea = bytes(socket.readLine()).decode("utf-8").strip()
        #   respuesta = self._atender(linea)
        #   escribir json.dumps(respuesta, ensure_ascii=False) + "\n", codificado en utf-8
        ...

    def _atender(self, linea):
        # TODO: 1) json.loads(linea); si falla (json.JSONDecodeError) devuelve
        #          {"id": None, "ok": False, "error": "Mensaje no es JSON válido"}
        #       2) llamar a self.procesar(peticion) dentro de try/except Exception;
        #          si truena, devuelve {"id": peticion.get("id"), "ok": False, "error": str(e)}
        # Este método SIEMPRE devuelve un dict. Nunca deja escapar una excepción.
        ...

    def _desconectado(self, socket):
        # TODO: quitar el socket de self.clientes y llamar socket.deleteLater()
        ...