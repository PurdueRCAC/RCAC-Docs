---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/oaipmh.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('oaipmh.*') call sites and core/plugins/oaipmh/
---

# Oaipmh events

Events in the `oaipmh` group. A plugin in `core/plugins/oaipmh/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `oaipmh.onOaipmhProvider` { #oaipmh-onoaipmhprovider }

Fired from:

- [`core/components/com_oaipmh/models/service.php:246`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_oaipmh/models/service.php#L246) with `[&$this]`

Listeners:

- `plg_oaipmh_publications` — [`onOaipmhProvider(&$service)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/oaipmh/publications/publications.php)
- `plg_oaipmh_resources` — [`onOaipmhProvider(&$service)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/oaipmh/resources/resources.php)
