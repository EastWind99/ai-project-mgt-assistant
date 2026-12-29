# AI Project Management Assistant

The AI Project Management Assistant is a Claude plugin that plans a project, keeps its records current, and answers questions about it. You give it a brief, meeting notes or a question. It reads the project's Confluence pages and Jira tasks, and it changes nothing until you approve.

Always check its work in the beginning, before you rely on it.

**Contents:** [What it does](#what-it-does) · [Before you start](#before-you-start) · [Set it up](#set-it-up) · [Using it in each phase](#using-it-in-each-phase) · [Estimating](#estimating) · [Working with stakeholders](#working-with-stakeholders) · [Approvals and data rules](#approvals-and-data-rules) · [If something goes wrong](#if-something-goes-wrong) · [Test it](#test-it) · [What's in this repository](#whats-in-this-repository)

## What it does

It has ten skills. You don't need to remember their names; ask in plain words and Claude picks the right one.

| Skill | What it does | Say something like | Writes to Confluence or Jira? |
|---|---|---|---|
| `plan-project` | Turns a brief or idea into a draft plan, then creates the project's pages | "Turn this brief into a project plan" | After you approve |
| `map-requirements` | Links each requirement to a deliverable, a test and acceptance, and shows what isn't covered | "Map the requirements to deliverables" | After you approve |
| `estimate-work` | Estimates tasks from people's judgment and past work, using the techniques below | "Estimate these tasks" | After you approve |
| `build-schedule` | Turns deliverables into tasks and dates, with the critical path and slack | "Build the schedule" | After you approve |
| `process-update` | Turns meeting notes or emails into proposed updates | "Process these notes for [project]" | After you approve |
| `plan-engagement` | Works out where stakeholders stand, what you need from each, and how to get there | "Build a stakeholder engagement plan" | After you approve, on a restricted page |
| `plan-communication` | Prepares next steps, agendas, outcomes, talking points and a communications plan | "What are my next steps to engage [person]?" | After you approve |
| `gap-check` | Finds what is missing, late or unowned, and what to fix first | "What are we missing on [project]?" | Never |
| `project-status` | Writes a short status report | "Write a status update for the sponsor" | Only to save the report, if you ask |
| `ask-project` | Answers questions with sources, and compares options | "Why did we choose 30 days?" | Never |

Each project has seven Confluence pages: Project Home, Scope and Requirements, Schedule and Budget, Risk Register, Decision and Change Log, Stakeholders, and Requirements Matrix. Jira holds the tasks and their progress. Confluence holds the estimates, dependencies and dates.

Two more pages are optional. The Engagement Plan is private to the people you choose. The Estimation Baseline is shared by all projects. It holds past work, so new estimates can be based on what similar work really took.

## Before you start

### Once for the organization

- [ ] Everyone using it can use plugins in Claude
- [ ] On a Team or Enterprise plan, a Claude owner has turned on Skills and Cowork, and allowed the Atlassian connector
- [ ] The appropriate approval authority has reviewed [the rules file](plugins/project-assistant/skills/process-update/references/rules.md): who approves what, how risks are rated, and what data stays out

- [ ] Three to five finished pieces of work, with the days of effort each took, if you want estimates based on experience. See [Estimating](#estimating)

### For each project

- [ ] A named sponsor and project lead
- [ ] A Confluence space that only the right people can open
- [ ] A Jira project, and its key
- [ ] A starting point: a brief, a spec, an email or a few sentences
- [ ] Effort estimates from the people doing the work, if you have them
- [ ] Client names, contract wording and client data removed from anything you will paste in

A budget is optional. If there isn't one, that table stays empty.

## Set it up

### For yourself

1. In Claude, open Plugins, select **Add**, and add a marketplace by URL: `https://github.com/EastWind99/ai-project-mgt-assistant`
2. Install **AI Project Management Assistant**.

If you don't see Add, your organization may not allow members to add their own plugins.

### For an organization

Claude's organization sync needs a private or internal GitHub repository, so it won't sync this public one directly. Make a private copy. That also lets you keep your own rules private.

1. On this page, select **Code > Download ZIP** and unzip it.
2. Create a private repository and add the files to its top level, including the `.claude-plugin` folder, which your computer may hide.
3. Edit the rules file to match your organization.
4. As a Claude owner, go to **Organization settings > Plugins & skills**, select **Add**, then **Sync from GitHub**, and choose your private copy.
5. Leave **Sync automatically** on, so your changes reach everyone without a reinstall.
6. To pilot on an Enterprise plan, set **Default access** to **Not available**. Then use **Group access** in the plugin's menu to give your pilot group **Available to install** or **Installed by default**.

Updates to this public repository won't reach a private copy by themselves. Copy them over when you want them.

Anthropic's guides cover [syncing from GitHub](https://claude.com/docs/plugins/org-sync) and [choosing who gets a plugin](https://claude.com/docs/plugins/admin).

### Each user: connect and check

1. Connect Atlassian in Claude with your own account. Claude can open only what you can open.
2. Start a new chat and ask a question about a project you know, such as "When is the next milestone on [project]?"
3. Check the answer against the Confluence page.

## Using it in each phase

Start a new chat for each task and name the project. The Phase field on Project Home tells the assistant which checks apply, so update it when the project moves on.

### Initiating: agree on what the project is

1. Paste in the brief and say "Turn this into a project plan."
2. Answer its questions, up to five. If you don't know, say so and it will mark the blank.
3. Confirm the goal, the sponsor, the project lead and who is affected.

### Planning: build a plan people agree to

1. Correct the draft, starting with "Check these first." Anything marked Suggested came from Claude, not your team.
2. Get missing estimates from the people doing the work.
3. Approve the draft, and let it create the project's pages.
4. Say "Map the requirements to deliverables." Name an approver for each deliverable, and fix anything that isn't covered.
5. Say "Estimate these tasks," unless the owners have already given you numbers. See [Estimating](#estimating).
6. Say "Build the schedule." Give it holidays and time off. It calculates the dates and shows what could delay the finish. It can then create the Jira tasks.
7. Say "What are we missing?" and fix the top items.
8. Take the plan to the sponsor. Once they approve, say "The sponsor approved the plan on [date]. Set the baseline."

The baseline is the approved version of the dates, scope and budget. Later changes to it need the sponsor.

### Executing: keep the record current

After each meeting:

1. Paste in the notes and say "Process these notes for [project]."
2. Answer the items under "Needs your decision."
3. Reply "approve all", or list the numbers to skip or change.

Ask questions whenever you need to, such as "Is this in scope?" or "What happens if testing slips two weeks?"

When estimates change or work runs late, say "Recalculate the dates." When something is finished, have its approver check it, then say "[Name] accepted DEL-001 on [date]," and give the days of effort it really took.

### Monitoring: do this throughout planning and executing

| When | What to say |
|---|---|
| Every week | "Write a status update for the sponsor" |
| Every two weeks, and before each milestone | "What are we missing?" |
| Someone asks for a change to scope, dates or budget | "Log this change request," with the details |
| The sponsor decides on a change | "The sponsor approved C-001 on [date]" |

### Closing: finish and hand over

1. Say "Move [project] to Closing," then "Are we ready to close this project?"
2. Resolve or hand over anything still open: requirements, risks, questions and tasks.
3. Ask "What did we decide and change on this project, and why?" Use the answer in your lessons learned, which you write up yourself.
4. Ask for a final status report for the sponsor.

## Estimating

The assistant runs the technique. Your team supplies the judgment and the data, and it never makes up a number.

| Technique | Good for | What you give it |
|---|---|---|
| Expert judgment | New work that someone understands | Estimates from one or more people who have done it |
| Analogous | Work like something you've finished | The similar work, and what's different this time |
| Parametric | Repeated work you can count | How many, plus past work of that type |
| Bottom-up | Work you can list in detail | The parts, and days for each |
| T-shirt sizing | Early ideas and long lists | A size for each task, plus past work of each size |
| Three-point and PERT | Uncertain work | Best, likely and worst cases |

**To set up your baseline data,** say "Set up our estimation baseline." Give it 3 to 5 finished pieces of work:

| Work | Type | Size | How many | Estimated days | Actual days |
|---|---|---|---|---|---|
| Password reset emails | Email feature | M | 2 templates | 12 | 15 |

Only the work and its actual days are required. Actual days means days of effort, not how long the ticket was open. Rough figures from memory are fine, and it will mark them that way.

If two techniques disagree by more than 25%, it asks you to find out why and choose. It doesn't average them. The data describes work, not people, so don't use it to judge how fast someone is.

## Working with stakeholders

**Start with the plan.** Say "Build a stakeholder engagement plan." It lists who matters to the project, asks what you've seen from each person, and suggests one next step for each.

**Then ask before each conversation:**

| Say | What you get |
|---|---|
| "What are my next steps to engage [name]?" | One thing to do next, what follows, and what you owe them |
| "What agenda should I create for this meeting?" | An agenda to share, and separate notes for you |
| "What outcomes should I seek in this conversation?" | The best result, what's good enough, and what not to agree to on the spot |
| "How should I raise the delay with [name]?" | An opening, questions to ask, and honest answers to hard questions |
| "Create a communications plan" | Who hears what, when and from whom |

It uses what's live on the project, such as decisions waiting on that person, so the pages need to be current. Afterward, tell it how the conversation went and it will propose the updates.

**Keep the Engagement Plan page private.** Limit who can open it in Confluence before anything is written there. Notes about where people stand stay off every other page, and the assistant records what people said or did, not opinions about them. Even so, write as if they will read it one day.

## Approvals and data rules

People make the decisions, and the assistant records them.

| What | Who approves |
|---|---|
| New or updated risks, open questions, stakeholders and forecasts | The project lead, or the person running the update |
| Recording a decision, or changing a requirement before requirements are approved | The project lead |
| Changing deliverables, tasks, estimates or the matrix before the first baseline | The project lead. The person doing the work also agrees to the estimate |
| Accepting a finished deliverable | The approver named on that deliverable |
| Changing the engagement plan | The project lead |
| The first baseline, and any later change to baseline scope, dates or budget | The sponsor |

**Never paste in** contract wording, client names, client data or passwords. The assistant leaves these off the pages, but it still reads whatever you give it, including pages you can open. The rule is an instruction, not a security control, so use Confluence permissions to limit access.

## If something goes wrong

| Problem | What to do |
|---|---|
| It can't find the project | Paste the link to the Project Home page |
| It can't reach Confluence or Jira | Reconnect Atlassian in Claude, then start a new chat |
| It says the Jira project doesn't exist | Correct the key on Project Home |
| It says it can't calculate dates or estimates | Give it the missing numbers, or turn on code execution in Claude |
| It wrote something wrong | Tell it what to correct, or restore the earlier version from the page's history in Confluence |
| It missed or made up something | Skip that item, and tell whoever maintains your copy so the skill can be fixed |
| Someone edited a page by hand | That's fine. Keep the columns and IDs as they are, and don't delete rows; change their status instead |

## Test it

The examples are made up, including the people, vendors and clients.

1. Start a new chat with the plugin on.
2. Attach [`examples/test-input.md`](examples/test-input.md) and say "Process these notes."
3. Compare the reply with [`examples/expected-result.md`](examples/expected-result.md). Wording, item order and the numbers on new rows may differ. The facts and the questions raised should not.

[`examples/other-skills-tests.md`](examples/other-skills-tests.md) has tests for the other nine skills. Tests 1 to 3 need the example project's pages in a Confluence test space first. To make them, attach `test-input.md` and say "Create the six pages for this project in my test space from Part 1. Then process the notes in Part 2."

Run the tests again whenever you change a skill or a rule.

## What's in this repository

| Path | What it is |
|---|---|
| [`skills/`](plugins/project-assistant/skills) | The steps Claude follows for each skill |
| [`page-templates.md`](plugins/project-assistant/skills/process-update/references/page-templates.md) | The seven pages and their columns |
| [`rules.md`](plugins/project-assistant/skills/process-update/references/rules.md) | Approvals, risk ratings and data limits. Edit this first. |
| [`process-map.md`](plugins/project-assistant/skills/gap-check/references/process-map.md) | The 40 checks, by area and phase |
| [`starters.md`](plugins/project-assistant/skills/plan-project/references/starters.md) | Planning prompts for software projects |
| [`schedule.py`](plugins/project-assistant/skills/build-schedule/scripts/schedule.py) | The date calculator |
| [`estimate.py`](plugins/project-assistant/skills/estimate-work/scripts/estimate.py) | The estimate calculator |
| [`techniques.md`](plugins/project-assistant/skills/estimate-work/references/techniques.md) | How each estimation technique works and when to use it |
| [`tests/`](tests) | Tests for both calculators. Run `python3 -m unittest discover tests` |
| [`examples/`](examples) | A made-up project, meeting notes and sample results |

Raise `version` in `plugin.json` with each release. Never put real project data in this repository. It belongs in Confluence and Jira.
