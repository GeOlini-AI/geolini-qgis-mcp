import json
import socket
import sys

HOST = "127.0.0.1"
PUERTO = 9876


def enviar_texto(texto):
    """Manda una línea cruda y devuelve la respuesta como dict."""
    with socket.create_connection((HOST, PUERTO), timeout=5) as s:
        s.sendall((texto + "\n").encode("utf-8"))

        # La respuesta puede llegar en pedazos: juntamos hasta ver el \n
        buffer = b""
        while not buffer.endswith(b"\n"):
            trozo = s.recv(4096)
            if not trozo:  # el servidor cerró sin responder
                raise ConnectionError("El plugin cerró la conexión sin responder")
            buffer += trozo

    return json.loads(buffer.decode("utf-8"))


def enviar(comando, params=None, id_="1"):
    """Arma una petición según el protocolo y la envía."""
    peticion = {"id": id_, "comando": comando, "params": params or {}}
    return enviar_texto(json.dumps(peticion, ensure_ascii=False))


if __name__ == "__main__":
    comando = sys.argv[1] if len(sys.argv) > 1 else "ping"
    respuesta = enviar(comando)
    print(json.dumps(respuesta, indent=2, ensure_ascii=False))