---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/api/users.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: core/components/com_users/api/controllers/
---

# Users API

Endpoints under `/api/users`, from the `com_users` API controllers. Authenticate with an OAuth bearer token or a session cookie; see the developers book for the API basics.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | [`/api/v1.0/users/currentuser/isAuthenticated`](#get-api-v1-0-users-currentuser-isauthenticated) | Indicates whether current user is authenticated |

## GET /api/v1.0/users/currentuser/isAuthenticated { #get-api-v1-0-users-currentuser-isauthenticated }

Indicates whether current user is authenticated

API version 1.0, task `isAuthenticated` in [`currentuserv1_0.php`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_users/api/controllers/currentuserv1_0.php#L15).
