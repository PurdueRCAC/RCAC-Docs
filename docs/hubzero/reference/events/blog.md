---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/blog.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('blog.*') call sites and core/plugins/blog/
---

# Blog events

Events in the `blog` group. A plugin in `core/plugins/blog/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `blog.onBlogView` { #blog-onblogview }

Fired from:

- [`core/components/com_blog/site/controllers/entries.php:172`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_blog/site/controllers/entries.php#L172) with `[$row]`
- [`core/plugins/groups/blog/blog.php:619`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/blog/blog.php#L619) with `[$row]`
- [`core/plugins/members/blog/blog.php:473`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/members/blog/blog.php#L473) with `[$row]`

Listeners:

- `plg_blog_opengraph` — [`onBlogView($model)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/blog/opengraph/opengraph.php)
- `plg_blog_twitter` — [`onBlogView($model)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/blog/twitter/twitter.php)
