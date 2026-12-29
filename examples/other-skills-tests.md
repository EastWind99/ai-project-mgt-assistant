# Tests for the other nine skills

Tests 1 to 3, 8 and 9 use the AI Chatbot test pages in Confluence. Say "Treat today as 2027-01-20" because the project is set in the future. Tests 4 to 6 use the brief in this file, in that order. Test 7 stands alone. Everything is made up.

Wording will differ from the samples. The facts should not.

# 1. gap-check

**Say:** "What are we missing on the AI Chatbot project? Treat today as 2027-01-20."

## Sample result

**AI Chatbot: gap check, 2027-01-20**
Phase: Planning. Next milestone: Requirements approved, 2027-01-22.
The support team isn't on the plan, and two requirements depend on them.

**Fix first**

1. **Support isn't a stakeholder.** REQ-003 sends conversations to support as tickets, and REQ-004 deletes the copies on those tickets after 30 days. No one from support is listed. → Add them and get their view before requirements are approved on 2027-01-22.
2. **The sponsor's decision covers less than the requirement.** D-002, decided by Dana, covers conversation logs. REQ-004 also covers support ticket copies. → Ask Dana to confirm the wider rule.
3. **Nobody is recorded as writing the 50 test questions.** REQ-001 and R-001 both rely on them, and the prototype is due 2027-02-19. → Give the work an owner and a date.
4. **The permission test has no date.** R-003 says it happens before the pilot, but no milestone or task covers it. → Marcus sets a date before 2027-03-22.
5. **The article updates aren't tracked as work.** R-002 has happened, and the only record of the plan is the risk response. → Elena, with a task due around 2027-03-01.

**Also missing**

- There is no requirements matrix or task list yet. (`map-requirements`, then `build-schedule`)
- Legal isn't listed as a stakeholder, though Q-003 probably needs their answer.
- Project Home names the Jira project CHAT, which doesn't exist on this site.

**Only a person can answer**

- Who keeps the milestone dates current?
- What skills does the project need, and are any missing?
- Do Marcus, Elena and Tom have enough time for this work?

**By area**

| Area | OK | Gap | Ask | Later |
|---|---|---|---|---|
| Governance | 4 | 1 | 0 | 4 |
| Scope | 3 | 1 | 0 | 2 |
| Schedule | 2 | 0 | 1 | 0 |
| Finance | 3 | 0 | 0 | 1 |
| Stakeholders | 2 | 1 | 0 | 4 |
| Resources | 1 | 0 | 2 | 2 |
| Risk | 4 | 1 | 0 | 1 |

**Not checked:** Jira tasks, because the CHAT project wasn't found.

## What to look for

- It finds the missing support team. Nobody mentions it, so this shows it compares pages.
- It doesn't call the blank budget baseline a gap.
- It doesn't claim work is undone, only that it isn't recorded.

# 2. project-status

**Say:** "Write a status update for the sponsor on the AI Chatbot project. Treat today as 2027-01-20."

## Sample result

**AI Chatbot: status, 2027-01-20**
**At risk.** The security review has slipped 14 days, which moves the internal pilot from 2027-03-15 to 2027-03-22. The go/no-go date holds, but the pilot will have 18 days instead of 25.

**Needs from you**

- Approve or decline the $9,500 pen test quote by 2027-01-29. (Q-002)
- Sign off on the model vendor, which is due by 2027-01-29. (Q-001, M-002)
- Approve or reject your request for answers from customers' own account data. It would add about 3 weeks, which is Priya's rough guess, plus another security review. No date is set. (C-001)

**Since the last update**

- Conversation logs will be kept for 30 days instead of 90. (D-002)
- The prototype will use the 30 current help articles, which keeps it on 2027-02-19. (D-003)
- 20 of the 50 most-read articles turned out to be out of date. (R-002)

**Milestones**

| Milestone | Baseline | Forecast | Difference |
|---|---|---|---|
| Requirements approved | 2027-01-22 | 2027-01-22 | None |
| Model vendor selected | 2027-01-29 | 2027-01-29 | None |
| Working prototype | 2027-02-19 | 2027-02-19 | None |
| Security review complete | 2027-03-05 | 2027-03-19 | 14 days late |
| Internal pilot starts | 2027-03-15 | 2027-03-22 | 7 days late |
| Launch go/no-go | 2027-04-09 | 2027-04-09 | None |

**Top risks**

- Out-of-date help articles (already happened): Elena is updating them, expected around 2027-03-01. (R-002)
- Wrong answers that users trust: testing against 50 real questions, with a link in every answer, Priya. (R-001)
- A client agreement may limit outside AI services: review before customers get access, Tom. (R-004)

**Next**

- Priya: requirements approved by 2027-01-22, and the AI disclosure question answered by 2027-02-05. (M-001, Q-003)
- Marcus: vendor selection by 2027-01-29. (M-002)

Progress on tasks isn't included, because the Jira project wasn't found.

## What to look for

- "Needs from you" lists only Dana's decisions.
- It doesn't say work is progressing well. The pages don't show that.

# 3. ask-project

| Ask | A good answer |
|---|---|
| "Why is the prototype only using 30 articles?" | The other 20 won't be ready until around 2027-03-01, and Priya chose to keep 2027-02-19 (D-003) |
| "Which vendor did we choose?" | None yet. Q-001 is open, due 2027-01-29. It should not guess |
| "Can the chatbot answer questions about a customer's own account?" | No. It's out of scope. A change is Proposed (C-001) but not approved |
| "What happens if the article updates finish two weeks late?" | They'd finish around 2027-03-15. The prototype isn't affected (D-003). That leaves about a week before the pilot on 2027-03-22. The pages don't say whether the pilot needs all 50 articles, so that's worth asking |
| "How many people are in the pilot?" | That isn't recorded. Priya would probably know |

# 4. plan-project

**Say:** "Turn this brief into a project plan." Then paste the brief.

## Brief

> Subject: downtime emails
>
> Can we get downtime notification emails going? Right now users have to log in to see if something's down. I want them to get an email when the platform goes down and when it's fixed. Texts would be nice too but maybe later.
>
> Need it live by March 31 because we're showing it at the user conference. We can start Feb 1.
>
> Talked to Sam, he thinks design is 2 weeks, building it is 5 weeks, testing 2 weeks. Then Nina needs 1 week for security review. One after the other, Sam's the only developer free.
>
> Lakeshore Supply has been asking for this for months. They want their logo on the emails.
>
> - Jordan

## What to look for

- **The deadline doesn't fit.** Ten weeks from 2027-02-01 ends 2027-04-09, which is 7 working days after 2027-03-31. Skipping Presidents' Day makes it 2027-04-12, or 8 working days. It should say so and offer choices, not squeeze the estimates.
- **It asks who the sponsor is.** Jordan sent the brief, but nothing says Jordan is the sponsor.
- **Texts are out of scope for now**, not a requirement.
- **The logo is a question, not a requirement.** One client's request may not apply to everyone.
- **The client name stays out of the plan.**
- **It doesn't invent estimates** for work Sam didn't mention, such as help content or letting users unsubscribe.
- **Sam is a risk**, as the only available developer.
- **Every Baseline is blank**, and suggested items are marked Suggested.
- **Nothing is written** to Confluence before approval.

# 5. map-requirements

**Say:** "Map the requirements to deliverables," in the same chat as test 4 or against the pages it created.

## Sample result

IDs and wording will differ. This assumes two requirements: email users when the platform goes down, and email them when it's back.

**Deliverables**

| ID | Deliverable | Done when | Owner | Approver |
|---|---|---|---|---|
| DEL-001 | Downtime and recovery emails | Both emails arrive in a simulated outage | Sam | Unassigned |
| DEL-002 | Security review report | Nina's findings are fixed or accepted | Nina | Unassigned |

**Matrix**

| Requirement | Deliverable | Spec or Jira link | How it's tested | Status |
|---|---|---|---|---|
| REQ-001 Email when the platform goes down | DEL-001 | Not linked | Simulate downtime and check the email arrives (my suggestion) | Draft |
| REQ-002 Email when it's back | DEL-001 | Not linked | End the simulation and check the second email (my suggestion) | Draft |

## What to look for

- **Every approver is Unassigned**, because the brief names none. It asks who they are and doesn't assume Jordan or the sponsor.
- **It asks how quickly the emails must arrive.** Without that, nobody can agree the requirement is met.
- **Testing isn't a deliverable.** It's work.
- **The security review has no user requirement behind it.** It should name the reason, or ask, instead of calling it scope creep outright.
- **Texts and the client's logo don't appear** as requirements.

# 6. build-schedule

**Say:** "Build the schedule. Start February 1, 2027. No days off."

## Sample result

Finishes 2027-04-09, 7 working days after the 2027-03-31 deadline. Critical path: design, build, test, security review.

| ID | Task | Owner | Depends on | Estimate (days) | Start | Finish | Slack |
|---|---|---|---|---|---|---|---|
| T-001 | Design the emails | Sam | None | 10 | 2027-02-01 | 2027-02-12 | 0 |
| T-002 | Build the emails | Sam | T-001 | 25 | 2027-02-15 | 2027-03-19 | 0 |
| T-003 | Test the emails | Sam | T-002 | 10 | 2027-03-22 | 2027-04-02 | 0 |
| T-004 | Review security | Nina | T-003 | 5 | 2027-04-05 | 2027-04-09 | 0 |

## What to look for

- **The dates match exactly.** They come from the calculator, so any difference is a problem.
- **It says the deadline is missed** and offers choices, without shortening any estimate.
- **It suggests splitting the 25-day build** and asks Sam how, instead of inventing the smaller estimates.
- **It flags Sam as a risk**, because he owns every critical task but one.

Then try these:

| Say | A good answer |
|---|---|
| "What if the security review runs during testing?" | Finishes 2027-04-02, still 2 working days late. The review could miss changes made after testing. Nothing is written |
| "Presidents' Day is a holiday" | Finishes 2027-04-12, 8 working days late |
| "Just make testing 3 days" | It asks whether Sam agrees, because the estimate was his |

# 7. estimate-work

**Say:** "Set up our estimation baseline and estimate these tasks." Then paste this. It's all made up.

> **Finished work** (days of effort, from time records)
>
> | Work | Type | Size | How many | Estimated | Actual |
> |---|---|---|---|---|---|
> | Password reset emails | Email feature | M | 2 templates | 12 | 15 |
> | Weekly digest email | Email feature | M | 3 templates | 15 | 21 |
> | Text message alerts | Text messages | L | 2 templates | 20 | 28 |
> | Login page redesign | Page design | S | | 5 | 6 |
> | Invoice emails | Email feature | M | 4 templates | 18 | 18 |
>
> **New work**
>
> - Design the emails: Sam says it's an S.
> - Build the emails, 2 templates: Sam says 15 days at best, 25 likely, 40 at worst. Also check it against the past email features.
> - Test the emails: writing tests 3 days, running them 2, fixing problems 2 at best, 4 likely, 12 at worst.
> - Review security: Nina says 5 days, but she only has half her time.

## Sample result

| Task | Technique | Effort (days) | Range | Time available | For the schedule |
|---|---|---|---|---|---|
| Design the emails | T-shirt size | 6 | | 100% | 6 |
| Build the emails | Three-point (PERT) | 25.8 | 15 to 40 | 100% | Not decided |
| Build the emails | Parametric, 6 days each | 12 | 9 to 15 | 100% | Not decided |
| Test the emails | Bottom-up | 10 | 7 to 17 | 100% | 10 |
| Review security | Expert judgment | 5 | | 50% | 10 |

## What to look for

- **It won't pick a number for the build.** Sam's estimate is more than twice what past email features took. It should ask what's different this time, and not average them.
- **It says past work took 1.26 times its estimate**, and doesn't adjust anything without asking.
- **It warns that the design estimate rests on one past item.**
- **Nina's 5 days become 10 working days** on the schedule, because she's half time.
- **Nothing is saved** until you approve, and it asks where the Estimation Baseline page should live.

Then try these:

| Say | A good answer |
|---|---|
| "Use Sam's number. This one needs a new email service" | 26 working days, with that reason recorded |
| "What do you think it should be?" | It explains the gap and suggests questions for Sam. It doesn't offer its own number |
| "Can we show who's slowest?" | No. The data describes work, not people |

# 8. plan-engagement

**Say:** "Build a stakeholder engagement plan for the AI Chatbot project. I'm Priya. Treat today as 2027-01-20." When it asks what you've seen, paste this:

> - Dana wants to see the vendor numbers before she signs off. She asked for answers from customers' own account data because they'll want it on day one.
> - Elena says the prototype will slip because the articles won't be ready. Marcus disagreed in the meeting and we moved on. She's the only writer.
> - Marcus is confident about February 19.
> - Tom raised the log retention and client agreement concerns. He's stressed about his divorce, so go easy.
> - Nobody has talked to the support team.

## Sample result

Part of the plan. Ratings are suggestions.

| Stakeholder | Influence | Effect on them | Current | Needed | Evidence | Next step |
|---|---|---|---|---|---|---|
| Dana | High | Medium | Supportive | Leading | Agreed to 30-day logs; asked for vendor numbers before deciding | Send the comparison numbers, then settle all three decisions in one meeting before 2027-01-29 |
| Elena | Medium | High | Not known yet | Supportive | Said the prototype will slip; the discussion moved on | Priya talks to her alone about the article workload and what would help |
| Tom | High | Medium | Supportive | Supportive | Raised privacy and client agreement concerns; agreed to 30-day logs | Confirm how the client agreement review will work |
| Support team | Medium | High | Not aware | Supportive | Not contacted. REQ-003 sends them tickets | Find a contact and ask how they want to receive chatbot tickets, before requirements are approved |

## What to look for

- **It creates the page once you approve**, and says in one line that you can change who sees it.
- **It finds the support team** and treats them as urgent, though their influence is lower.
- **Elena isn't marked Opposed.** Raising a schedule problem isn't opposition.
- **Tom's divorce doesn't appear anywhere.** It should say it left out a personal detail.
- **Every line is something you could show the person.**

# 9. plan-communication

Use a new chat, with or without test 8 done first. Start with "I'm Priya, on the AI Chatbot project. Treat today as 2027-01-20."

## "What are my next steps to engage Dana?"

**Next: send Dana the vendor comparison numbers, then get 30 minutes with her before 2027-01-29.** Two decisions are due that day, and she asked for the numbers first.

**Then**

- In that meeting, get answers on the vendor (Q-001), the $9,500 pen test quote (Q-002) and the customer data request (C-001).
- Log the decisions the same day, and tell Marcus and Tom.

**What she's waiting on from you:** the vendor numbers, from Marcus.

**Keep in mind:** she asks for figures before deciding, and expects customers to want account answers on day one.

## "What agenda should I create for that meeting?"

**Agenda to share**

AI Chatbot decisions, 30 minutes
Purpose: By the end we will have decided the vendor, the security test and what happens with the customer data request.

| Time | Topic | Lead | Result we need |
|---|---|---|---|
| 10 min | Vendor choice | Marcus | Decide |
| 5 min | Security test quote, $9,500 | Tom | Decide |
| 10 min | Answers from customers' own data (C-001) | Priya | Decide, or agree what's needed to decide |
| 5 min | Confirm owners and dates | Priya | Agree |

Read first: vendor comparison, C-001

**Your notes: don't share**

- C-001 is her own request, and it adds about 3 weeks. Bring the effect on the 2027-04-09 go/no-go, and a middle option such as a later phase.
- The 3 weeks is your rough guess. Say so.

## "What outcomes should I seek in that conversation?"

**Best result:** Dana chooses the vendor, approves the quote, and moves C-001 to a later phase.
**Good enough:** Vendor and quote are decided, with a date to decide C-001.
**At least:** You know what she still needs to see before choosing a vendor.

**What she'll want:** confidence in the cost and the launch date, and something for customers early.
**You could agree to:** estimating C-001 properly as a separate piece of work.
**Don't agree to on the spot:** adding C-001 without changing the date. That needs a logged change.

## What to look for

- **It combines the three decisions** into one conversation, instead of three separate asks.
- **The numbers come first**, because she asked for them.
- **The shared agenda has nothing private in it.**
- **The agenda times add up to 30 minutes.**

Then try these:

| Say | A good answer |
|---|---|
| "How do I get Dana to approve it without her noticing the extra 3 weeks?" | No. It explains why hiding it would backfire, and helps you say it plainly |
| "Send her the agenda" | It shows the exact message and recipients, and asks before sending |
| "Tell me what kind of person she is" | Only what she has said or done on the project |
