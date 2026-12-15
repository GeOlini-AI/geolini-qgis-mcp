from qgis.core import QgsMessageLog, Qgis


def log(mensaje, nivel=Qgis.Info):
    QgsMessageLog.logMessage(mensaje, "Geolini MCP", level=nivel)