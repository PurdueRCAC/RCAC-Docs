---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/metadata.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('metadata.*') call sites and core/plugins/metadata/
---

# Metadata events

Events in the `metadata` group. A plugin in `core/plugins/metadata/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `metadata.onFileMove` { #metadata-onfilemove }

Fired from:

- [`core/plugins/projects/files/connections.php:1457`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/projects/files/connections.php#L1457) with `[$oldName, $item->getAbsolutePath()]`
- [`core/plugins/projects/files/connections.php:1548`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/projects/files/connections.php#L1548) with `[$oldName, $entity->getAbsolutePath()]`

Listeners:

- `plg_metadata_local` — [`onFileMove($old, $new)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/metadata/local/local.php)

## `metadata.onMetadataEdit` { #metadata-onmetadataedit }

Fired from:

- [`core/plugins/projects/files/connections.php:1655`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/projects/files/connections.php#L1655)

No plugin in the source tree listens for this event.

## `metadata.onMetadataGet` { #metadata-onmetadataget }

Fired from:

- [`core/components/com_projects/api/controllers/filefsv1_0.php:967`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filefsv1_0.php#L967) with `[$entity]`
- [`core/components/com_projects/api/controllers/filefsv1_0.php:1062`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filefsv1_0.php#L1062) with `[$entity]`
- [`core/components/com_projects/api/controllers/filesv1_0.php:1195`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filesv1_0.php#L1195) with `[$entity]`
- [`core/components/com_projects/api/controllers/filesv1_0.php:1290`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filesv1_0.php#L1290) with `[$entity]`
- [`core/plugins/projects/files/connections.php:1663`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/projects/files/connections.php#L1663) with `[$entity]`

Listeners:

- `plg_metadata_local` — [`onMetadataGet(Hubzero\Filesystem\File $file, $maxEntries = 1)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/metadata/local/local.php)

## `metadata.onMetadataSave` { #metadata-onmetadatasave }

Fired from:

- [`core/components/com_projects/api/controllers/filefsv1_0.php:1065`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filefsv1_0.php#L1065) with `[$entity, array_merge($oldmetadata, $metadata)]`
- [`core/components/com_projects/api/controllers/filesv1_0.php:1293`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/api/controllers/filesv1_0.php#L1293) with `[$entity, array_merge($oldmetadata, $metadata)]`
- [`core/plugins/projects/files/connections.php:1725`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/projects/files/connections.php#L1725) with `[ $entity, $metadata ]`

Listeners:

- `plg_metadata_local` — [`onMetadataSave(Hubzero\Filesystem\File $file, $metadata)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/metadata/local/local.php)
