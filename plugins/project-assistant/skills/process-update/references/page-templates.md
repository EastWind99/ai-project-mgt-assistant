# Page templates

Seven pages per project, plus a restricted Engagement Plan page if it is used. Project Home is the parent; the others sit under it. Title each page `[Project]: [Page name]`, because Confluence page titles must be unique in a space.

Keep column names and order the same in every project. Dates are YYYY-MM-DD.

Projects set up before version 0.7.0 may have no Deliverables, Tasks or Basis of Estimates table and no Requirements Matrix or Engagement Plan page, and may keep links in a "Spec or Jira link" column in Requirements. That's fine. Work with what is there, and add the new parts only when `map-requirements`, `estimate-work`, `build-schedule`, `plan-engagement` or `plan-communication` is used.

| Prefix | Item | Page |
|---|---|---|
| Q | Open question | Project Home |
| REQ | Requirement | Scope and Requirements |
| DEL | Deliverable | Scope and Requirements |
| M | Milestone | Schedule and Budget |
| T | Task | Schedule and Budget |
| B | Budget line | Schedule and Budget |
| R | Risk | Risk Register |
| D | Decision | Decision and Change Log |
| C | Change | Decision and Change Log |
| S | Stakeholder | Stakeholders, and the same ID on the Engagement Plan |
| I | Interaction | Engagement Plan |
| H | Past work | Estimation Baseline (shared by all projects) |

IDs have three digits: R-001, R-002.

---

## 1. Project Home

| Field | Value |
|---|---|
| Goal | |
| Sponsor | |
| Project lead | |
| Phase | Initiating / Planning / Executing / Closing |
| Status | On track / At risk / Off track |
| Jira project | |
| Last updated | |

### Open questions

| ID | Question | Owner | Needed by | Status | Source |
|---|---|---|---|---|---|

Status: Open, Answered

---

## 2. Scope and Requirements

### In scope

### Out of scope

### Requirements

| ID | Requirement | Priority | Acceptance criteria | Status | Source |
|---|---|---|---|---|---|

Priority: Must, Should, Could
Status: Draft, Approved, Delivered, Accepted, Dropped

Links to specs and Jira go in the Requirements Matrix.

### Deliverables

| ID | Deliverable | Done when | Owner | Approver | Status | Source |
|---|---|---|---|---|---|---|

Owner gets it finished. Approver accepts it. Each deliverable names its own approver.
Status: Not started, In progress, Delivered, Accepted, Dropped

---

## 3. Schedule and Budget

### Milestones

| ID | Milestone | Baseline date | Forecast date | Owner | Status | Source |
|---|---|---|---|---|---|---|

Status: Not started, In progress, Done, Dropped

### Tasks

Working days: Mon to Fri. Days off: [dates, or "None given"].

| ID | Task | Deliverable | Milestone | Owner | Depends on | Estimate (days) | Start | Finish | Slack | Jira link | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|

Start, Finish and Slack come from the `build-schedule` script. Don't type over them; change the estimate or dependency and recalculate.
Slack is how many working days a task can slip without moving the project's finish. 0 means it is on the critical path.
Depends on: "T-001" means after it finishes. "T-001 SS" means once it starts. "+3d" adds 3 working days of waiting.
Progress is tracked in Jira, not here.
Estimate is the "for the schedule" number from `estimate-work`, or the number the owner gave.

### Basis of Estimates

One row per task. Optional, but needed to explain or revisit a number later.

| Task | Technique | Inputs | Effort (days) | Range | Time available | Estimated by | Date | Why this one |
|---|---|---|---|---|---|---|---|---|

Technique: Expert judgment, Analogous, Parametric, Bottom-up, T-shirt size, Three-point
Effort is working days for one person on it full time. Time available is the share of their time this work gets.
Why this one: fill in when techniques disagreed, or when a number was adjusted.

### Budget

Leave the table empty if there is no budget.

| ID | Item | Baseline | Forecast | Actual to date | Source |
|---|---|---|---|---|---|

Baseline is what was approved. Forecast is what you expect now. Leave Baseline blank if nothing was approved. Once there are rows, finish with a Total row, which has no ID.

---

## 4. Risk Register

| ID | Risk | Likelihood | Impact | Owner | Response | Status | Source |
|---|---|---|---|---|---|---|---|

Likelihood and Impact: Low, Medium, High
Status: Open, Happened, Closed

---

## 5. Decision and Change Log

### Decisions

| ID | Decision | Reason | Decided by | Date | Status | Source |
|---|---|---|---|---|---|---|

Status: Active, Replaced

### Changes

| ID | Change requested | Effect on scope | Effect on schedule | Effect on cost | Requested by | Approver | Status | Source |
|---|---|---|---|---|---|---|---|---|

Status: Proposed, Approved, Rejected

---

## 6. Stakeholders

| ID | Name | Role | What they need | How to update them | Source |
|---|---|---|---|---|---|

Everyone on the project can see this page. Never record here how someone feels about the project.

### Communications

| Audience | What they need to know | Purpose | How | When | Sent by | Source |
|---|---|---|---|---|---|---|

Purpose: Decide, Act, Be ready, Stay informed

---

## 7. Requirements Matrix

One row for each pair of requirement and deliverable. A requirement or deliverable can appear in several rows.

| Requirement | Deliverable | Spec or Jira link | How it's tested | Test result | Accepted by | Source |
|---|---|---|---|---|---|---|

Test result: Not run, Passed, Failed
Accepted by: the name and date, filled in only after the deliverable's approver accepts it.
The approver and status are not repeated here. They are on the Scope and Requirements page.

---

## 8. Engagement Plan (restricted)

Create this page only after the user confirms who can open it. Write every line as if the person will read it.

### Plan

| ID | Stakeholder | Influence | Effect on them | Current | Needed | Evidence | What matters to them | What we need from them | Approach | Next step | Owner | By | Status | Last reviewed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Influence and Effect on them: High, Medium, Low
Current and Needed: Not aware, Opposed, Neutral, Supportive, Leading. Current can also be `Not known yet`
Status: Open, Closed

### Interactions

| ID | Date | Stakeholder | About | What they said or agreed | Follow-up | Owner | By |
|---|---|---|---|---|---|---|---|

---

## Shared page: Estimation Baseline

One page for all projects, not one per project. Ask where it should live, and who may see it, before creating it.

### Past work

| ID | Work | Type | Size | Quantity | Unit | Estimated (days) | Actual (days) | What affected it | Source |
|---|---|---|---|---|---|---|---|---|---|

Actual is working days of effort, not how long the ticket was open. Estimated, Size, Quantity and Unit can be blank.
Source: "Time records", "Owner's count" or "From memory", with the date.
Leave out client names, contract details and people's names.

### Size guide

| Size | Means | Reference work |
|---|---|---|
| S | Small and well understood | |
| M | A normal piece of work | |
| L | Large, or has unknowns | |
| XL | Too big to estimate. Split it | |

Reference work is an H ID that everyone remembers. Days for each size are calculated from Past work, not typed here.
