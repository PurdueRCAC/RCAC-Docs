---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/groups.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('groups.*') call sites and core/plugins/groups/
---

# Groups events

Events in the `groups` group. A plugin in `core/plugins/groups/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `groups.onAfterStoreGroup` { #groups-onafterstoregroup }

No call site in the CMS fires this event; the listener may answer an event fired by another package or by an older plugin.

Listeners:

- `plg_groups_projects` — [`onAfterStoreGroup($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/projects/projects.php)

## `groups.onBeforeGroup` { #groups-onbeforegroup }

Fired from:

- [`core/components/com_groups/helpers/view.php:116`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/helpers/view.php#L116) with `[ $group, $authorized ]`

Listeners:

- `plg_groups_announcements` — [`onBeforeGroup($group, $authorized)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)

## `groups.onGroup` { #groups-ongroup }

Fired from:

- [`core/components/com_groups/helpers/view.php:155`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/helpers/view.php#L155) with `[ $group, 'com_groups', $authorized, $limit, $start, $action, $pluginAccess, array($tab) ]`

Listeners:

- `plg_groups_activity` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/activity/activity.php)
- `plg_groups_announcements` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)
- `plg_groups_blog` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/blog/blog.php)
- `plg_groups_calendar` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/calendar/calendar.php)
- `plg_groups_citations` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/citations/citations.php)
- `plg_groups_collections` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/collections/collections.php)
- `plg_groups_courses` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/courses/courses.php)
- `plg_groups_files` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/files/files.php)
- `plg_groups_forum` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/forum/forum.php)
- `plg_groups_memberoptions` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/memberoptions/memberoptions.php)
- `plg_groups_members` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/members/members.php)
- `plg_groups_messages` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/messages/messages.php)
- `plg_groups_projects` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/projects/projects.php)
- `plg_groups_resources` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/resources/resources.php)
- `plg_groups_usage` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/usage/usage.php)
- `plg_groups_wiki` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wiki/wiki.php)
- `plg_groups_wishlist` — [`onGroup($group, $option, $authorized, $limit, $limitstart, $action, $access, $areas=null)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wishlist/wishlist.php)

## `groups.onGroupAfterSave` { #groups-ongroupaftersave }

Fired from:

- [`core/components/com_groups/admin/controllers/manage.php:451`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/admin/controllers/manage.php#L451) with `[$before, $group]`
- [`core/components/com_groups/admin/controllers/manage.php:1267`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/admin/controllers/manage.php#L1267) with `[$before, $group]`
- [`core/components/com_groups/site/controllers/groups.php:821`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/groups.php#L821) with `[$before, $group]`

Listeners:

- `plg_groups_projects` — [`onGroupAfterSave($before, $after)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/projects/projects.php)
- `plg_groups_search` — [`onGroupAfterSave($before, $group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/search/search.php)

## `groups.onGroupAreas` { #groups-ongroupareas }

Fired from:

- [`core/components/com_groups/api/controllers/groupsv1_0.php:374`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/groupsv1_0.php#L374) with `[]`
- [`core/components/com_groups/api/controllers/groupsv1_1.php:364`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/groupsv1_1.php#L364)
- [`core/components/com_groups/api/controllers/groupsv1_1.php:386`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/groupsv1_1.php#L386) with `[]`
- [`core/components/com_groups/helpers/view.php:87`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/helpers/view.php#L87) with `[]`
- [`core/components/com_groups/site/controllers/groups.php:533`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/groups.php#L533) with `[]`
- [`core/components/com_groups/site/views/emails/tmpl/saved.php:355`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/views/emails/tmpl/saved.php#L355) with `[]`
- [`core/components/com_groups/site/views/emails/tmpl/saved_plain.php:123`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/views/emails/tmpl/saved_plain.php#L123) with `[]`
- [`core/libraries/Hubzero/User/Group/Helper.php:286`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/libraries/Hubzero/User/Group/Helper.php#L286) with `[]`

No plugin in the source tree listens for this event.

## `groups.onGroupClassroomprojects` { #groups-ongroupclassroomprojects }

Fired from:

- [`core/plugins/groups/projects/views/browse/tmpl/default.php:59`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/projects/views/browse/tmpl/default.php#L59) with `[$this->group]`

No plugin in the source tree listens for this event.

## `groups.onGroupDelete` { #groups-ongroupdelete }

Fired from:

- [`core/components/com_groups/admin/controllers/manage.php:1160`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/admin/controllers/manage.php#L1160) with `[$group]`
- [`core/components/com_groups/site/controllers/groups.php:1169`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/groups.php#L1169) with `[$group]`

Listeners:

- `plg_groups_blog` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/blog/blog.php)
- `plg_groups_collections` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/collections/collections.php)
- `plg_groups_forum` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/forum/forum.php)
- `plg_groups_resources` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/resources/resources.php)
- `plg_groups_wiki` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wiki/wiki.php)
- `plg_groups_wishlist` — [`onGroupDelete($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wishlist/wishlist.php)

## `groups.onGroupDeleteCount` { #groups-ongroupdeletecount }

Fired from:

- [`core/components/com_groups/site/controllers/groups.php:1065`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/groups.php#L1065) with `[$this->view->group]`

Listeners:

- `plg_groups_blog` — [`onGroupDeleteCount($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/blog/blog.php)
- `plg_groups_collections` — [`onGroupDeleteCount($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/collections/collections.php)
- `plg_groups_resources` — [`onGroupDeleteCount($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/resources/resources.php)
- `plg_groups_wiki` — [`onGroupDeleteCount($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wiki/wiki.php)
- `plg_groups_wishlist` — [`onGroupDeleteCount($group)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/wishlist/wishlist.php)

## `groups.onGroupMemberAfter` { #groups-ongroupmemberafter }

Fired from:

- [`core/plugins/groups/members/views/profile/tmpl/default.php:216`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/members/views/profile/tmpl/default.php#L216) with `[$this->group, $this->profile]`

Listeners:

- `plg_groups_citations` — [`onGroupMemberAfter($group, $profile)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/citations/citations.php)

## `groups.onGroupMemberBefore` { #groups-ongroupmemberbefore }

Fired from:

- [`core/plugins/groups/members/views/profile/tmpl/default.php:79`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/members/views/profile/tmpl/default.php#L79) with `[$this->group, $this->profile]`

No plugin in the source tree listens for this event.

## `groups.onGroupNew` { #groups-ongroupnew }

Fired from:

- [`core/components/com_groups/site/controllers/groups.php:839`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/groups.php#L839) with `[$group]`

No plugin in the source tree listens for this event.

## `groups.onGroupProjects` { #groups-ongroupprojects }

Fired from:

- [`core/plugins/groups/projects/views/partials/tmpl/submenu.php:11`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/projects/views/partials/tmpl/submenu.php#L11) with `[$this->group]`

No plugin in the source tree listens for this event.

## `groups.onGroupUserEnrollment` { #groups-ongroupuserenrollment }

Fired from:

- [`core/components/com_groups/models/orm/group.php:452`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/models/orm/group.php#L452) with `[$this->get('gidNumber'), $userid]`
- [`core/libraries/Hubzero/User/Group.php:660`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/libraries/Hubzero/User/Group.php#L660) with `[$this->gidNumber, $userid]`

Listeners:

- `plg_groups_memberoptions` — [`onGroupUserEnrollment($gidNumber, $userid)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/memberoptions/memberoptions.php)

## `groups.onGroupUserRevocation` { #groups-ongroupuserrevocation }

Fired from:

- [`core/libraries/Hubzero/User/Group/Membership.php:651`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/libraries/Hubzero/User/Group/Membership.php#L651) with `[$gid, $uid, $reason]`

No plugin in the source tree listens for this event.

## `groups.onGroupsApiCreate` { #groups-ongroupsapicreate }

Fired from:

- [`core/components/com_groups/api/controllers/pluginsv1_0.php:178`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/pluginsv1_0.php#L178) with `[ $group, $active ]`

Listeners:

- `plg_groups_announcements` — [`onGroupsApiCreate($group, $active)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)

## `groups.onGroupsApiDelete` { #groups-ongroupsapidelete }

Fired from:

- [`core/components/com_groups/api/controllers/pluginsv1_0.php:465`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/pluginsv1_0.php#L465) with `[ $group, $active, $id ]`

Listeners:

- `plg_groups_announcements` — [`onGroupsApiDelete($group, $active, $id)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)

## `groups.onGroupsApiList` { #groups-ongroupsapilist }

Fired from:

- [`core/components/com_groups/api/controllers/pluginsv1_0.php:97`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/pluginsv1_0.php#L97) with `[ $group, $active, $filters['start'], $filters['limit'] ]`

Listeners:

- `plg_groups_announcements` — [`onGroupsApiList($group, $active, $start, $limit)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)

## `groups.onGroupsApiRead` { #groups-ongroupsapiread }

Fired from:

- [`core/components/com_groups/api/controllers/pluginsv1_0.php:273`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/pluginsv1_0.php#L273) with `[ $group, $active, $id ]`

Listeners:

- `plg_groups_announcements` — [`onGroupsApiRead($group, $active, $id)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)

## `groups.onGroupsApiUpdate` { #groups-ongroupsapiupdate }

Fired from:

- [`core/components/com_groups/api/controllers/pluginsv1_0.php:369`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/api/controllers/pluginsv1_0.php#L369) with `[ $group, $active, $id ]`

Listeners:

- `plg_groups_announcements` — [`onGroupsApiUpdate($group, $active, $id)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/groups/announcements/announcements.php)
