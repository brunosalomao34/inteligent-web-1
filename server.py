"""API REST de IMC + frontend estático, usando apenas a biblioteca padrão.

POST /api/imc  {"peso": 70, "altura": 1.75}
GET  /api/imc?peso=70&altura=1.75
"""
import json
import mimetypes
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from imc import calcular_imc, classificar

STATIC = Path(__file__).parent / "static"


def processar(peso, altura):
    try:
        peso = float(str(peso).replace(",", "."))
        altura = float(str(altura).replace(",", "."))
    except (TypeError, ValueError):
        raise ValueError("peso e altura devem ser numéricos")
    if altura > 3:  # aceita altura em centímetros (ex.: 175)
        altura /= 100
    imc = calcular_imc(peso, altura)
    return {"peso": peso, "altura": altura,
            "imc": round(imc, 2), "classificacao": classificar(imc)}


class Handler(BaseHTTPRequestHandler):
    def _json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/api/imc":
            q = parse_qs(url.query)
            try:
                return self._json(200, processar(q.get("peso", [None])[0],
                                                 q.get("altura", [None])[0]))
            except ValueError as e:
                return self._json(400, {"erro": str(e)})
        rel = "index.html" if url.path == "/" else url.path.lstrip("/")
        arq = (STATIC / rel).resolve()
        if STATIC.resolve() not in arq.parents or not arq.is_file():
            return self._json(404, {"erro": "não encontrado"})
        tipo = mimetypes.guess_type(arq.name)[0] or "application/octet-stream"
        dados = arq.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", f"{tipo}; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_POST(self):
        if urlparse(self.path).path != "/api/imc":
            return self._json(404, {"erro": "não encontrado"})
        try:
            tam = int(self.headers.get("Content-Length", 0))
            corpo = json.loads(self.rfile.read(tam) or b"{}")
            return self._json(200, processar(corpo.get("peso"), corpo.get("altura")))
        except (ValueError, AttributeError) as e:
            return self._json(400, {"erro": str(e)})


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f"Servidor em http://localhost:{porta}")
    ThreadingHTTPServer(("", porta), Handler).serve_forever()
