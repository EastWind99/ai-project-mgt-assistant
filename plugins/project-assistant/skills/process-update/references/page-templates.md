# Page templates

Six pages per project. Project Home is the parent; the other five sit under it. Title each page `[Project]: [Page name]`, because Confluence page titles must be unique in a space.

Keep column names and order the same in every project. Dates are YYYY-MM-DD.

| Prefix | Item | Page |
|---|---|---|
| Q | Open question | Project Home |
| REQ | Requirement | Scope and Requirements |
| M | Milestone | Schedule and Budget |
| B | Budget line | Schedule and Budget |
| R | Risk | Risk Register |
| D | Decision | Decision and Change Log |
| C | Change | Decision and Change Log |
| S | Stakeholder | Stakeholders |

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

| ID | Requirement | Priority | Acceptance criteria | Status | Spec or Jira link | Source |
|---|---|---|---|---|---|---|

Priority: Must, Should, Could
Status: Draft, Approved, Delivered, Accepted, Dropped

---

## 3. Schedule and Budget

### Milestones

| ID | Milestone | Baseline date | Forecast date | Owner | Status | Source |
|---|---|---|---|---|---|---|

Status: Not started, In progress, Done, Dropped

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
