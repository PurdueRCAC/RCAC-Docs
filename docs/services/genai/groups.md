---
tags:
  - Geddes
  - Purdue GenAI Studio
authors:
  - mahlawat
search:
  boost: 1
---

# Groups and Sharing

GenAI Studio uses groups to share reusable resources with a defined set of collaborators. You can
grant a group access to a Knowledge Base, custom model, or tool while keeping the resource hidden
from other users. RCAC creates groups only on request. There are two kinds of groups:

| Group type | Use for | Membership | Example name |
|---|---|---|---|
| Course group | Students enrolled in a course section | Updated automatically from Purdue enrollment when students sign in | `PWL/BCHM.61200.001/202710` |
| Custom group | Course instructors and TAs, research teams, staff, and other collaborators | Managed by RCAC | `RCAC/Pilot Users` |

## Request a Course Group

GenAI Studio signs users in through Purdue SSO, which can include a student's current course
enrollments. After RCAC creates a group for your course, enrolled students are added to it
automatically when they sign in. You do not need to collect student email addresses, and students
do not need to request access.

To request a course group, contact [RCAC support](../../contact.md) with:

1. The course subject and number, such as BCHM 61200.
2. The term, such as Fall 2026.
3. Each section exactly as shown in the Class Schedule or myPurdue, such as 001 or LE1. You can
   send CRNs instead.
4. Any cross-listed course codes.
5. The name and Purdue email address of each instructor and TA. See
   [Instructor and TA Groups](#instructor-and-ta-groups).

Do not include the names or email addresses of enrolled students.

!!! tip "Lecture sections are usually enough"
    If students are enrolled in a lecture plus a lab or recitation, requesting only the lecture
    sections is usually enough, because every student is in one of them.

### Instructor and TA Groups

Course groups contain the students enrolled in each section. For your teaching team, RCAC creates
a matching instructor group for each section and adds the instructors and TAs listed in your
request.

Each instructor group sits inside its section's course group, so your teaching team can:

- See every resource shared with the section.
- Share resources with the section's students.
- Share drafts within the instructor group before releasing them to students.

An instructor group uses its section's course group name with `RCAC/Instructors/` in front. For
example, `RCAC/Instructors/PWL/BCHM.61200.001/202710` is the instructor group for section 001 of
BCHM 61200 in Fall 2026. A course with several sections has one instructor group per section, each
with the same teaching team.

Before you send your request, make sure each instructor and TA has an active GenAI Studio account.
To change your teaching team during the term, contact [RCAC support](../../contact.md).

### How Course Groups Are Named

RCAC creates one course group per section per term. Each group is named after the course offering
in the form `campus/subject.course.section/term`. For example, `PWL/BCHM.61200.001/202710` is the
group for section 001 of BCHM 61200 in Fall 2026.

- A course with several sections has several groups. Share each resource with every section's
  group.
- Course groups are tied to one term. Request new groups each semester.
- Groups that RCAC manages by hand, such as instructor groups, research teams, staff, and pilot
  groups, start with `RCAC/`, for example `RCAC/Instructors/PWL/BCHM.61200.001/202710` or
  `RCAC/Pilot Users`. Course enrollment never changes these groups.

## Request a Custom Group

Use a custom group for research teams, staff, or other collaborators whose membership does not
follow a course. To request a custom group:

1. Ensure all intended members already have an active GenAI Studio account.
2. Contact [RCAC support](../../contact.md) with the requested group name and the Purdue email
   address of each member. Do not include passwords, API keys, or document contents.

## Share a Resource

After RCAC confirms that the group exists:

1. Open the resource in the Workspace.
2. Select its access-control button.
3. Add the group with the minimum access needed.
4. Save the resource and ask a group member to confirm that it appears in their account.

<p style="text-align: center;">
  <img src="/assets/images/services/genai/access-button.png" alt="GenAI Studio access settings button" width="15%">
</p>
<p style="text-align: center;">
  <img src="/assets/images/services/genai/access-control.png" alt="GenAI Studio group access control settings" width="60%">
</p>

!!! note "Sharing with course groups"
    Each course section has its own group. Share the resource with the group for every section in
    your course, such as `PWL/BCHM.61200.001/202710` and `PWL/BCHM.61200.002/202710`.

    Any member of a course group, including students, can share resources with the whole group.
    Course groups have no moderators or administrators.

!!! important "Share dependencies separately"
    A shared custom model can depend on Knowledge Bases, Workspace Tools, or MCP tools. Grant the
    same group access to each required dependency or collaborators may see the model but be unable
    to use all of its features.

## Join a Course Group

Students do not need to request access to a course group. Sign in to GenAI Studio with your Purdue
account, as described in [Get Started](index.md#get-started), and GenAI Studio adds you to any
course groups for the sections you are enrolled in.

If you signed in before your instructor's course group was created, or you enrolled in the course
recently, sign out of GenAI Studio and sign back in.

## Update Membership or Access

Course group membership follows Purdue enrollment and updates when students sign in. Students who
add the course join the group at their next sign-in, and students who drop it are removed at their
next sign-in. You do not need to contact RCAC to change course group membership.

To add or remove members of a custom group, including your course's instructor group, contact
[RCAC support](../../contact.md). To revoke a
group's access to a resource, reopen the resource's access controls, remove the group, and save.
Review group membership and resource access before using shared materials in a new project or
term.

## Troubleshoot Course Group Access

If a student cannot see a resource shared with a course group:

1. Ask the student to sign out of GenAI Studio and sign back in. Course group membership updates
   only at sign-in.
2. Confirm that RCAC created a group for the student's section and that the resource is shared
   with that group.
3. Confirm that the group is for the current term.
4. If the student can see a shared model but some features do not work, share the model's
   Knowledge Bases and tools with the same group. See [Share a Resource](#share-a-resource).

[Back to Purdue GenAI Studio](index.md)
