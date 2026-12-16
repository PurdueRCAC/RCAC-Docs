---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/captcha.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('captcha.*') call sites and core/plugins/captcha/
---

# Captcha events

Events in the `captcha` group. A plugin in `core/plugins/captcha/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `captcha.onCheckAnswer` { #captcha-oncheckanswer }

Fired from:

- [`core/components/com_members/models/registration.php:764`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_members/models/registration.php#L764)
- [`core/components/com_members/site/controllers/register.php:1343`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_members/site/controllers/register.php#L1343)
- [`core/components/com_support/site/controllers/tickets.php:966`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_support/site/controllers/tickets.php#L966)

Listeners:

- `plg_captcha_image` — [`onCheckAnswer($code = null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/image/image.php)
- `plg_captcha_math` — [`onCheckAnswer($code = null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/math/math.php)
- `plg_captcha_recaptcha` — [`onCheckAnswer($code = null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/recaptcha/recaptcha.php)

## `captcha.onDisplay` { #captcha-ondisplay }

Fired from:

- [`core/components/com_members/site/views/register/tmpl/default.php:600`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_members/site/views/register/tmpl/default.php#L600)
- [`core/components/com_members/site/views/register/tmpl/resend_request.php:37`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_members/site/views/register/tmpl/resend_request.php#L37)

Listeners:

- `plg_captcha_image` — [`onDisplay($name = null, $id = 'image_captcha_1', $class = '')`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/image/image.php)
- `plg_captcha_math` — [`onDisplay($name = null, $id = 'image_captcha_1', $class = '')`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/math/math.php)
- `plg_captcha_recaptcha` — [`onDisplay($name = null, $id = 'dynamic_recaptcha_1', $class = '')`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/recaptcha/recaptcha.php)

## `captcha.onInit` { #captcha-oninit }

No call site in the CMS fires this event; the listener may answer an event fired by another package or by an older plugin.

Listeners:

- `plg_captcha_image` — [`onInit($id = 'image_captcha_1')`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/image/image.php)
- `plg_captcha_recaptcha` — [`onInit($id = 'dynamic_recaptcha_1')`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/captcha/recaptcha/recaptcha.php)
