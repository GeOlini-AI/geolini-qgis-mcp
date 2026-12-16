from .handlers import capas, sistema
from .utilidades import ErrorComando

COMANDOS = {
    "ping": sistema.ping,
    "listar_capas": capas.listar_capas,
}

def respuesta_ok(id_, resultado):
    return {"id": id_, "ok": True, "resultado": resultado}


def respuesta_error(id_, mensaje):
    return {"id": id_, "ok": False, "error": mensaje}


def despachar(peticion):
    id_ = peticion.get("id")
    comando = peticion.get("comando")
    params = peticion.get("params", {})

    if comando not in COMANDOS:
        return respuesta_error(id_, f"Comando '{comando}' no existe. Disponibles: {', '.join(sorted(COMANDOS))}")

    if not isinstance(params, dict):
        return respuesta_error(id_, "Parametros invalidos")

    handler = COMANDOS[comando]

    try:
        resultado = handler(**params)
        return respuesta_ok(id_, resultado)
    except ErrorComando as e:
        return respuesta_error(id_, str(e))
    except TypeError as e:
        return respuesta_error(id_, f"Parametros invalidos para {comando}: {str(e)}")