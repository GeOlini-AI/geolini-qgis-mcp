from qgis.core import QgsMessageLog, Qgis


def log(mensaje, nivel=Qgis.Info):
    QgsMessageLog.logMessage(mensaje, "Geolini MCP", level=nivel)

class ErrorComando(Exception):
    """Error esperado (Capa no existe, ruta invalida) con un mensaje para el modelo"""