![Task 2: Develop and manage project scope](../assets/d2t02.svg)

# Develop and Manage Project Scope

**Domain II: Process, Task 2** | Reading time: about 35 minutes, plus 30 minutes of practice

Scope is the line between what the project will do and what it will not. Draw it badly and every later number is wrong, because cost and schedule are estimates of a shape nobody has agreed.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 10: Bicycles*
>
> The specification allowed for eight bicycles per vessel.
>
> Nadia knew this because it was a line in a table on page thirty-one, carried over from the old boats, which had been built when cycling across the estuary was something students did by mistake.
>
> Priya's app survey said that on a June morning, forty-one people tried to board the 07:40 with a bicycle.
>
> Marek could fit thirty. It meant losing fourteen seats and moving a bulkhead, and the bulkhead was in drawings the shipyard had already started to price. Tom said bicycles were a trip hazard in a swell. Colin Pryce said Northbank's new cycle path ended at the slipway and would look remarkably foolish if it ended there permanently. Sam asked who would be responsible for strapping them down.
>
> "It's one line," said Leo, looking at page thirty-one.
>
> "It's one line in the document," said Nadia. She was already counting the things it touched: seats, stability calculations, boarding time, the twenty-two-minute cycle, the crew's duties, the grant's passenger-capacity figure.

**Before you read on:** is this a requirement, a scope change, or both? Who should decide?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 2.1 | Define scope | What exactly are we delivering? |
| 2.2 | Obtain stakeholder agreement on project scope | Has the right person said yes? |
| 2.3 | Break down scope | Can we plan, assign and track it? |

---

### Product scope and project scope

| | Product scope | Project scope |
|---|---|---|
| Means | Features and functions of the result | Work needed to deliver it |
| Example | A vehicle that carries five people | Design, testing, tooling, training |
| Checked against | Product requirements | Project management plan |

A third idea, **out of scope**, is as important as either. State exclusions.

---

### 2.1 Define scope

#### Gather requirements

A **requirement** is a condition or capability that must be present to satisfy a need.

| Type | Answers | Example |
|---|---|---|
| Business | Why the organization wants it | Reduce order errors by half |
| Stakeholder | What a group needs | Warehouse staff need to scan with gloves on |
| Functional | What it does | Flags a mismatched item |
| Non-functional | How well | Responds within one second; available 99.5% |
| Transition | What is needed to move across | Migrate open orders |
| Quality and regulatory | Standards to meet | Comply with accessibility law |

| Technique | Good for |
|---|---|
| Interviews | Depth |
| Workshops | Resolving differences |
| Observation and job shadowing | Unspoken needs |
| Questionnaires | Large groups |
| Prototypes, storyboards | Making ideas concrete |
| Benchmarking | Comparing with others |
| Document and interface analysis | Existing rules and connections |
| Context diagram | Showing what connects to the system |

Record requirements with an identifier, source, priority and acceptance criteria. A **requirements traceability matrix** follows each one from source to test.

| ID | Requirement | Source | Design | Test | Status |
|---|---|---|---|---|---|
| R-014 | Scan with gloves | Warehouse workshop | Handheld spec 3.2 | UT-41 | Passed |

It answers two questions: does every need have a delivery, and does every feature have a need?

#### Write the scope statement

A predictive **project scope statement** contains:

- Product scope description
- Deliverables
- Acceptance criteria
- Exclusions

with constraints and assumptions recorded alongside.

Weak: "Improve the website." Strong: "Redesign the booking pages for mobile and desktop, meeting the named accessibility standard. Payment processing is excluded."

#### Scope in adaptive work

The **product backlog** is the living scope: an ordered list of what might be done. The product owner orders it; the team refines it.

A common story format: *As a [user], I want [capability] so that [benefit].*

Good stories are **INVEST** (Bill Wake): independent, negotiable, valuable, estimable, small, testable. A healthy backlog is **DEEP** (associated with Roman Pichler): detailed appropriately, estimated, emergent, prioritized.

Large items are **epics**, split into smaller stories as they near the top.

| Concept | Purpose |
|---|---|
| Acceptance criteria | What makes this item acceptable |
| Definition of done | The quality bar for every increment |
| Definition of ready | An agreed check that an item can be started |

**Story mapping** arranges activities across the top and detail beneath, then slices releases horizontally.

---

### 2.2 Obtain stakeholder agreement

Agreement is what turns a description into a commitment.

| Step | Predictive | Adaptive |
|---|---|---|
| Who agrees | Sponsor, customer, key stakeholders | Product owner with stakeholders |
| When | Before baselining | Continually, at planning and reviews |
| Evidence | Signed or recorded approval | Ordered backlog, accepted increments |

Before asking for approval: walk through exclusions, confirm acceptance criteria, resolve conflicts, and check that approvers have the authority.

The approved scope statement, work breakdown structure and its dictionary form the **scope baseline**. After that, change goes through **change control**.

**Prioritization helps agreement.**

| Method | Idea |
|---|---|
| MoSCoW | Must, should, could, won't |
| Weighted scoring | Criteria and weights |
| Kano | Basic, performance, delight |
| 100-point method | Each voter shares out 100 points |
| Value against effort | Quick wins first |

---

### 2.3 Break down scope

#### The work breakdown structure

A **WBS** divides the total scope into smaller, manageable parts. It is organized around **deliverables**.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart TB
    A["Office relocation"]:::key --> B["Premises"]
    A --> C["Technology"]
    A --> D["People"]
    A --> E["Project management"]
    B --> B1["Lease"]
    B --> B2["Fit-out"]
    C --> C1["Network"]
    C --> C2["Workstations"]
    D --> D1["Seating plan"]
    D --> D2["Induction"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

| Rule | Meaning |
|---|---|
| 100% rule | Children add up to the whole parent: nothing missing, nothing extra |
| Deliverable-oriented | Nouns, not a list of actions |
| Work package | Lowest level, where cost and duration can be estimated and managed |
| Control account | A management point above work packages for measuring performance |
| Planning package | Future work under a control account, not yet detailed |
| One owner | Each work package has one accountable person or team |

The **WBS dictionary** describes each element: work, deliverable, owner, acceptance criteria, estimates, dependencies.

Work packages are later decomposed into **activities** for the schedule. The WBS shows *what*; the schedule shows *when and in what order*.

#### Breakdown in adaptive work

Theme, epic, feature, story, task. The team splits stories into tasks during iteration planning.

---

### Managing scope after agreement

| Problem | Meaning | Response |
|---|---|---|
| Scope creep | Uncontrolled expansion without adjusting time, cost or resources | Assess and route through change control |
| Gold plating | The team adds unrequested extras | Stop; value goes through the product owner or change process |
| Gap | Agreed need not being delivered | Correct the work; check traceability |

**Validate scope** and **control quality** are different:

| | Control quality | Validate scope |
|---|---|---|
| Question | Is it correct? | Is it accepted? |
| Who | Project team or quality | Customer or sponsor |
| Order | Usually first | After quality checks |
| Result | Verified deliverable | Accepted deliverable |

In Scrum, the increment must meet the definition of done, and stakeholders inspect it at the review.

---

### Planning how scope will be managed

Before gathering a single requirement, agree the rules. A **scope management plan** says how scope will be defined, broken down, validated and controlled. A **requirements management plan** says how requirements are collected, prioritized, traced and changed. In small or agile work these can be a page, or a set of working agreements, but the questions still need answers.

### Running a requirements workshop

| Stage | Action |
|---|---|
| Frame | State the goal and what is already fixed |
| Explore | Walk through real situations from start to finish |
| Capture | One need per note, with who and why |
| Probe | "What happens when it goes wrong?" |
| Order | Prioritize together |
| Confirm | Read back and send the record |

Ask about exceptions. Most missed requirements hide in the unusual day: the refund, the power cut, the customer with two accounts.

### Writing good requirements

| Weak | Problem | Better |
|---|---|---|
| "The system should be fast" | Not measurable | "Search results appear within two seconds for 95% of queries" |
| "Easy for staff" | Subjective | "A new employee completes a return unaided within five minutes" |
| "Support all formats" | Unbounded | "Accept PDF, JPEG and PNG up to 10 MB" |
| "Use technology X" | Solution, not need | State the need; record the constraint separately if real |

A useful requirement is necessary, clear, testable, feasible and traceable.

### Acceptance criteria in two styles

A checklist: *Email confirmation is sent. The order number is included. Failed payments send no confirmation.*

A scenario form, often called **Given, When, Then**: *Given a paid order, when payment is confirmed, then a confirmation with the order number is sent within one minute.* The second form translates easily into a test.

### Splitting large items

| Split by | Example |
|---|---|
| Workflow step | Search, then select, then pay |
| Rule | Domestic delivery first, international later |
| User type | Member before guest |
| Data | One file type first |
| Happy path and exceptions | Successful payment before failures |

Each slice should still deliver something a user can try.

### A WBS dictionary entry

| Field | Content |
|---|---|
| Code | 1.3.2 |
| Name | Staff training materials |
| Description | Guides and exercises for the new returns process |
| Owner | Learning lead |
| Acceptance | Reviewed by two store managers; pilot group completes a return unaided |
| Depends on | Final screen designs |
| Estimate | 18 days |
| Exclusions | Delivering the training sessions |

The exclusions line prevents the most common argument about a work package.

### How scope creep starts

| Entry point | Defence |
|---|---|
| Friendly requests to team members | A single, easy route for requests |
| "While you are there..." | Ask what it replaces or costs |
| Vague statements | Testable criteria and exclusions |
| Meetings with new people | Identify stakeholders early |
| Review comments | Separate defects from new ideas |

Saying "yes, let us look at what it takes" is better than either "yes" or "no".

### Verifying traceability

Trace in both directions. **Forward**, from need to design to test, shows that nothing is missing. **Backward**, from feature to need, shows that nothing is unwanted. When a change arrives, the links show what else it touches.

---

### Scope in depth: finding the need behind the request

People usually ask for solutions. "We need a dashboard." "Add a button." "Buy a second printer." Your job, with the team and product owner, is to find the need underneath, because the need can often be met better.

| Request | Question to ask | Possible real need |
|---|---|---|
| "A monthly report" | What do you decide with it? | An alert when a figure crosses a limit |
| "A bigger meeting room" | When is it short? | A better booking system |
| "An export to spreadsheet" | What happens to the file next? | A calculation the system could do |

This is not permission to overrule the stakeholder. You test your understanding, offer options and let the person with authority choose.

### Root causes of weak scope

| Cause | What happens later | Prevention |
|---|---|---|
| A stakeholder group missed | Late, expensive requirements | Stakeholder analysis before elicitation |
| Solution written as need | Wrong product built correctly | Ask why |
| No exclusions | Endless "I assumed" | An explicit out-of-scope list |
| Untestable wording | Disputes at acceptance | Measurable criteria |
| No owner for requirements | Conflicts never settle | Named decision maker |
| Signed but not understood | Surprise at first demonstration | Walk-throughs and prototypes |

### Conflicting requirements

Conflicts are normal: one group wants speed and another wants checks. Surface the conflict, restate both needs, look for a design that serves both and, if a choice remains, take it to whoever has authority over priorities, with the consequences of each option. Do not settle it silently by building what the more senior or more frequent voice asked for.

### Scope and the other constraints

Scope, schedule, cost, quality, resources and risk push against one another. Adding scope without touching anything else usually means quality or people pay.

| Change to scope | Ask what moves |
|---|---|
| Add a deliverable | Date, budget, or what is removed |
| Remove a deliverable | Which benefits fall, which contracts change |
| Raise a standard | Test effort, rework risk, lead time |

In agile delivery with fixed time and team, adding an item means something of similar size moves down the backlog.

### A requirements example from start to finish

*A library wants self-service returns.*

| Step | Result |
|---|---|
| Business requirement | Free two staff hours a day |
| Observation | Staff spend time clearing damaged and reserved items by hand |
| Stakeholder need | Borrowers want a receipt; staff want reserved books separated |
| Functional requirement | The machine identifies reserved items and directs them to a separate bin |
| Non-functional | A return takes under 20 seconds; usable from a wheelchair |
| Transition | Staffed returns remain for six weeks |
| Exclusion | Payment of fines |
| Acceptance | 50 consecutive test returns routed correctly |

Notice that observation revealed the reserved-item problem, which no one had mentioned.

### Scope reviews in agile delivery

**Backlog refinement** splits, clarifies and estimates upcoming items. The **sprint review** shows the increment and adjusts the backlog with what was learned. Neither is a change control board, but both change what will be built. Where a contract or baseline sits above the backlog, the team needs to know the line: within it the product owner decides, beyond it governance does.

---

### Judgement drills: scope

Cover the answer, decide what you would do, then compare.

**The helpful engineer.** A developer finds that adding a search filter takes only an hour and does it without telling anyone. The filter works well. Is there a problem? Yes. It now needs testing, documentation and support, and nobody decided it was worth that. Thank them for the idea, put it in front of the product owner and agree how ideas are raised in future.

**The silent stakeholder.** A department head skipped every requirements session and, at the first demonstration, says the product misses their main need. Do not argue about attendance. Capture the need, assess its effect and take it to whoever decides. Then fix the cause: find out why they were absent and how they want to take part.

**The regulation.** A new legal requirement appears after the baseline. It is not optional, but it is still a change. Assess the impact, raise the change request, and present options for meeting the date, including what else could be deferred. Mandatory does not mean undocumented.

**The two versions.** Two teams work from different copies of the requirements. Stop the divergence first: agree which version is authoritative, compare the differences, resolve them with the decision maker and put the document under configuration control.

**The vanishing exclusion.** A customer says an excluded item was "obviously included". Show the recorded exclusion and its approval, then listen. If the need is real, handle it as a change. The document settles what was agreed; it does not settle what would now be valuable.

**The endless refinement.** A team spends weeks detailing items planned for next year. Redirect effort to items that will be worked soon. Distant detail is likely to be thrown away.

**The unclear owner.** Nobody can say who approves changes to a report's content. Raise it with the sponsor and record the answer. A requirement without a decision maker will be decided by whoever asks last.

---

### Extended example: scoping a volunteer platform

A food charity asks for "an app for volunteers". Follow the reasoning from that sentence to an agreed scope.

**Start with the problem.** Coordinators spend two evenings a week telephoning to fill shifts, and about one shift in eight still runs short. The aim is fewer unfilled shifts and less coordinator time. An app is one possible answer.

**Find who is affected.** Volunteers, coordinators, warehouse leads, the safeguarding officer and the families who receive parcels. The safeguarding officer was not on the first list, and turns out to hold a firm requirement: some shifts may be booked only by vetted people.

**Elicit.** Interviews with coordinators, a short survey of volunteers and two evenings watching the telephoning. Observation shows that many volunteers do not install apps but do read text messages.

**State requirements.** Volunteers can see and claim open shifts from a phone without installing anything. Restricted shifts are visible only to vetted volunteers. Coordinators see unfilled shifts seven days ahead. Personal data is held only as long as the charity's policy allows.

**Draw the boundary.** In: web sign-up, text reminders, coordinator view, vetting flag. Out: donations, payroll, route planning for deliveries. The exclusions are read aloud at the approval meeting, and a trustee asks for donations. It is recorded as a separate idea with its own case.

**Break it down.** Deliverables: sign-up service, reminder service, coordinator view, data migration, training, privacy documentation. The 100% rule prompts the question nobody had asked: who moves the existing list of 600 volunteers, and with what consent?

**Plan the change route.** The product owner, a senior coordinator, orders the backlog. Anything that affects cost, the privacy position or the launch date goes to the trustees.

The result differs from the request. It is smaller in one way, with no installed app, and larger in others, with vetting, migration and privacy work. That is what defining scope is for.

---

### Case walkthrough: the clinic waiting room

*A clinic wants a "modern check-in". Reception wants a kiosk. Clinicians want arrival alerts. Patients want shorter queues. The budget covers one release this year.*

**Define.** Interview and observe. Observation shows queues form because insurance details are re-typed at the desk. That is the real need.

**Requirements.** Business: cut average check-in from six minutes to two. Functional: patients confirm details in advance. Non-functional: accessible to people with low vision. Transition: keep desk check-in available.

**Scope statement.** In: online pre-check-in, one kiosk, clinician arrival alert. Out: payments, appointment booking.

**Agreement.** Walk the clinic director and reception lead through the exclusions. The director asks for payments; record it, show the effect on the date, and let the director choose. They leave it out.

**Breakdown.** Deliverables: pre-check-in service, kiosk, alert, staff training, project management. Each splits to work packages with one owner.

### Commonly confused

| Pair | The difference |
|---|---|
| WBS and activity list | Deliverables, against actions needed to produce them |
| Requirement and acceptance criterion | The need, against the test for meeting it |
| Scope creep and approved change | Uncontrolled, against authorized |
| Validate scope and control quality | Acceptance, against correctness |
| Scope statement and charter | Detailed boundaries, against authorization |

### Worked scenarios

**Scenario A.** *A customer asks a developer for a "tiny" extra field.* The developer should not simply add it. Capture it; the product owner or change process decides.

**Scenario B.** *A deliverable meets the specification but the customer refuses it.* Compare with the agreed acceptance criteria. If the criteria were met but the need was missed, discuss a change; do not argue the customer out of the need.

**Scenario C.** *Halfway through, a whole deliverable turns out to be missing from the WBS.* Assess the impact and raise a change request. Then check why the breakdown failed the 100% rule.

**Scenario D.** *The team cannot estimate an epic.* Split it, or run a time-boxed investigation called a **spike**.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Scope form | Statement, WBS, dictionary | Product backlog | Baseline for stable parts, backlog for evolving |
| Detail | Upfront | Just in time | Both |
| Change | Change control | Reorder backlog; protect the current iteration's goal | Route by part |
| Acceptance | Formal validation | Definition of done and review | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A new request after baseline | Analyze impact, change control | Just doing it or refusing outright |
| A new request during a sprint | Add to the backlog for the product owner | Changing the Sprint Goal on demand |
| Team adds extras | Stopping gold plating | Praising initiative |
| Vague requirement | Clarifying with examples or prototypes | Guessing |
| Disputed acceptance | Returning to agreed criteria | Arguing from memory |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 10: Page thirty-one*
>
> Nadia asked a different question first. "What do the forty-one people want?"
>
> Priya went and stood on the slipway with a clipboard for a week. Most of them did not want to take a bicycle across. They wanted to have one on the other side.
>
> That split the line in two. Some riders, mostly the bakery shift and people going on past Northbank, needed to carry. The rest could use a locked rack at each end.
>
> Marek designed for eighteen, which cost six seats and left the bulkhead where it was. Secure racks went into the berth works. Tom wrote the boarding rule: bicycles on last and off first, and passengers strap their own, which Sam agreed to after adding the words *crew may refuse in heavy weather*.
>
> Then Nadia did the dull part. The impact on stability, cycle time and capacity went on a change request, with Dele's figure for the racks, and the steering board approved it in twelve minutes. The yard received a revised drawing instead of a phone call.
>
> "Eighteen," said Pryce. "Not forty-one."
>
> "Eighteen aboard. Sixty on the racks."
>
> He considered whether he could say sixty on the radio, and decided that he could.

**Check your answer.** A need surfaced a requirement, and meeting it changed baselined scope. It needed analysis and a decision by those with authority.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A team member adds an unrequested export feature because users "might like it". This is:

- A. Scope validation
- B. Progressive elaboration
- C. Gold plating
- D. Decomposition

**Question 2.** What is the lowest level of a work breakdown structure?

- A. Work package
- B. Activity
- C. Control account
- D. Milestone

**Question 3.** A customer asks for a significant new feature after the scope baseline is approved. What should the project manager do **first**?

- A. Add it, to keep the customer happy.
- B. Refuse, because scope is frozen.
- C. Ask the team to work extra hours.
- D. Capture the request and assess its impact.

**Question 4.** Which tool shows that every requirement is linked to a test?

- A. Responsibility matrix for the team
- B. Requirements traceability matrix
- C. Network diagram
- D. Stakeholder register

**Question 5.** A deliverable has passed inspection by the team. The customer now formally reviews it for acceptance. This is:

- A. Control quality
- B. Plan scope management
- C. Validate scope
- D. Collect requirements

**Question 6 (graphic-based).**

| Item | Value (1–10) | Effort (1–10) |
|---|---|---|
| W | 9 | 2 |
| X | 8 | 9 |
| Y | 3 | 2 |
| Z | 2 | 8 |

Which item should normally be done first?

- A. X
- B. Y
- C. Z
- D. W

**Question 7.** In a WBS, the children of one element cover only 80% of the parent's work. Which rule is broken?

- A. The one-owner rule
- B. The 100% rule
- C. The INVEST rule
- D. The critical path rule

**Question 8.** During a sprint, a stakeholder asks a developer to add an urgent item. What should happen?

- A. The developer adds it immediately and updates the board.
- B. A responsibility matrix for the team.
- C. The request goes to the product owner to consider against the goal and backlog.
- D. It is rejected permanently.

### Case set (questions 9–11)

*A charity is building a donor portal. Fundraisers want rich reporting. Finance needs records that satisfy auditors. Donors were not consulted. The scope statement says "a user-friendly portal".*

**Question 9.** What is the main weakness of the scope statement?

- A. It gives no testable boundaries, deliverables or exclusions.
- B. It is too long.
- C. The developer adds it at once and updates the board.
- D. It lacks a schedule with dates for every item.

**Question 10.** What should the project manager do about donors?

- A. Assume fundraisers speak for them since they speak with users regularly and know the needs.
- B. Consult them after launch.
- C. Ask finance to define their needs.
- D. Elicit their needs through suitable techniques and include them in agreeing scope.

**Question 11.** Finance's audit need is best recorded as:

- A. An exclusion from the scope statement
- B. A quality or regulatory requirement with acceptance criteria
- C. A risk only
- D. A nice-to-have

**Question 12. (Choose two.)** Which make up part of the scope baseline?

- A. WBS
- B. Risk register
- C. WBS dictionary
- D. Schedule network
- E. Issue log

**Question 13.** A team cannot estimate a story because the technology is unfamiliar. What is **most** appropriate?

- A. Give it a random estimate.
- B. Delete it.
- C. Run a time-boxed spike to learn enough to estimate.
- D. Start building the whole feature without discussion.

**Question 14.** Which requirement is non-functional?

- A. The system sends a receipt.
- B. A user can reset a password.
- C. The system records each donation.
- D. Pages load within two seconds.

**Question 15 (matching).**

| Term | Meaning |
|---|---|
| 1. Epic | P. Quality bar for every increment |
| 2. Definition of done | Q. Large item to be split |
| 3. Context diagram | R. Description of each WBS element |
| 4. WBS dictionary | S. View of what connects to the system |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** Unrequested extras add cost and risk.

**2: A.** Activities belong to the schedule, derived from work packages.

**3: D.** Assess before deciding.

**4: B.** Traceability links needs to evidence.

**5: C.** Formal acceptance is scope validation.

**6: D.** High value and low effort.

**7: B.** Children must total the parent.

**8: C.** The product owner manages the backlog; the current goal is protected.

**9: A.** "User-friendly" cannot be tested or bounded.

**10: D.** Affected users must be heard before scope is agreed.

**11: B.** It is a condition the result must meet.

**12: A and C.** With the scope statement, they form the baseline.

**13: C.** A spike buys knowledge.

**14: D.** It describes how well, not what.

**15: 1-Q, 2-P, 3-S, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** understand the need, write down what is in and out, get the right agreement, break it into manageable parts and control changes.

| Enabler | Remember |
|---|---|
| 2.1 Define | Requirements types; statement or backlog; exclusions |
| 2.2 Agree | Right approver; acceptance criteria; baseline |
| 2.3 Break down | 100% rule; work packages; epics to stories |

**Flashcards**

| Front | Back |
|---|---|
| Scope baseline? | Scope statement, WBS, WBS dictionary |
| Lowest WBS level? | Work package |
| Validate scope versus control quality? | Accepted versus correct |
| INVEST? | Independent, negotiable, valuable, estimable, small, testable |
| Uncontrolled expansion? | Scope creep |

<!-- nav -->
Previous: [Task 1: Develop an integrated project management plan and plan delivery](01%20-%20Develop%20an%20integrated%20project%20management%20plan%20and%20plan%20delivery.md) | [Contents](../README.md) | Next: [Task 3: Help ensure value-based delivery](03%20-%20Help%20ensure%20value-based%20delivery.md)
<!-- /nav -->
