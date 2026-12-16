from qgis.core import Qgis
from qgis.utils import pluginMetadata


def ping():
    return {
        "version_plugin": pluginMetadata("geolini_mcp", "version"),
        "version_qgis": Qgis.QGIS_VERSION,
    }