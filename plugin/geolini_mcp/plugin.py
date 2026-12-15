from qgis.PyQt.QtWidgets import QAction
from qgis.core import Qgis

from .servidor_socket import ServidorSocket
from .utilidades import log


def procesar_eco(peticion):
    """Temporal: devuelve lo que recibe. Lo reemplaza el despachador en el paso 3."""
    return {"id": peticion.get("id"), "ok": True, "resultado": {"eco": peticion}}


class GeoliniMCP:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.servidor = None

    def initGui(self):
        self.action = QAction("Servidor MCP", self.iface.mainWindow())
        self.action.setCheckable(True)
        self.action.toggled.connect(self.al_alternar)

        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("&Geolini MCP", self.action)

    def avisar(self, mensaje, nivel=Qgis.Info):
        """Aviso visible arriba del mapa + registro en el log."""
        self.iface.messageBar().pushMessage("Geolini MCP", mensaje, level=nivel, duration=5)
        log(mensaje, nivel)

    def al_alternar(self, activado):
        if activado:
            self.servidor = ServidorSocket(procesar_eco)
            if self.servidor.iniciar():
                self.avisar("Servidor iniciado en el puerto 9876")
            else:
                self.servidor = None
                self.avisar("No se pudo iniciar el servidor (revisa el log)", Qgis.Critical)
                self.action.setChecked(False)
        else:
            self._detener_servidor()

    def _detener_servidor(self):
        if self.servidor:
            self.servidor.detener()
            self.servidor = None

    def unload(self):
        try:
            self._detener_servidor()
        finally:
            if self.action:
                self.iface.removePluginMenu("&Geolini MCP", self.action)
                self.iface.removeToolBarIcon(self.action)
                self.action = None