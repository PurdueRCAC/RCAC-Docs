---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/configuration/components/redirect.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: core/components/com_redirect/config/config.xml
---

# Redirect (com_redirect)

This component implements link redirection

Parameters from [`core/components/com_redirect/config/config.xml`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_redirect/config/config.xml), as shown on the component's **Options** screen in the administrator interface.

## Delay

Delay

| Parameter | Label | Type | Default | Description |
|---|---|---|---|---|
| `delay_enabled` | Delay is enabled | list | `DISABLED` | Delay is enabled. Options: `ENABLED`, `DISABLED`. |
| `delay_seconds` | Delay in seconds | text | `10` | Delay in seconds |
| `delay_whitelist` | Whitelisted hosts | text | — | Whitelisted hosts |
| `delay_blacklist` | Blacklisted hosts | text | — | Blacklisted hosts |
