# Omona · Datos MX

**Public data on companies and institutions in Mexico, for AI agents. Free, no key.**
Datos públicos sobre empresas e instituciones de México, para agentes de IA. Gratis y sin llave.
([Español abajo](#español))

[Prueba rápida / Quickstart](examples/verified-rfc/quickstart.py) · Python 3.9+ y / and curl · HTTPS

    git clone https://github.com/victorgalloo/omona-datos-mx.git
    cd omona-datos-mx
    python3 -IB examples/verified-rfc/quickstart.py

ES: ¿Cuándo se registró el LEI de esta empresa? El ejemplo envía un RFC corporativo público fijo a Omona (REST y MCP) y contrasta el identificador y el año de alta con GLEIF (CC0 1.0). Cita `citation`, `registration` y el corte `source_cut`. No es la fecha de constitución ni prueba de vigencia fiscal. Si falla, no concluyas nada.

EN: When was the company's LEI registered? The demo sends one fixed public corporate RFC to Omona (REST and MCP), then checks the identifiers and registration year against GLEIF (CC0 1.0). Cite `citation`, `registration` and snapshot date `source_cut`. This is not incorporation or proof of tax standing. Abstain on error.

[Kit para agentes / Agent kit](examples/verified-rfc/) · `python3 examples/verified-rfc/agent.py "$RFC"`

ES: Un RFC de persona moral → referencia histórica con fecha y enlace a [GLEIF](https://www.gleif.org/en/lei-data/global-lei-index). Sin coincidencia única, no elige. REST y MCP directos, sin llave.

EN: One corporate RFC → dated [GLEIF](https://www.gleif.org/en/lei-data/global-lei-index) reference. No unique match, no selection. Direct REST and MCP, no key.

[DENUE territorial](https://omona-denue.victor-3aa.workers.dev/) · [JSON](https://omona-denue.victor-3aa.workers.dev/v1/evolucion.json)

ES: Comparación de establecimientos entre mayo y noviembre de 2026 por entidad, zona salarial, sector y tamaño. Sin educación. Consulta estadística independiente; no añade empresas al catálogo ni está en MCP.

EN: Compare establishment counts in May and November 2026 by state, wage zone, sector and size. Education excluded. Separate statistical viewer, not additional companies or an MCP tool.

- MCP connector (Streamable HTTP, no auth): `https://omona.tech/datos/mcp`
- Web: https://omona.tech/datos · REST API: https://omona.tech/datos/openapi.json · Guide for models: https://omona.tech/datos/llms.txt
- Registry name: `tech.omona/datos-mx`

This repository holds the public description of the service: what it serves, how to connect it, the source list and
the licenses, plus a small Python example. It does not contain the loading code or raw data.

## Live coverage

[Claude & ChatGPT prompts · English / Español](examples/verified-rfc/README.md)

Start with `tools/list` or [OpenAPI](https://omona.tech/datos/openapi.json). `empresa` requires an exact corporate RFC. `buscar` finds candidates, not proof of identity. [Catalog](https://omona.tech/datos/v1/fuentes) counts and [FUENTES.md](FUENTES.md) describe metadata, not live query coverage. The legacy DOF script and generic table tools do not describe this interface. Coverage is partial. Never infer compliance, ownership or activity from presence or absence.

## Connect
**Claude (web, desktop):** Settings → Connectors → Add custom connector → paste `https://omona.tech/datos/mcp`.

**Claude Code:**
```bash
claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp
```

**ChatGPT:** Settings → Apps & Connectors → Advanced → Developer mode → Create → URL `https://omona.tech/datos/mcp`, no authentication.

**Cursor (`mcp.json`):**
```json
{ "mcpServers": { "omona-datos-mx": { "url": "https://omona.tech/datos/mcp" } } }
```

**VS Code (`.vscode/mcp.json`):**
```json
{ "servers": { "omona-datos-mx": { "type": "http", "url": "https://omona.tech/datos/mcp" } } }
```

## Licenses
Each source has its own terms. Some do not specify an open license. Check the entry in [FUENTES.md](FUENTES.md)
before reusing the data. [MIT](LICENSE) applies only to the code, text and configuration in this repository, not to the data.

## Not an official source
Omona is not part of the Mexican government. This service republishes public data and can lag behind or contain
loading errors. It does not replace the official source: confirm there before making a decision. Not appearing in a
source proves nothing; coverage can be partial.

## Corrections and contact
Wrong or outdated data, or a source you want added: **victor@omona.tech** or an issue in this repository. Include the
source slug and the official link. Privacy: https://omona.tech/privacidad

---

## Español

Conector MCP (Streamable HTTP, sin autenticación): `https://omona.tech/datos/mcp` · Página: https://omona.tech/datos · API REST:
https://omona.tech/datos/openapi.json

[Ejemplos para Claude y ChatGPT](examples/verified-rfc/README.md). Consulta `tools/list` o el esquema OpenAPI vigente. `empresa` exige RFC corporativo exacto. `buscar` ofrece candidatos, no acredita identidad. El [catálogo](https://omona.tech/datos/v1/fuentes) y FUENTES.md son metadatos, no cobertura consultable. El script del DOF y las herramientas genéricas anteriores no corresponden a esta interfaz. La cobertura es parcial.

**Conectarlo:** en Claude, Ajustes → Conectores → Agregar conector personalizado → pega `https://omona.tech/datos/mcp`. En Claude Code:
`claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp`. En ChatGPT: Ajustes → Apps y conectores → Avanzado →
Modo desarrollador → Crear, con la URL y sin autenticación. Para Cursor usa `mcpServers`; para VS Code, `servers` (ejemplos arriba).

**Licencias:** cada fuente conserva sus condiciones de uso. Algunas no indican una licencia abierta. Consulta la ficha en
[FUENTES.md](FUENTES.md) antes de reutilizar los datos. La licencia [MIT](LICENSE) solo cubre el código, el texto y la configuración
de este repositorio, no los datos.

**No es fuente oficial.** Omona no es parte del gobierno. Confirma en la liga oficial antes de decidir. No aparecer en
una fuente no prueba nada.

**Correcciones:** victor@omona.tech o un issue en este repositorio, con el slug de la fuente y la liga oficial.