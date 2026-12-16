---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/tags.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('tags.*') call sites and core/plugins/tags/
---

# Tags events

Events in the `tags` group. A plugin in `core/plugins/tags/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `tags.onTagAfterSave` { #tags-ontagaftersave }

Fired from:

- [`core/components/com_tags/admin/controllers/entries.php:232`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/admin/controllers/entries.php#L232) with `[&$row, $isNew]`
- [`core/components/com_tags/api/controllers/entriesv1_0.php:281`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/api/controllers/entriesv1_0.php#L281) with `[&$record, $isNew]`
- [`core/components/com_tags/api/controllers/entriesv1_0.php:423`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/api/controllers/entriesv1_0.php#L423) with `[&$record, $isNew]`
- [`core/components/com_tags/site/controllers/tags.php:873`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L873) with `[&$row, $isNew]`

No plugin in the source tree listens for this event.

## `tags.onTagAreas` { #tags-ontagareas }

Fired from:

- [`core/components/com_tags/site/controllers/tags.php:476`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L476)

No plugin in the source tree listens for this event.

## `tags.onTagBeforeSave` { #tags-ontagbeforesave }

Fired from:

- [`core/components/com_tags/admin/controllers/entries.php:210`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/admin/controllers/entries.php#L210) with `[&$row, $isNew]`
- [`core/components/com_tags/api/controllers/entriesv1_0.php:262`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/api/controllers/entriesv1_0.php#L262) with `[&$record, $isNew]`
- [`core/components/com_tags/api/controllers/entriesv1_0.php:399`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/api/controllers/entriesv1_0.php#L399) with `[&$record, $isNew]`
- [`core/components/com_tags/site/controllers/tags.php:851`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L851) with `[&$row, $isNew]`

No plugin in the source tree listens for this event.

## `tags.onTagDelete` { #tags-ontagdelete }

Fired from:

- [`core/components/com_tags/admin/controllers/entries.php:278`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/admin/controllers/entries.php#L278) with `[$id]`
- [`core/components/com_tags/api/controllers/entriesv1_0.php:463`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/api/controllers/entriesv1_0.php#L463) with `[$id]`
- [`core/components/com_tags/site/controllers/tags.php:926`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L926) with `[$id]`

No plugin in the source tree listens for this event.

## `tags.onTagView` { #tags-ontagview }

Fired from:

- [`core/components/com_tags/site/controllers/tags.php:183`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L183) with `[ $tags, $this->view->filters['limit'], $this->view->filters['start'], $this->view->filters['sort'], $area ]`
- [`core/components/com_tags/site/controllers/tags.php:485`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L485) with `[ $tags, $limit, $limitstart, $sort, '' ]`
- [`core/components/com_tags/site/controllers/tags.php:550`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tags/site/controllers/tags.php#L550) with `[ $tags, $limit, $limitstart, $sort, $area ]`

Listeners:

- `plg_tags_answers` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/answers/answers.php)
- `plg_tags_blogs` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/blogs/blogs.php)
- `plg_tags_citations` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/citations/citations.php)
- `plg_tags_collections` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/collections/collections.php)
- `plg_tags_courses` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/courses/courses.php)
- `plg_tags_events` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/events/events.php)
- `plg_tags_forum` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/forum/forum.php)
- `plg_tags_groups` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/groups/groups.php)
- `plg_tags_kb` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/kb/kb.php)
- `plg_tags_members` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/members/members.php)
- `plg_tags_publications` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/publications/publications.php)
- `plg_tags_resources` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/resources/resources.php)
- `plg_tags_wiki` — [`onTagView($tags, $limit=0, $limitstart=0, $sort='', $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/tags/wiki/wiki.php)
