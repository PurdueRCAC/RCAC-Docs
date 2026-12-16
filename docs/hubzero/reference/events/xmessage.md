---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/xmessage.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('xmessage.*') call sites and core/plugins/xmessage/
---

# Xmessage events

Events in the `xmessage` group. A plugin in `core/plugins/xmessage/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `xmessage.onMessage` { #xmessage-onmessage }

Fired from:

- [`core/libraries/Hubzero/Message/Helper.php:156`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/libraries/Hubzero/Message/Helper.php#L156) with `[$from, $xmessage, $user, $action))) { $this->setError(Lang::txt('Unable to message user %s with method %s', $uid, $action]`

Listeners:

- `plg_xmessage_email` — [`onMessage($from, $xmessage, $user, $action)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/email/email.php)
- `plg_xmessage_internal` — [`onMessage($from, $xmessage, $user, $action)`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/internal/internal.php)

## `xmessage.onMessageMethods` { #xmessage-onmessagemethods }

Fired from:

- [`core/components/com_members/admin/controllers/messages.php:250`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_members/admin/controllers/messages.php#L250) with `[]`
- [`core/plugins/members/messages/messages.php:435`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/members/messages/messages.php#L435) with `[]`

Listeners:

- `plg_xmessage_email` — [`onMessageMethods()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/email/email.php)
- `plg_xmessage_internal` — [`onMessageMethods()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/internal/internal.php)

## `xmessage.onSendMessage` { #xmessage-onsendmessage }

Fired from:

- [`core/components/com_answers/site/controllers/questions.php:223`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L223) with `['answers_reply_comment', $subject, $message, $from, array($authorid), $this->_option))) { $this->setError(Lang::txt('COM_ANSWERS_MESSAGE…`
- [`core/components/com_answers/site/controllers/questions.php:233`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L233) with `['new_answer_admin', $subject, $message, $from, $receivers, $this->_option))) { $this->setError(Lang::txt('COM_ANSWERS_MESSAGE_FAILED']`
- [`core/components/com_answers/site/controllers/questions.php:922`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L922) with `['new_question_admin', $subject, $message, $from, $recipients, $this->_option))) { Notify::error(Lang::txt('COM_ANSWERS_MESSAGE_FAILED']`
- [`core/components/com_answers/site/controllers/questions.php:1065`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L1065) with `['answers_question_deleted', $subject, $message, $from, $users, $this->_option))) { $this->setError(Lang::txt('COM_ANSWERS_MESSAGE_FAILED']`
- [`core/components/com_answers/site/controllers/questions.php:1250`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L1250) with `[$messageType , $subject, $message, $from, array($authorid), $this->_option))) { $this->setError(Lang::txt('COM_ANSWERS_MESSAGE_FAILED']`
- [`core/components/com_answers/site/controllers/questions.php:1259`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_answers/site/controllers/questions.php#L1259) with `['new_answer_admin', $subject, $message, $from, $receivers, $this->_option))) { $this->setError(Lang::txt('COM_ANSWERS_MESSAGE_FAILED']`
- [`core/components/com_cart/lib/cartmessenger/CartMessenger.php:511`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_cart/lib/cartmessenger/CartMessenger.php#L511) with `['store_notifications', $mailSubject, $mailMessage, $from, $adminId, '', null, '', 0, true]`
- [`core/components/com_courses/site/controllers/course.php:686`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_courses/site/controllers/course.php#L686) with `['courses_deleted', $subject, $message, $from, $managers, $this->_option))) { Notify::error(Lang::txt('COM_COURSES_ERROR_EMAIL_MEMBERS_FA…`
- [`core/components/com_groups/site/controllers/membership.php:907`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_groups/site/controllers/membership.php#L907) with `array('groups_cancelled_me', $subject, $message, $from, $this->view->group->get('managers'), $this->_option))) { $this->setError(Lang::tx…`
- [`core/components/com_jobs/admin/controllers/jobs.php:339`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_jobs/admin/controllers/jobs.php#L339) with `['jobs_ad_status_changed', $subject, $emailbody, $from, array($job->addedBy), $this->_option))) { Notify::error(Lang::txt('COM_JOBS_ERROR…`
- [`core/components/com_projects/admin/controllers/projects.php:577`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/admin/controllers/projects.php#L577) with `['projects_admin_notice', $subject, $body, $from, $managers, $this->_option]`
- [`core/components/com_projects/helpers/html.php:1325`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_projects/helpers/html.php#L1325) with `[ $component, $subject, $body, $from, $addressees, $option ]`
- and 26 more call sites

Listeners:

- `plg_xmessage_handler` — [`onSendMessage($type, $subject, $message, $from=array()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/handler/handler.php)

## `xmessage.onTakeAction` { #xmessage-ontakeaction }

No call site in the CMS fires this event; the listener may answer an event fired by another package or by an older plugin.

Listeners:

- `plg_xmessage_handler` — [`onTakeAction($type, $uids=array()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/xmessage/handler/handler.php)
