# RFC → LEI | Omona Datos MX

Desde esta carpeta, define `RFC` con una clave corporativa pública de 12 caracteres en mayúsculas. From this directory, set `RFC` to a public uppercase 12-character corporate ID. Python 3.9+, curl, HTTPS. No key.

    python3 -IB agent.py "$RFC"

ES: Envía el RFC al servicio público de Omona, por REST y MCP. No envíes información confidencial. Solo acepta una fila GLEIF exacta, sin recorte y con fechas coherentes. Cita `citation`, `source_cut`, `record_updated`, `license` y `terms`. `registration` es el alta del LEI, no la constitución. `checked_utc` no actualiza el corte. No acredita vigencia, cumplimiento, control de sucursales ni validez fiscal. Si falla, no elijas por nombre.

EN: Sends the RFC to Omona’s public service over REST and MCP. Never send confidential inputs. Requires matching responses and one untruncated, exact GLEIF row with consistent dates. Cite `citation`, `source_cut`, `record_updated`, `license` and `terms`. Registration means LEI registration, not incorporation. Retrieval does not refresh the snapshot. No claim about current status, compliance, branch ownership or tax validity. Never fall back to names.

0 = referencia histórica / historical reference; 1 = abstención por entrada, transporte o contrato / invalid input, transport or contract failure; 2 = sin evidencia única / no unique evidence. Treat any nonzero exit as abstention. On rate limits, pause; do not loop.

## Lectura local opcional / Optional local reads

Use a fresh local Python 3.12 environment, not a connected notebook. PySpark 4.0.1 with Java 17 or `snowflake-snowpark-python[localtest]` 1.60.0. Run separately:

    python frames.py spark "$RFC"
    python frames.py snowpark "$RFC"

Solo prueba una proyección en memoria. No crea tablas ni recursos remotos. Local DataFrame checks only, not Databricks or Snowflake hosted integrations, shares or Marketplace listings. Source terms apply independently of the code license.
