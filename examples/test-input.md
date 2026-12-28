# Test input: AI Chatbot project

Everything here is made up, including the people, vendors, costs and client.

# Part 1: Current project pages

## AI Chatbot: Project Home

| Field | Value |
|---|---|
| Goal | Let platform users get answers from help content without contacting support |
| Sponsor | Dana |
| Project lead | Priya |
| Phase | Planning |
| Status | On track |
| Jira project | CHAT |
| Last updated | 2027-01-13 |

### Open questions

| ID | Question | Owner | Needed by | Status | Source |
|---|---|---|---|---|---|
| Q-001 | Which AI model vendor will we use? | Marcus | 2027-01-29 | Open | Kickoff, 2027-01-11 |

## AI Chatbot: Scope and Requirements

### In scope

- Answers drawn from published help articles
- Internal pilot with company staff
- English only

### Out of scope

- Answers that use customers' own data
- Taking actions in the platform for the user
- Mobile app

### Requirements

| ID | Requirement | Priority | Acceptance criteria | Status | Spec or Jira link | Source |
|---|---|---|---|---|---|---|
| REQ-001 | Answer questions using help articles and link to the article used | Must | At least 45 of 50 test questions answered correctly with the right link | Draft | | Kickoff, 2027-01-11 |
| REQ-002 | Only use content the user is allowed to see | Must | Test users with limited roles never receive restricted content | Draft | | Kickoff, 2027-01-11 |
| REQ-003 | Hand off to support when the chatbot can't answer | Must | A support ticket is created with the conversation attached | Draft | | Kickoff, 2027-01-11 |
| REQ-004 | Keep conversation logs for 90 days | Should | Logs older than 90 days are deleted automatically | Draft | | Kickoff, 2027-01-11 |

## AI Chatbot: Schedule and Budget

### Milestones

| ID | Milestone | Baseline date | Forecast date | Owner | Status | Source |
|---|---|---|---|---|---|---|
| M-001 | Requirements approved | 2027-01-22 | 2027-01-22 | Priya | In progress | Kickoff, 2027-01-11 |
| M-002 | Model vendor selected | 2027-01-29 | 2027-01-29 | Marcus | In progress | Kickoff, 2027-01-11 |
| M-003 | Working prototype | 2027-02-19 | 2027-02-19 | Marcus | Not started | Kickoff, 2027-01-11 |
| M-004 | Security review complete | 2027-03-05 | 2027-03-05 | Tom | Not started | Kickoff, 2027-01-11 |
| M-005 | Internal pilot starts | 2027-03-15 | 2027-03-15 | Priya | Not started | Kickoff, 2027-01-11 |
| M-006 | Launch go/no-go | 2027-04-09 | 2027-04-09 | Dana | Not started | Kickoff, 2027-01-11 |

### Budget

| ID | Item | Baseline | Forecast | Actual to date | Source |
|---|---|---|---|---|---|

## AI Chatbot: Risk Register

| ID | Risk | Likelihood | Impact | Owner | Response | Status | Source |
|---|---|---|---|---|---|---|---|
| R-001 | The chatbot gives wrong answers that users trust | Medium | High | Priya | Test against 50 real questions; link every answer to its article | Open | Kickoff, 2027-01-11 |
| R-002 | Help articles are out of date, so answers are too | High | Medium | Elena | Review the 50 most-read articles before the prototype | Open | Kickoff, 2027-01-11 |
| R-003 | A user sees content they aren't allowed to see | Low | High | Marcus | Test permissions with limited roles before the pilot | Open | Kickoff, 2027-01-11 |

## AI Chatbot: Decision and Change Log

### Decisions

| ID | Decision | Reason | Decided by | Date | Status | Source |
|---|---|---|---|---|---|---|
| D-001 | Pilot with company staff before any customers | Find wrong answers before customers do | Dana | 2027-01-11 | Active | Kickoff, 2027-01-11 |

### Changes

| ID | Change requested | Effect on scope | Effect on schedule | Effect on cost | Requested by | Approver | Status | Source |
|---|---|---|---|---|---|---|---|---|

## AI Chatbot: Stakeholders

| ID | Name | Role | What they need | How to update them | Source |
|---|---|---|---|---|---|
| S-001 | Dana | Sponsor | Cost, dates and launch risk | Weekly sync | Kickoff, 2027-01-11 |
| S-002 | Priya | Project lead | Everything | Weekly sync | Kickoff, 2027-01-11 |
| S-003 | Marcus | Lead developer | Clear requirements | Weekly sync, Jira | Kickoff, 2027-01-11 |
| S-004 | Elena | Help content owner | Which articles matter most | Weekly sync | Kickoff, 2027-01-11 |
| S-005 | Tom | Security lead | Data flows and vendor details | Weekly sync | Kickoff, 2027-01-11 |

# Part 2: Meeting notes to process

Chatbot weekly sync, Wed Jan 20 2027
there: Dana, Priya, Marcus, Elena, Tom

- marcus finished comparing vendors. leaning vendor B, cheaper and faster. Dana wants to see the numbers before she signs off
- Elena went through the top 50 articles, 20 of them are out of date. she's the only writer. says she won't finish til around Mar 1 so prototype is going to slip. Marcus says no, he can demo on the 30 good ones, Feb 19 is fine. moved on
- Tom - pen test firm can't start til Mar 8, report comes Mar 19. quote is $9,500
- Dana asked if it can answer questions about the customer's own account data, says they'll ask for it on day one. Priya guesses 3 more weeks plus security would have to look again
- logs: Tom doesn't like 90 days, privacy. Dana agreed, go with 30
- Priya still worried about it making stuff up
- Tom also said Northfield Supply's contract has a clause about not sending their data to outside AI companies w/o written consent, need to look at that before customers get it
- do we have to tell users they're talking to AI? someone should ask legal
- Priya writing the 50 test questions by Jan 29
- next sync Jan 27
