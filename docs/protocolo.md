# Protocolo plugin ↔ servidor

## Transporte
- localhost:5000
- Mensaje delimitado por lineas
- Con conexion reutilizable

## Formato general
- Petición: comando
- Respuesta exitosa: ¿qué campos?
- Respuesta de error: ¿qué campos? ¿Hay códigos de error o solo un mensaje?

## Comandos
### ping
- Params:
- Devuelve:

### listar_capas
- Params:
- Devuelve: (¿qué info de cada capa? nombre, tipo, CRS, nº de elementos…)

### cargar_capa
- Params: (ruta, nombre… ¿cómo sabe si es vector o ráster?)
- Devuelve:
- Errores posibles: (¿qué pasa si la ruta no existe?)

### buffer
- Params: (capa, distancia, ¿en qué unidades?, nombre de salida)
- Devuelve:
- Errores posibles: (¿y si la capa está en grados?)

### exportar_mapa
- Params: (ruta, tamaño, ¿qué extensión del mapa?)
- Devuelve: