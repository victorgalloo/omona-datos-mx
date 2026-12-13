#!/usr/bin/env python3
"""Regenera FUENTES.md pidiéndole `listar_fuentes` al conector público.
Uso: python3 generar_fuentes.py https://omona.tech/datos/mcp"""
import json, sys, urllib.request

url = sys.argv[1] if len(sys.argv) > 1 else "https://omona.tech/datos/mcp"
body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                   "params": {"name": "listar_fuentes", "arguments": {}}}).encode()
req = urllib.request.Request(url, data=body, headers={
    "content-type": "application/json", "accept": "application/json, text/event-stream",
    "user-agent": "omona-datos-mx-readme"})
with urllib.request.urlopen(req, timeout=60) as r:
    d = json.loads(r.read())
txt = "".join(c.get("text", "") for c in d["result"]["content"])
t = json.loads(txt[txt.find("{"):])
fs = sorted(t["fuentes"], key=lambda f: (f.get("institucion", ""), f["slug"]))
total = sum(f.get("filas") or 0 for f in fs)


def cel(s):
    return str(s or "").replace("|", "/").replace("\n", " ").strip()


out = [f"# Fuentes ({len(fs)} servidas, {total:,} filas)", "",
       f"Generado de `listar_fuentes` en {url}. Corte más reciente: {max(f.get('corte','') for f in fs)}.",
       "Cada fuente conserva la licencia de su institución; Omona no agrega restricciones.", "",
       "| Fuente (slug) | Qué es | Institución | Corte | Filas | Licencia | Liga oficial |",
       "| --- | --- | --- | --- | ---: | --- | --- |"]
for f in fs:
    out.append(f"| `{f['slug']}` | {cel(f.get('nombre'))} | {cel(f.get('institucion'))} | {cel(f.get('corte'))} | "
               f"{(f.get('filas') or 0):,} | {cel(f.get('licencia'))} | {cel(f.get('liga_oficial'))} |")
no = t.get("fuentes_no_servidas") or []
if no:
    out += ["", f"## No servidas hoy ({len(no)})", "",
            "Cargadas pero fuera del servicio (personas físicas, licencia por aclarar u otro motivo):", ""]
    for f in no:
        out.append(f"- `{f['slug'] if isinstance(f, dict) else f}`" +
                   (f" — {cel(f.get('motivo'))}" if isinstance(f, dict) and f.get("motivo") else ""))
open("FUENTES.md", "w").write("\n".join(out) + "\n")
print(len(fs), "fuentes,", total, "filas")
