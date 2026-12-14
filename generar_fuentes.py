#!/usr/bin/env python3
"""Regenera FUENTES.md pidiéndole `listar_fuentes` al conector público.
Uso: python3 generar_fuentes.py https://omona.tech/datos/mcp"""
import json, re, sys, urllib.request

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
if not fs or len({f['slug'] for f in fs}) != len(fs):
    sys.exit("Catálogo vacío o con slugs repetidos")
total = sum(f["filas"] for f in fs)


def cel(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def liga(valor):
    if not valor or not valor.startswith(("https://", "http://")):
        return "(derivada; ver fuentes de origen)" if valor else ""
    if " " in valor:
        valor = re.sub(r"https?://[^\s)]+", r"<\g<0>>", valor)
    return cel(valor)


out = [f"# Fuentes ({len(fs)} servidas, {total:,} filas)", "",
       f"Corte del [catálogo](https://omona.tech/datos/v1/fuentes): {t['corte']}. También disponible con `listar_fuentes` en {url}.",
       "El total suma las filas de las fuentes servidas, no empresas únicas. Cada fuente tiene su propio corte y condiciones de uso.", "",
       "| Fuente (slug) | Qué es | Institución | Corte | Filas | Licencia | Liga de origen |",
       "| --- | --- | --- | --- | ---: | --- | --- |"]
for f in fs:
    out.append(f"| `{f['slug']}` | {cel(f.get('nombre'))} | {cel(f.get('institucion'))} | {cel(f.get('corte'))} | "
               f"{(f.get('filas') or 0):,} | {cel(f.get('licencia'))} | {liga(f.get('liga_oficial'))} |")
no = t.get("fuentes_no_servidas") or []
if no:
    out += ["", f"## No servidas en este corte ({len(no)})", "",
            "Estas fuentes no se incluyen en los totales de la tabla:", ""]
    for f in no:
        out.append(f"- `{f['slug'] if isinstance(f, dict) else f}`" +
                   (f" — {cel(f.get('motivo'))}" if isinstance(f, dict) and f.get("motivo") else ""))
open("FUENTES.md", "w").write("\n".join(out) + "\n")
print(len(fs), "fuentes,", total, "filas")
