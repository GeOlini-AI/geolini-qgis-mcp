from qgis.PyQt.QtWidgets import QAction
from qgis.core import QgsMessageLog, Qgis


def log(mensaje, nivel=Qgis.Info):
    QgsMessageLog.logMessage(mensaje, "Geolini MCP", level=nivel)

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

    def al_alternar(self, activado):
        if activado:
            log("Servidor iniciado")
        else:
            log("Servidor detenido")

    def unload(self):
        # Paso 2: aquí detendremos self.servidor si está corriendo
        if self.action:
            self.iface.removePluginMenu("&Geolini MCP", self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action = None


