# Omona · Datos MX

**Official Mexican public data on companies and institutions, for AI agents. Free, no key.**
Datos públicos oficiales de México sobre empresas e instituciones, para agentes de IA. Gratis y sin llave.
([Español abajo](#español))

- MCP connector (Streamable HTTP, no auth): `https://omona.tech/datos/mcp`
- Web: https://omona.tech/datos · REST API: https://omona.tech/datos/openapi.json · Guide for models: https://omona.tech/datos/llms.txt
- Registry name: `tech.omona/datos-mx`

This repository holds the public description of the service: what it serves, how to connect it, the source list and
the licenses. It does not contain the loading code or raw data.

## What it is
84 official Mexican sources (about 7 million rows) on companies and institutions: SAT tax lists (69, 69-B, 69-B Bis),
federal procurement, the Diario Oficial de la Federación index, INEGI's business directory (DENUE), CNBV sanctions
and banking figures, PROFECO, COFEPRIS, SEMARNAT, the federal budget, the Superior Audit Office and more. Full list
with cut-off dates and licenses: [FUENTES.md](FUENTES.md).

- **Companies and institutions only.** No private individuals: a 13-character personal RFC is rejected, and sources
  or columns with personal data are not served.
- **Every answer cites** its source, cut-off date, license and official link, plus notes on what the data does not mean.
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
Each source keeps the license of its institution. On 12-Dec-2026: 45 of 84 are Mexican government open data (Decreto
de Datos Abiertos, DOF 20-feb-2015, which only asks to cite the source), 2 are CC BY 4.0, INEGI uses its Términos de
Libre Uso, 13 have other published terms, and 23 have no explicit open license (public by law; each one says so). The license of every source is in [FUENTES.md](FUENTES.md) and in every
answer. The text and configuration in this repository: [MIT](LICENSE).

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

**Qué es:** 84 fuentes oficiales de México (cerca de 7 millones de registros) sobre empresas e instituciones: listas
del SAT (69, 69-B, 69-B Bis), compras públicas federales, índice del Diario Oficial de la Federación, directorio de
empresas del INEGI (DENUE), sanciones y cifras de la CNBV, PROFECO, COFEPRIS, SEMARNAT, presupuesto federal,
Auditoría Superior de la Federación y más. Lista completa con corte y licencia: [FUENTES.md](FUENTES.md).

- **Solo empresas e instituciones**, nunca personas físicas (un RFC de 13 caracteres se rechaza).
- **Cada respuesta cita** fuente, fecha de corte, licencia y liga oficial, con avisos de lo que el dato no significa.
- **Solo lectura**, 5 herramientas: `empresa`, `listar_fuentes`, `describir_fuente`, `consultar`, `buscar`. Tope: 60 llamadas por minuto.

**Conectarlo:** en Claude, Ajustes → Conectores → Agregar conector personalizado → pega `https://omona.tech/datos/mcp`. En Claude Code:
`claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp`. En ChatGPT: Ajustes → Apps y conectores → Avanzado →
Modo desarrollador → Crear, con la URL y sin autenticación. En Cursor o VS Code, el bloque `mcp.json` de arriba.

**Preguntas que sí devuelven algo:** ¿La empresa con RFC AGT220413PIA está en el 69-B del SAT? · ¿Abengoa México está
en concurso mercantil? · Dame empresas con situación «Definitivo» en el 69-B · ¿Qué contratos de adhesión tiene HSBC
México ante PROFECO? · ¿Qué ha publicado el DOF sobre datos abiertos?

**No es fuente oficial.** Omona no es parte del gobierno. Confirma en la liga oficial antes de decidir. No aparecer en
una fuente no prueba nada.

**Correcciones:** victor@omona.tech o un issue en este repositorio, con el slug de la fuente y la liga oficial.
