def classFactory(iface):
  from .plugin import GeoliniMCP
  return GeoliniMCP(iface)
