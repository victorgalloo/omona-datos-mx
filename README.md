# Omona · Datos MX

**Public data on companies and institutions in Mexico, for AI agents. Free, no key.**
Datos públicos sobre empresas e instituciones de México, para agentes de IA. Gratis y sin llave.
([Español abajo](#español))

- MCP connector (Streamable HTTP, no auth): `https://omona.tech/datos/mcp`
- Web: https://omona.tech/datos · REST API: https://omona.tech/datos/openapi.json · Guide for models: https://omona.tech/datos/llms.txt
- Registry name: `tech.omona/datos-mx`

This repository holds the public description of the service: what it serves, how to connect it, the source list and
the licenses. It does not contain the loading code or raw data.

## What it is
As of 2026-12-12, Datos MX serves **10,131,639 rows from 123 sources**. These are rows, not unique companies.
The [live catalog](https://omona.tech/datos/v1/fuentes) includes government data, Wikidata and profiles compiled by Omona.

Coverage includes SAT tax lists (69, 69-B, 69-B Bis),
federal procurement, the Diario Oficial de la Federación index, INEGI's business directory (DENUE), CNBV sanctions
and banking figures, PROFECO, COFEPRIS, SEMARNAT, the federal budget, the Superior Audit Office and more. Full list
with cut-off dates and licenses: [FUENTES.md](FUENTES.md).

- **Companies and institutions only.** No private individuals: a 13-character personal RFC is rejected, and sources
  or columns with personal data are not served.
- **Source details** include the cut-off date, licensing information, a source link when available and notes on how to interpret the data.
- **Read-only.** 5 tools, all `readOnlyHint: true`. Limit: 60 calls per minute.

| Tool | Use it for |
| --- | --- |
| `empresa` | Everything all sources know about one company, by RFC (12 characters) or company name |
| `listar_fuentes` | See every loaded source: institution, cut-off, rows, license, tables |
| `describir_fuente` | Tables, columns, filterable columns, examples and caveats of one source |
| `consultar` | Rows of one table with `column = value` filters, paginated |
| `buscar` | Full-text search across sources (company names, DOF titles, catalogs) |

## Connect
**Claude (web, desktop):** Settings → Connectors → Add custom connector → paste `https://omona.tech/datos/mcp`.

**Claude Code:**
```bash
claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp
```

**ChatGPT:** Settings → Apps & Connectors → Advanced → Developer mode → Create → URL `https://omona.tech/datos/mcp`, no authentication.

**Cursor / VS Code / any client that reads `mcp.json`:**
```json
{ "mcpServers": { "omona-datos-mx": { "url": "https://omona.tech/datos/mcp" } } }
```

## Questions that return data
1. Is the company with RFC AGT220413PIA on the SAT 69-B list?
2. Is Abengoa México in bankruptcy proceedings (concurso mercantil)?
3. List companies with a definitive status on the SAT 69-B list.
4. Which adhesion contracts does HSBC México have registered with PROFECO?
5. What has the Diario Oficial published about open data (datos abiertos)?

## Licenses
Each source has its own terms. Some do not specify an open license. Check the entry in [FUENTES.md](FUENTES.md)
before reusing the data. [MIT](LICENSE) applies only to the text and configuration in this repository, not to the data.

## Not an official source
Omona is not part of the Mexican government. This service republishes public data and can lag behind or contain
loading errors. It does not replace the official source: confirm there before making a decision. Not appearing in a
source proves nothing; it only means that file did not include the company on that cut-off date.

## Corrections and contact
Wrong or outdated data, or a source you want added: **victor@omona.tech** or an issue in this repository. Include the
source slug and the official link. Privacy: https://omona.tech/privacidad

---

## Español

Conector MCP (Streamable HTTP, sin autenticación): `https://omona.tech/datos/mcp` · Página: https://omona.tech/datos · API REST:
https://omona.tech/datos/openapi.json

**Qué es:** al corte del 2026-12-12, Datos MX ofrece **10,131,639 filas de 123 fuentes**. El total cuenta filas, no empresas únicas.
El [catálogo en vivo](https://omona.tech/datos/v1/fuentes) incluye datos de gobierno, Wikidata y fichas elaboradas por Omona.

Puedes consultar listas del SAT (69, 69-B, 69-B Bis), compras públicas federales, índice del Diario Oficial de la Federación, directorio de
empresas del INEGI (DENUE), sanciones y cifras de la CNBV, PROFECO, COFEPRIS, SEMARNAT, presupuesto federal,
Auditoría Superior de la Federación y más. Lista completa con corte y licencia: [FUENTES.md](FUENTES.md).

- **Solo empresas e instituciones**, nunca personas físicas (un RFC de 13 caracteres se rechaza).
- **Por fuente** se indica la fecha de corte, la información de licencia, la liga de origen cuando está disponible y avisos para interpretar los datos.
- **Solo lectura**, 5 herramientas: `empresa`, `listar_fuentes`, `describir_fuente`, `consultar`, `buscar`. Tope: 60 llamadas por minuto.

**Conectarlo:** en Claude, Ajustes → Conectores → Agregar conector personalizado → pega `https://omona.tech/datos/mcp`. En Claude Code:
`claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp`. En ChatGPT: Ajustes → Apps y conectores → Avanzado →
Modo desarrollador → Crear, con la URL y sin autenticación. En Cursor o VS Code, el bloque `mcp.json` de arriba.

**Preguntas que sí devuelven algo:** ¿La empresa con RFC AGT220413PIA está en el 69-B del SAT? · ¿Abengoa México está
en concurso mercantil? · Dame empresas con situación «Definitivo» en el 69-B · ¿Qué contratos de adhesión tiene HSBC
México ante PROFECO? · ¿Qué ha publicado el DOF sobre datos abiertos?

**Licencias:** cada fuente conserva sus condiciones de uso. Algunas no indican una licencia abierta. Consulta la ficha en
[FUENTES.md](FUENTES.md) antes de reutilizar los datos. La licencia [MIT](LICENSE) solo cubre el texto y la configuración
de este repositorio, no los datos.

**No es fuente oficial.** Omona no es parte del gobierno. Confirma en la liga oficial antes de decidir. No aparecer en
una fuente no prueba nada.

**Correcciones:** victor@omona.tech o un issue en este repositorio, con el slug de la fuente y la liga oficial.
