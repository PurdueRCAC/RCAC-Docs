---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/authfactors.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('authfactors.*') call sites and core/plugins/authfactors/
---

# Authfactors events

Events in the `authfactors` group. A plugin in `core/plugins/authfactors/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `authfactors.onRenderChallenge` { #authfactors-onrenderchallenge }

Fired from:

- [`core/components/com_login/admin/controllers/login.php:180`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_login/admin/controllers/login.php#L180)
- [`core/components/com_login/site/controllers/auth.php:578`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_login/site/controllers/auth.php#L578)
- [`core/components/com_users/site/controllers/auth.php:614`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_users/site/controllers/auth.php#L614)

Listeners:

- `plg_authfactors_certificate` — [`onRenderChallenge()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/authfactors/certificate/certificate.php)
- `plg_authfactors_google` — [`onRenderChallenge()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/authfactors/google/google.php)
