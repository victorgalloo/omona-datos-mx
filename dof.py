"""Resumen de una página del índice del DOF, sin descargar el texto íntegro."""
import argparse
import json
from datetime import date
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://omona.tech/datos/"


def consultar(fecha, limite):
    params = urlencode(dict(fecha=fecha, limite=limite, pagina=1))
    req = Request(BASE + "v1/dof-indice/dof_publicaciones?" + params,
                  headers={"User-Agent": "omona-datos-mx-example"})
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def resumen(datos, fecha):
    filas = datos.get("filas") if isinstance(datos, dict) else None
    if not isinstance(filas, list) or datos.get("filtros") != {"fecha": fecha}:
        raise ValueError("Respuesta sin filas o sin el filtro solicitado")
    if any(not isinstance(f, dict) or f.get("fecha") != fecha for f in filas):
        raise ValueError("Fecha no verificable en la página")
    total = datos.get("total")
    if type(total) is not int or total < len(filas) or (total and not filas):
        raise ValueError("Total ausente o incompatible con la primera página")
    print(f"DOF {fecha} | corte: {datos.get('corte') or 'sin dato'}")
    print(datos.get("liga_oficial") or "Sin enlace de origen")
    if not filas:
        print("Sin coincidencias en este índice; no descarta publicaciones.")
        return
    alcance = "parcial" if len(filas) < total else "completa para el filtro"
    print(f"Página 1: {len(filas)} de {total} ({alcance})")
    faltan = sum(not str(f.get("titulo") or "").strip() for f in filas)
    print(f"Sin título en esta página: {faltan}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fecha", type=date.fromisoformat)
    parser.add_argument("--limite", type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.limite <= 100:
        parser.error("--limite: 1–100")
    fecha = args.fecha.isoformat()
    try:
        resumen(consultar(fecha, args.limite), fecha)
    except HTTPError as exc:
        if exc.code == 429:
            raise SystemExit("HTTP 429: espera antes de volver a consultar.") from None
        raise SystemExit(f"HTTP {exc.code}: consulta fallida.") from None
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Consulta fallida: {exc}") from None


if __name__ == "__main__":
    main()
