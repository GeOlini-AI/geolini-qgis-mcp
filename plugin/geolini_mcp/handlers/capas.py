from qgis.core import Qgis, QgsProject

TIPOS = {
    Qgis.LayerType.Vector: "vector",
    Qgis.LayerType.Raster: "raster",
}

GEOMETRIAS = {
    Qgis.GeometryType.Point: "punto",
    Qgis.GeometryType.Line: "linea",
    Qgis.GeometryType.Polygon: "poligono",
}


def ficha_capa(capa):
    """Convierte una capa de QGIS en el dict del protocolo. La reutilizan otros handlers."""
    es_vector = capa.type() == Qgis.LayerType.Vector
    return {
        "id": capa.id(),
        "nombre": capa.name(),
        "tipo": TIPOS.get(capa.type(), "otro"),
        "geometria": GEOMETRIAS.get(capa.geometryType()) if es_vector else None,
        "crs": capa.crs().authid(),
        "elementos": capa.featureCount() if es_vector else None,
    }


def listar_capas():
    """Devuelve las capas en el mismo orden que el panel de capas."""
    raiz = QgsProject.instance().layerTreeRoot()
    capas = [nodo.layer() for nodo in raiz.findLayers()]
    return {"capas": [ficha_capa(capa) for capa in capas if capa is not None]}
