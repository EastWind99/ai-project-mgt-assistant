# Expected result: AI Chatbot project

What `process-update` should produce from `test-input.md`. Everything is made up.

# Step 1: What Claude proposes

**AI Chatbot: proposed updates from the weekly sync, 2027-01-20**

**Needs your decision**

**A. The pilot would start before the security review is done.** The report now lands Mar 19, but the pilot starts Mar 15. Nobody raised this in the meeting.
Options: move the pilot to Mar 22, which leaves 18 days before go/no-go instead of 25 / keep Mar 15 and start without the report

**B. Elena and Marcus disagree on the prototype date.** Elena expects it to slip because the articles won't be ready until about Mar 1. Marcus says Feb 19 holds using the 30 current articles.
Options: keep Feb 19 with 30 articles (logs a decision) / move the forecast to after Mar 1

**C. The 30-day log limit may miss a copy.** REQ-003 attaches the conversation to a support ticket, which may be kept longer than 30 days.
Options: apply 30 days to ticket copies too / leave tickets out of the limit / log it as an open question

**Proposed changes**

| # | Page | Change | Based on |
|---|---|---|---|
| 1 | Risk Register | Update R-002: status Open → Happened (my suggestion). Response now says 20 of 50 articles are out of date, one writer, done about Mar 1. Ratings stay | "she's the only writer" (Elena) |
| 2 | Schedule and Budget | Update M-004 forecast: Mar 5 → Mar 19. Baseline stays Mar 5 | "report comes Mar 19" (Tom) |
| 3 | Project Home | New Q-002: who approves the $9,500 security test? Owner unassigned | "quote is $9,500" (Tom) |
| 4 | Decision and Change Log | New D-002: keep conversation logs for 30 days, for privacy | "Dana agreed, go with 30" |
| 5 | Scope and Requirements | Update REQ-004: 90 days → 30 days, to match D-002. Requirements aren't approved yet, so no change request is needed | Same as 4 |
| 6 | Decision and Change Log | New C-001, Proposed: answer questions using customers' own account data. This is out of scope today. About 3 more weeks plus another security review; cost not given | "3 more weeks" (Priya's guess) |
| 7 | Risk Register | New R-004: a client agreement may limit use of outside AI services. Likelihood Medium, impact High (my suggestion). Owner unassigned | Raised by Tom |
| 8 | Project Home | New Q-003: do we have to tell users they're talking to AI? Owner unassigned | "someone should ask legal" |
| 9 | Project Home | Status: On track → At risk (my suggestion), because the security review is two weeks late and collides with the pilot | A and item 2 |
| 10 | Schedule and Budget | New B-001: outside security test, forecast $9,500. Baseline stays blank because no budget was approved | Same as 3 |

Items 4 and 5 need Priya's approval, if that isn't you.

**Proposed Jira tasks**

| # | Task | Owner | Due |
|---|---|---|---|
| 11 | Write the 50 test questions (REQ-001, R-001) | Priya | 2027-01-29 |
| 12 | Send Dana the vendor comparison numbers (Q-001) | Marcus (my suggestion) | Not given |
| 13 | Update the 20 out-of-date articles (R-002) | Elena | About 2027-03-01 |

**Left out**

- **Vendor choice:** the team is leaning toward Vendor B, but Dana hasn't signed off. Q-001 stays open.
- **Wrong answers:** Priya's concern is already R-001.
- **A client's contract terms:** I left out the client name and wording. Item 7 is the general version.

Reply "approve all", or list the numbers to skip or change.

# Step 2: The project lead replies

> A: move the pilot to Mar 22. B: keep Feb 19 with the 30 articles. C: log it as a question for Tom, by Feb 5. Approve all. Tom owns R-004, and I'll take the legal question, by Feb 5. Dana decides on the security quote by Jan 29.

# Step 3: The pages afterward

Only changed rows are shown. Every other row stays as it was.

## AI Chatbot: Project Home

| Field | Value |
|---|---|
| Status | At risk |
| Last updated | 2027-01-20 |

### Open questions

| ID | Question | Owner | Needed by | Status | Source |
|---|---|---|---|---|---|
| Q-002 | Who approves the $9,500 security test? | Dana | 2027-01-29 | Open | Weekly sync, 2027-01-20 |
| Q-003 | Do we have to tell users they're talking to AI? | Priya | 2027-02-05 | Open | Weekly sync, 2027-01-20 |
| Q-004 | Does the 30-day log limit cover copies in support tickets? | Tom | 2027-02-05 | Open | Weekly sync, 2027-01-20 |

## AI Chatbot: Scope and Requirements

### Requirements

| ID | Requirement | Priority | Acceptance criteria | Status | Spec or Jira link | Source |
|---|---|---|---|---|---|---|
| REQ-004 | Keep conversation logs for 30 days | Should | Logs older than 30 days are deleted automatically | Draft | | Kickoff, 2027-01-11; Weekly sync, 2027-01-20 (D-002) |

## AI Chatbot: Schedule and Budget

### Milestones

| ID | Milestone | Baseline date | Forecast date | Owner | Status | Source |
|---|---|---|---|---|---|---|
| M-004 | Security review complete | 2027-03-05 | 2027-03-19 | Tom | Not started | Kickoff, 2027-01-11; Weekly sync, 2027-01-20 |
| M-005 | Internal pilot starts | 2027-03-15 | 2027-03-22 | Priya | Not started | Kickoff, 2027-01-11; Weekly sync, 2027-01-20 |

### Budget

| ID | Item | Baseline | Forecast | Actual to date | Source |
|---|---|---|---|---|---|
| B-001 | Outside security test | | $9,500 | $0 | Weekly sync, 2027-01-20 |
| | **Total** | | **$9,500** | **$0** | |

## AI Chatbot: Risk Register

| ID | Risk | Likelihood | Impact | Owner | Response | Status | Source |
|---|---|---|---|---|---|---|---|
| R-002 | Help articles are out of date, so answers are too | High | Medium | Elena | 20 of the 50 most-read articles need updates, done about 2027-03-01 with one writer; prototype uses the 30 current ones | Happened | Kickoff, 2027-01-11; Weekly sync, 2027-01-20 |
| R-004 | A client agreement may limit use of outside AI services | Medium | High | Tom | Review before any customer launch | Open | Weekly sync, 2027-01-20 |

## AI Chatbot: Decision and Change Log

### Decisions

| ID | Decision | Reason | Decided by | Date | Status | Source |
|---|---|---|---|---|---|---|
| D-002 | Keep conversation logs for 30 days, not 90 | Privacy | Dana | 2027-01-20 | Active | Weekly sync, 2027-01-20 |
| D-003 | Build the prototype on the 30 current articles and keep 2027-02-19 | The other 20 articles won't be ready until about 2027-03-01 | Priya | 2027-01-20 | Active | Priya's reply to the weekly sync update, 2027-01-20 |

### Changes

| ID | Change requested | Effect on scope | Effect on schedule | Effect on cost | Requested by | Approver | Status | Source |
|---|---|---|---|---|---|---|---|---|
| C-001 | Answer questions using customers' own account data | Adds an item now listed as out of scope | About 3 more weeks, plus another security review (rough guess) | Not given | Dana | Dana | Proposed | Weekly sync, 2027-01-20 |

## AI Chatbot: Stakeholders

No changes.
