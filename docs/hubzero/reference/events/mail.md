---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/mail.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('mail.*') call sites and core/plugins/mail/
---

# Mail events

Events in the `mail` group. A plugin in `core/plugins/mail/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `mail.onMailersRegister` { #mail-onmailersregister }

Fired from:

- [`core/bootstrap/Administrator/Providers/MailerServiceProvider.php:40`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/bootstrap/Administrator/Providers/MailerServiceProvider.php#L40)
- [`core/bootstrap/Site/Providers/MailerServiceProvider.php:40`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/bootstrap/Site/Providers/MailerServiceProvider.php#L40)

No plugin in the source tree listens for this event.
