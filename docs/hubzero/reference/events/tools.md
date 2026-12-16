---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/tools.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('tools.*') call sites and core/plugins/tools/
---

# Tools events

Events in the `tools` group. A plugin in `core/plugins/tools/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `tools.onToolSessionIdentify` { #tools-ontoolsessionidentify }

Fired from:

- [`core/components/com_tools/site/views/sessions/tmpl/session.php:53`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tools/site/views/sessions/tmpl/session.php#L53)

Listeners:

- `plg_tools_novnc` — [`onToolSessionIdentify()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tools/novnc/novnc.php)

## `tools.onToolSessionView` { #tools-ontoolsessionview }

Fired from:

- [`core/components/com_tools/site/views/sessions/tmpl/session.php:52`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tools/site/views/sessions/tmpl/session.php#L52) with `[$this->app, $this->output, $readOnly]`

Listeners:

- `plg_tools_novnc` — [`onToolSessionView($tool, $session, $readOnly=false)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tools/novnc/novnc.php)

## `tools.onToolSessionViewAfter` { #tools-ontoolsessionviewafter }

Fired from:

- [`core/components/com_tools/site/views/sessions/tmpl/session.php:299`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tools/site/views/sessions/tmpl/session.php#L299) with `[$this->app, $this->output, $readOnly)]`

No plugin in the source tree listens for this event.

## `tools.onToolSessionViewBefore` { #tools-ontoolsessionviewbefore }

Fired from:

- [`core/components/com_tools/site/views/sessions/tmpl/session.php:72`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tools/site/views/sessions/tmpl/session.php#L72) with `[$this->app, $this->output, $readOnly)]`

No plugin in the source tree listens for this event.
