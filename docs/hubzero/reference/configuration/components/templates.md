---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/configuration/components/templates.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: core/components/com_templates/config/config.xml
---

# Templates (com_templates)

This component manages templates

Parameters from [`core/components/com_templates/config/config.xml`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_templates/config/config.xml), as shown on the component's **Options** screen in the administrator interface.

## Templates

Global Configuration for Templates

| Parameter | Label | Type | Default | Description |
|---|---|---|---|---|
| `template_positions_display` | Preview Module Positions | radio | `0 (Disabled)` | Enable the preview of the module positions in the template by appending tp=1 to the web address. Also enables the Preview button in the list of templates. Please refresh the page after changing this setting. Options: `0` Disabled, `1` Enabled. |
