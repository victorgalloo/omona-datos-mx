# Omona · Datos MX

**Public data on companies and institutions in Mexico, for AI agents. Free, no key.**
Datos públicos sobre empresas e instituciones de México, para agentes de IA. Gratis y sin llave.
([Español abajo](#español))

[Prueba rápida / Quickstart](examples/verified-rfc/quickstart.py) · Python 3.9+ y / and curl · HTTPS

    git clone https://github.com/victorgalloo/omona-datos-mx.git
    cd omona-datos-mx
    python3 -IB examples/verified-rfc/quickstart.py

ES: ¿Cuándo se registró el LEI de esta empresa? El ejemplo envía un RFC corporativo público fijo a Omona (REST y MCP) y contrasta el identificador y la fecha de alta con GLEIF (CC0 1.0). Cita `citation`, `registration` y el corte `source_cut`. No es la fecha de constitución ni prueba de vigencia fiscal. Si falla, no concluyas nada.

EN: When was the company's LEI registered? The demo sends one fixed public corporate RFC to Omona (REST and MCP), then checks the identifiers and registration date against GLEIF (CC0 1.0). Cite `citation`, `registration` and snapshot date `source_cut`. This is not incorporation or proof of tax standing. Abstain on error.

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

## What it is
As of 2026-12-16, Datos MX serves **10,141,416 rows from 142 sources**. These are rows, not unique companies.
An annual supplier record is not proof of a payment. USDOT and ROR records use separate identifiers; neither counts as an additional Mexican tax ID.
The [live catalog](https://omona.tech/datos/v1/fuentes) includes government data, Wikidata and profiles compiled by Omona.

Coverage includes SAT tax lists (69, 69-B, 69-B Bis),
federal procurement, the Diario Oficial de la Federación index, INEGI's business directory (DENUE), CNBV sanctions
and banking figures, PROFECO, COFEPRIS, SEMARNAT, the federal budget, the Superior Audit Office and more. Full list
with cut-off dates and licenses: [FUENTES.md](FUENTES.md).

- **Companies and institutions only.** No private individuals: a 13-character personal RFC is rejected, and sources
  or columns with personal data are not served.
- **Source details** include the cut-off date, licensing information, a source link when available and notes on how to interpret the data.
- **Read-only.** 5 tools, all `readOnlyHint: true`. Limit: 60 calls per minute per visitor.

| Tool | Use it for |
| --- | --- |
| `empresa` | Look up records or suggestions, by RFC (12 characters) or company name |
| `listar_fuentes` | Inspect the served catalog: institution, cut-off, rows, license, tables |
| `describir_fuente` | Tables, columns, filterable columns, examples and caveats of one source |
| `consultar` | Rows of one table with `column = value` filters, paginated |
| `buscar` | Search indexed words across sources (company names, DOF titles, catalogs) |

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

## Can I review the DOF by title alone?
From the repository root, use Python 3.10+ (standard library only):

```bash
python3 dof.py 2026-12-10 --limite 20
python3 -m unittest -v test_dof
```

[dof.py](dof.py) makes one [REST request](https://omona.tech/datos/v1/dof-indice/dof_publicaciones?fecha=2026-12-10&limite=20&pagina=1).
On the 2026-12-11 source snapshot, 12 of the first 20 entries had no title. The index matched 51 entries for that day.
Review the [official edition](https://sidof.segob.gob.mx/) before ruling anything out. The count of missing titles
covers page 1 only, not all 51. An empty page with zero matches is not proof that nothing was published.
The script stops on errors, including HTTP 429; wait before retrying.

For MCP, inspect `describir_fuente` with `{"slug":"dof-indice"}`, then call `consultar` with these arguments:

```json
{"fuente":"dof-indice","tabla":"dof_publicaciones","filtros":{"fecha":"2026-12-10"},"limite":20,"pagina":1}
```

Use `limite` from 1 to 100 for `consultar` (1 to 50 for `buscar`). Increment `pagina` for more table rows.
Check `tablas_no_servidas`: the [source description](https://omona.tech/datos/v1/fuentes/dof-indice) lists
`dof_textos` as unavailable. A name match is not a verified company identity; use an exact corporate RFC.

## Licenses
Each source has its own terms. Some do not specify an open license. Check the entry in [FUENTES.md](FUENTES.md)
before reusing the data. [MIT](LICENSE) applies only to the code, text and configuration in this repository, not to the data.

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

**Qué es:** al corte del 2026-12-16, Datos MX ofrece **10,141,416 filas de 142 fuentes**. El total cuenta filas, no empresas únicas.
La presencia anual de un proveedor no acredita un pago. USDOT y ROR usan claves propias; ninguna se suma como RFC adicional.
El [catálogo en vivo](https://omona.tech/datos/v1/fuentes) incluye datos de gobierno, Wikidata y fichas elaboradas por Omona.

Puedes consultar listas del SAT (69, 69-B, 69-B Bis), compras públicas federales, índice del Diario Oficial de la Federación, directorio de
empresas del INEGI (DENUE), sanciones y cifras de la CNBV, PROFECO, COFEPRIS, SEMARNAT, presupuesto federal,
Auditoría Superior de la Federación y más. Lista completa con corte y licencia: [FUENTES.md](FUENTES.md).

- **Solo empresas e instituciones**, nunca personas físicas (un RFC de 13 caracteres se rechaza).
- **Por fuente** se indica la fecha de corte, la información de licencia, la liga de origen cuando está disponible y avisos para interpretar los datos.
- **Solo lectura**, 5 herramientas: `empresa`, `listar_fuentes`, `describir_fuente`, `consultar`, `buscar`. Tope: 60 llamadas por minuto por visitante.

**Conectarlo:** en Claude, Ajustes → Conectores → Agregar conector personalizado → pega `https://omona.tech/datos/mcp`. En Claude Code:
`claude mcp add --transport http omona-datos-mx https://omona.tech/datos/mcp`. En ChatGPT: Ajustes → Apps y conectores → Avanzado →
Modo desarrollador → Crear, con la URL y sin autenticación. Para Cursor usa `mcpServers`; para VS Code, `servers` (ejemplos arriba).

**¿Basta con revisar los títulos del DOF?** Desde la raíz del repositorio, con Python 3.10+ sin paquetes externos:

```bash
python3 dof.py 2026-12-10 --limite 20
python3 -m unittest -v test_dof
```

[dof.py](dof.py) hace una [consulta REST](https://omona.tech/datos/v1/dof-indice/dof_publicaciones?fecha=2026-12-10&limite=20&pagina=1).
Al corte del 2026-12-11, el índice encontró 51 entradas de ese día. De las primeras 20, 12 no tenían título.
No extrapoles ese conteo al resto. Revisa la [edición oficial](https://sidof.segob.gob.mx/) antes de descartar una publicación.
Cero coincidencias no significa que no se haya publicado nada. Si la consulta falla, el ejemplo se detiene; ante HTTP 429, espera antes de repetirla.

En MCP usa `describir_fuente` con `{"slug":"dof-indice"}` y luego `consultar` con estos argumentos:

```json
{"fuente":"dof-indice","tabla":"dof_publicaciones","filtros":{"fecha":"2026-12-10"},"limite":20,"pagina":1}
```

Para `consultar`, `limite` admite de 1 a 100 (para `buscar`, de 1 a 50). Aumenta `pagina` para seguir leyendo la tabla.
Revisa `tablas_no_servidas`: la [ficha](https://omona.tech/datos/v1/fuentes/dof-indice) indica que `dof_textos` no está disponible.
Para identificar una empresa, usa el RFC corporativo exacto; no basta una coincidencia de nombre.

**Licencias:** cada fuente conserva sus condiciones de uso. Algunas no indican una licencia abierta. Consulta la ficha en
[FUENTES.md](FUENTES.md) antes de reutilizar los datos. La licencia [MIT](LICENSE) solo cubre el código, el texto y la configuración
de este repositorio, no los datos.

**No es fuente oficial.** Omona no es parte del gobierno. Confirma en la liga oficial antes de decidir. No aparecer en
una fuente no prueba nada.

**Correcciones:** victor@omona.tech o un issue en este repositorio, con el slug de la fuente y la liga oficial.
