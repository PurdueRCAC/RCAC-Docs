---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/configuration/components/developer.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: core/components/com_developer/config/config.xml
---

# Developer (com_developer)

Extension and API developer utility

Parameters from [`core/components/com_developer/config/config.xml`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_developer/config/config.xml), as shown on the component's **Options** screen in the administrator interface.

## Documentation

| Parameter | Label | Type | Default | Description |
|---|---|---|---|---|
| `doc_expiration` | Documentation Cache Expiration. | text | `14400` | How long the cache lasts for documentation before being regenerated. In seconds. Default is 4 hours = 14400 seconds |
