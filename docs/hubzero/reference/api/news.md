---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/api/news.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: core/components/com_news/api/controllers/
---

# News API

Endpoints under `/api/news`, from the `com_news` API controllers. Authenticate with an OAuth bearer token or a session cookie; see the developers book for the API basics.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | [`/news/list`](#get-news-list) | Displays a list of articles |

## GET /news/list { #get-news-list }

Displays a list of articles

API version 1.0, task `list` in [`articlesv1_0.php`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_news/api/controllers/articlesv1_0.php#L23).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `limit` | integer | no | 25 | Number of result to return. |
| `section` | string | no | news | A section to filter on. |
| `category` | string | no | latest | A category to filter on. |
