![Task 3: Manage and control changes](../assets/d3t03.svg)

# Manage and Control Changes

**Domain III: Business Environment, Task 3** | Reading time: about 35 minutes, plus 30 minutes of practice

Change is not the enemy of a project. Uncontrolled change is. The purpose of change control is not to say no. It is to make sure that yes is said by the right person, with the price on the table, and that everyone then works from the same version.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 21: The cable*
>
> Ffion found it with her own hands. She was tracing a fault in the yard, on vessel two, and the data cable was not where the drawing said.
>
> Marek had moved it. There had been a good reason: the old route ran past the new vent that the fire service had asked for. He had told the yard foreman, the foreman had done it that afternoon, and it was a tidy piece of work.
>
> The drawing for vessel three still showed the old route. The maintenance manual showed the old route. The interface test that Ffion's team had written assumed a connector which was now behind a sealed panel.
>
> "It was obviously right," said Marek.
>
> "Probably," said Nadia. "Who else knows?"
>
> The same morning she had a petition from Northbank for a late Saturday sailing, a request from Priya's users for phone charging points, and a note from Tom that a lorry had destroyed a fender at the Selby berth and he intended to replace it today, with a different type, because the old type was obviously the reason it broke.

**Before you read on:** four changes are on the desk. Which can wait for a meeting, and which cannot?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 3.1 | Execute the change control process | Is the route being followed? |
| 3.2 | Communicate the status of proposed changes | Do people know where their request stands? |
| 3.3 | Implement approved changes | Did it actually happen, fully? |
| 3.4 | Update project documentation | Do the records match reality? |

---

### Where changes come from

| Source | Example |
|---|---|
| Customer or user request | A new feature |
| Regulation | A new safety rule |
| Error or omission | A requirement missed |
| Risk response | Added protection |
| Defect | Repair or redesign |
| External event | Price rise, supplier failure |
| Improvement | A better method |

Kinds often named: **corrective action** (bring performance back into line), **preventive action** (avoid a future deviation), **defect repair** (fix a faulty item) and **updates** to documents or plans.

---

### 3.1 The change control process

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Request raised<br/>and logged"] --> B["Assess impact"]
    B --> C["Recommend"]
    C --> D["Decide<br/>(authority)"]:::key
    D -->|Approved| E["Update plans<br/>and implement"]
    D -->|Rejected| F["Record and explain"]
    D -->|Deferred| G["Revisit date"]
    E --> H["Verify and close"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

| Step | Detail |
|---|---|
| Log | Description, requester, date, reason |
| Assess | Scope, schedule, cost, quality, resources, risk, benefits, compliance |
| Options | Including doing nothing |
| Decide | By the person or board with authority |
| Communicate | To requester and affected people |
| Implement | Update baselines, plans, documents; do the work |
| Verify | Confirm it works and nothing else broke |
| Close | Record outcome |

The **change management plan** states the form, the route, authority levels, who sits on the **change control board (CCB)**, timescales and the emergency procedure.

**The classic exam sequence** when a change is requested in a predictive setting: evaluate the impact first, then submit the request for decision, then, if approved, update and implement. Do not implement before approval; do not refuse before analysis.

#### Impact assessment

| Area | Question |
|---|---|
| Scope | What is added, removed or altered? |
| Schedule | Is the critical path affected? |
| Cost | One-off and running costs? |
| Quality | New tests, standards? |
| Resources | Who, and what stops? |
| Risk | New, changed or removed? |
| Contracts | Variation needed? |
| Benefits | Better or worse? |
| Compliance | Any approval needed? |

#### Emergency changes

Where delay would cause serious harm, an **emergency route** lets a named person act at once. It still requires a record, review afterwards and updated documents. Emergency is not a synonym for urgent because someone is impatient.

---

### 3.2 Communicate status

Keep a **change log** that people can see.

| ID | Request | Requester | Status | Decision date | Note |
|---|---|---|---|---|---|
| CR-31 | Extra ramp rail | Operations | Approved | 4 May | In build |
| CR-32 | Colour change | Marketing | Rejected | 4 May | Cost outweighs value |
| CR-33 | Late sailing | Mayor | Assessing | due 18 May | |

Tell the requester when to expect a decision, and explain rejections with reasons. Silence produces workarounds.

---

### 3.3 Implement approved changes

| Action | Why |
|---|---|
| Assign an owner | Approval alone does nothing |
| Update baselines where affected | Measurement stays valid |
| Plan the work | Resources and sequence |
| Vary contracts | Suppliers work to the current agreement |
| Verify | Effect and side effects |

---

### 3.4 Update documentation

After an approved change, check: requirements, traceability, scope statement and WBS, schedule, budget, risk register, quality plan and tests, designs and drawings, contracts, training and manuals, communications.

**Configuration management** controls versions of products and documents.

| Activity | Meaning |
|---|---|
| Identification | Name the controlled items and versions |
| Control | Manage changes to them |
| Status accounting | Record what version exists where |
| Audit | Check that reality matches records |

---

### Change in agile and hybrid work

In agile delivery, change within the backlog is normal. New ideas are added; the product owner orders them; the team pulls what fits. The current iteration's goal is protected, and if it becomes obsolete the product owner may cancel the sprint in Scrum.

| Type of change | Route |
|---|---|
| New or reordered backlog item within vision and budget | Product owner |
| Change to funded objective, fixed contract, budget or compliance | Governance |
| Change to how the team works | Team |

In hybrid work, state in advance which route applies to which part, and check that a backlog change does not alter a baselined interface.

### Managing the flow of requests

| Problem | Response |
|---|---|
| Too many small requests | Batch them; delegate limits |
| Slow decisions | Regular short board; thresholds |
| Bypassing | Make the route easy and visible |
| Repeated rejected requests | Explain criteria; revisit if facts change |

---

### Change control in depth: writing an impact assessment

A decision maker should be able to decide from one page.

| Heading | Example |
|---|---|
| Request | Add a second delivery address per customer |
| Reason | 12% of support contacts concern this |
| Affects | Checkout, database, two reports, help pages |
| Effort and cost | 25 days; no new licences |
| Schedule | Two weeks on current path unless item Z is deferred |
| Risks | Address errors in existing orders |
| If we do nothing | Support contacts continue |
| Options | Full now; simple version now; next release |
| Recommendation | Simple version now, defer item Z |

The line "if we do nothing" is the one most often left out and most often needed.

### The hidden cost of change

A change late in the life cycle costs more than its own work. It disturbs plans, requires retesting, interrupts people and can unsettle suppliers. It may still be worth it. Include these effects in the estimate so that the decision is informed.

### Freeze points

Some choices become expensive to alter after a date: ordering long-lead items, pouring foundations, printing. Publish these **last responsible moments** so that requesters know when to speak. In adaptive work the same idea appears as delaying a decision until it must be made, and no longer.

### Change and contracts

A project may approve a change that a contract does not yet reflect. Until the variation is agreed by authorized people, the supplier is bound to the old terms, and you may be exposed to claims for work you asked for informally. Coordinate the internal decision and the contract change.

### Measuring the change process

| Measure | What it shows |
|---|---|
| Time from request to decision | Is the route too slow? |
| Share approved | Are requests well filtered? |
| Changes found unapproved | Is the process bypassed? |
| Rework caused by changes | Is assessment thorough? |
| Source of changes | Where is requirements work weak? |

A rush of changes from one source is a signal to fix something upstream.

---

### Second example: change in a fixed-price engagement

A firm builds a booking system for a client under a fixed price. During a demonstration the client says, "Of course it should handle group bookings."

**Check the agreement.** The statement of work lists individual bookings. Group bookings are not mentioned, neither included nor excluded.

**Do not argue first.** Ask what the client means and why: tour operators, about a tenth of revenue.

**Assess.** Payments, seat allocation and cancellations all change. About six weeks.

**Options.** A full variation; a simple version allowing staff to enter groups manually; a later phase.

**Decide together.** The client's authorized representative chooses the manual version now as a paid variation and the full version later. It is written and signed before work starts.

**Learn.** The supplier adds a question on group and bulk use to its requirements checklist, and an explicit exclusions section to its statements of work.

Notice that both parties behaved reasonably. The dispute that did not happen was prevented by assessing before anyone said "that was included" or "that is extra".

### Saying no, or not yet

A rejection explained well keeps trust: what was asked, what was weighed, why the answer is no for now and what would change it. A vague "maybe later" keeps the request alive in the requester's mind and nowhere else.

### Explain it in your own words

Explain the order of steps for a change in a predictive project, how the route differs for a new idea in an agile team and what you must update after approval.

---

### Reading exam questions on change

**Identify the delivery approach.** A backlog, product owner or sprint points to adaptive handling. A baseline, contract or change board points to formal change control.

**Identify the stage.** Is the change merely requested, already approved, or already done without approval? Each has a different next step.

| Stage | Usual next step |
|---|---|
| Just requested | Understand and assess impact |
| Assessed | Submit to the decision maker |
| Approved | Update plans and documents, implement |
| Rejected | Record and inform |
| Done without approval | Assess, regularize or remove, fix the cause |

**Walk-through.** *The change board approved a new interface last week. What should the project manager do?* The decision is made; answers about assessing it again are behind the situation. Update the affected plans, tell the people concerned and make sure the work is scheduled.

**Walk-through.** *A client's engineer asks your technician on site to move a sensor "while you're here".* The technician should not do it on that request. Record it and route it, however small and friendly.

**Walk-through.** *A product owner adds items every day of the sprint.* This is not a change control matter. It is a working agreement: help the product owner put new ideas in the backlog and protect the sprint goal.

---

### A change calendar

Where many changes affect the same users or systems, publish a calendar showing what is released when and any **freeze periods** during peaks. It prevents two changes colliding, gives operations time to prepare and makes the cost of a late addition visible to the person asking for it.

---

### Case walkthrough: the office fit-out

*Halfway through, a department head wants a second meeting room.*

**Log** it. **Assess**: walls, ventilation, fire exits, three weeks on the critical path, a set cost and loss of six desks. **Options**: build it; convert an existing space; phone booths instead; nothing. **Recommend** booths. **Decide**: the sponsor, since it exceeds tolerance. The head chooses booths when shown the desks lost. **Implement**: order, update plan, drawings and budget, tell the contractor in writing. **Verify**: check fire compliance after installation.

### Commonly confused

| Pair | The difference |
|---|---|
| Change request and issue | Proposal to alter, against current problem |
| Change management and organizational change management | Controlling project changes, against helping people adopt change |
| Change control and configuration management | Decisions, against versions |
| Corrective action and defect repair | Fix performance, against fix an item |
| Backlog reorder and change request | Adaptive prioritization, against altering a baseline or agreement |

### Worked scenarios

**Scenario A.** *The customer asks the team directly for a change.* The team member refers it into the process and does not implement it.

**Scenario B.** *An approved change causes a new defect.* Assess, repair, and review whether impact analysis missed something.

**Scenario C.** *A change was implemented without approval.* Do not simply reverse it blindly. Assess it, submit it retrospectively, decide whether to keep or remove it and address why the process was skipped.

**Scenario D.** *A rejected requester complains to the sponsor.* Share the analysis. The decision stands unless those with authority reopen it.

---

### Judgement drills: change

**The tiny change.** "It's only a label." Check whether anything controlled depends on it. If the team has delegated authority, use it and record.

**The urgent executive.** A senior leader wants a change today. Fast-track the assessment; do not skip it.

**The free change.** A supplier offers an upgrade at no charge. It may still affect tests, training and support. Assess it.

**The verbal variation.** A site lead told a contractor to proceed. Confirm in writing at once through the authorized person and record cost and time effects.

**The deferred forever.** Requests marked "later" pile up unreviewed. Give each a revisit date or close it honestly.

**The combined request.** Five small items together exceed tolerance. Treat the whole, not the pieces.

**The regulatory must.** A mandatory change still needs assessment and a plan; the decision is how, not whether.

**The withdrawn request.** Record the withdrawal and remove any work already scheduled for it.

---

### Extended example: one change from request to closure

A food processor is building a new cold store. A customer's new rule requires storage two degrees colder.

**Log.** Requester: sales director. Reason: customer contract from next spring.

**Assess.** Refrigeration plant needs a larger compressor: supplier variation. Panels are adequate. Electrical supply must be checked. Running cost rises. Commissioning tests change. Schedule: the compressor has an eight-week lead time and is on the critical path by three weeks. Compliance: the refrigerant quantity crosses a level that needs an added leak detection system.

**Options.** Upgrade now; upgrade one of two chambers; decline the customer.

**Recommend.** One chamber now, sized pipework for the second later.

**Decide.** Above the sponsor's limit, so the board. Approved with the compressor order released at once.

**Communicate.** Sales, operations, the installer, finance and the customer each get what affects them.

**Implement.** Vary the contract. Update the design, budget, schedule baseline, test plan, risk register and operating manual. Add the leak detection item.

**Verify.** Commissioning holds the chamber at the new temperature under load. The second chamber's pipework is inspected while still visible.

**Close.** The log records the outcome, the final cost against estimate and the lesson that customer rules should be checked at design review.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Attitude | Controlled against baseline | Expected and welcomed | By part |
| Authority | CCB and sponsor | Product owner within limits | Defined routes |
| Record | Change log | Backlog history | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| New request | Assess impact first | Saying yes or no at once |
| Approved change | Updating plans and telling people | Stopping at approval |
| Unapproved change found | Assess and regularize or reverse | Ignoring it |
| Agile new idea | Backlog and product owner | Formal board for every story |
| Contract work | Written variation | Verbal instruction |

### Key terms

Change request, change log, change control board, impact assessment, emergency change, baseline, configuration management, variation.

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 21: Two piles*
>
> The fender could not wait: a ferry was due alongside in three hours. Tom replaced it, with the same type, under the emergency rule, and raised his case for a different type properly. The survey later showed that the lorry had been reversing without a marshal. The fender had been fine.
>
> The cable was harder, because it was already done and was right. Nadia did not ask the yard to move it back. Marek raised it after the fact, the impact was assessed, the drawings, manual and test were changed, and vessel three got the new route. It took Ffion two days. Marek read the estimate of those two days twice.
>
> "I'd have filled in the form," he said, "if the form took less time than the cable."
>
> That was fair. The form for changes inside the yard shrank to one page with a twenty-four-hour answer.
>
> The charging points went to Priya and Marek together, and in. The Saturday sailing went to the board with crew hours, battery cycles and fare forecasts. It was approved for the summer, with a date to review it. Pryce was sent the reasons for "summer" before the newspaper was.

**Check your answer.** The fender could not wait, and used the emergency route. The others could be assessed, however briefly.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A customer requests a change to a baselined deliverable. What should the project manager do **first**?

- A. Implement it.
- B. Reject it.
- C. Evaluate its impact.
- D. Change the baseline.

**Question 2.** A change has been approved. What comes next?

- A. Nothing; approval completes it so no other action is needed.
- B. Ask the requester to do it alone and report back.
- C. Delete the change log entry.
- D. Update the affected plans and documents and carry out the work.

**Question 3.** Which document tracks the status of change requests?

- A. Change log
- B. Risk register
- C. Stakeholder register
- D. Team charter

**Question 4.** In Scrum, a stakeholder has a new idea mid-sprint. What happens?

- A. The developers stop everything.
- B. It goes to the product backlog for the product owner to order.
- C. The Scrum Master adds it to the sprint straight away.
- D. A change board must meet first.

**Question 5.** A burst pipe threatens equipment and the emergency route exists. What is correct?

- A. Wait for the monthly board.
- B. Act and never record it.
- C. Raise a normal request and wait in the normal queue.
- D. Act under the emergency procedure, then record and review.

**Question 6 (graphic-based).**

| Change | Cost | Delay |
|---|---|---|
| P | 4,000 | 0 days |
| Q | 30,000 | 0 days |
| R | 2,000 | 15 days |

The project manager may approve changes up to 5,000 with no delay to milestones; R delays a milestone. Which can the project manager approve?

- A. P only
- B. P and R
- C. Q only
- D. All three

**Question 7.** A team member has already made an unapproved change that works well. What should the project manager do?

- A. Praise it and say nothing.
- B. Reverse it at once without analysis and restore the earlier version.
- C. Assess its impact, put it through the process and address why it was bypassed.
- D. Hide it from the board.

**Question 8.** What does configuration management mainly ensure?

- A. Stakeholders are happy
- B. The right versions of items are identified and controlled
- C. Costs are reimbursed as incurred
- D. The team is staffed

### Case set (questions 9–11)

*A project builds lab equipment with a supplier. An engineer asks the supplier by phone to use a stronger bracket. The supplier agrees, later invoices extra and ships a part that does not match the drawings.*

**Question 9.** What went wrong?

- A. The bracket was too strong for the load.
- B. The supplier was consulted too late.
- C. A change bypassed authorization and written variation.
- D. The drawings existed.

**Question 10.** What should the project manager do **first**?

- A. Refuse to pay and end the contract early.
- B. Pay without review.
- C. Blame the engineer publicly.
- D. Establish the facts and assess the change's effect.

**Question 11.** What should follow if the change is kept?

- A. Approve it through the right authority, vary the contract and update drawings and tests.
- B. Leave the drawings as they are and record the difference in the final report.
- C. Tell nobody.
- D. Order every part twice.

**Question 12. (Choose two.)** Which are part of impact assessment?

- A. Effect on schedule and cost
- B. The requester's seniority
- C. New or changed risks
- D. The font of the form
- E. The number of emails received

**Question 13.** A requester has heard nothing for a month. What would have prevented frustration?

- A. Rejecting all requests
- B. A visible log with a decision date and communication of status
- C. Approving everything
- D. Removing the requester from the register so that the log stays manageable

**Question 14.** Five minor additions, each within the project manager's limit, together double it. What is appropriate?

- A. Approve them one by one.
- B. Approve the first and hide the rest.
- C. Stop logging small items to save time.
- D. Treat their combined effect and escalate accordingly.

**Question 15 (matching).**

| Item | Meaning |
|---|---|
| 1. Corrective action | P. Fixes a faulty deliverable |
| 2. Preventive action | Q. Brings performance back into line |
| 3. Defect repair | R. Records versions and where they are |
| 4. Status accounting | S. Avoids a likely future deviation |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** Analysis precedes decision.

**2: D.** Approval is only a decision.

**3: A.** The change log.

**4: B.** The sprint goal is protected.

**5: D.** Act, then document.

**6: A.** Q exceeds the cost limit and R delays a milestone.

**7: C.** Regularize or remove it on evidence and fix the cause.

**8: B.** Version identity and control.

**9: C.** Informal instruction created a change.

**10: D.** Facts first.

**11: A.** Records must match reality.

**12: A and C.** Seniority and fonts are not impacts.

**13: B.** Visibility and dates.

**14: D.** Avoid splitting to escape control.

**15: 1-Q, 2-S, 3-P, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** log, assess, decide at the right level, implement fully, update the records and tell people.

| Enabler | Remember |
|---|---|
| 3.1 Execute | Impact before decision |
| 3.2 Communicate | Visible log, reasons, dates |
| 3.3 Implement | Owner, plans, contracts, verify |
| 3.4 Update | Every affected document and version |

**Flashcards**

| Front | Back |
|---|---|
| First response to a change? | Assess impact |
| Emergency change? | Act, then record and review |
| Agile new idea? | Backlog, product owner |
| Unapproved change found? | Assess, regularize or reverse |
| Configuration management? | Control of versions |

<!-- nav -->
Previous: [Task 2: Plan and manage project compliance](Task2_%20Plan%20and%20manage%20project%20compliance.md) | [Contents](../README.md) | Next: [Task 4: Remove impediments and manage issues](Task4_%20Remove%20impediments%20and%20manage%20issues.md)
<!-- /nav -->
