![Task 10: Manage project closure](../assets/d2t10.svg)

# Manage Project Closure

**Domain II: Process, Task 10** | Reading time: about 30 minutes, plus 30 minutes of practice

A project is not over when the work stops. It is over when the result has an owner who accepts it, the accounts and contracts are settled, the knowledge is kept and the people are released. Skip that, and the project continues for years under another name.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 18: The keys*
>
> The first new vessel was called *Aled's Silt* for about a week, by one person, before the Authority settled on *Estuary One*.
>
> It was in the water, it had passed trials and it was tied up at the berth looking finished. Ruth wanted a ribbon on the fourteenth. Kallsen wanted the final milestone payment. The grant officer wanted a completion report for the phase.
>
> Tom would not take it.
>
> "I've got a list," he said, and he had: forty-three items, from a door that stuck to the absence of any written procedure for a battery alarm at night. "Who do I ring at three in the morning? Kallsen? Ffion? You?"
>
> "The warranty covers the defects," said Nadia.
>
> "Does it cover the ringing?"
>
> Meanwhile *Northern Star*, the old number one, was still on the roster as a spare, with no decision on when she would stop being one, and a crew who had been told nothing about what they would do afterwards.

**Before you read on:** who decides that the vessel is ready, and on what evidence?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 10.1 | Obtain stakeholder approval of project completion | Who accepts? |
| 10.2 | Determine criteria to successfully close the project or phase | What does done mean? |
| 10.3 | Validate readiness for transition | Can the receivers run it? |
| 10.4 | Conclude activities to close the project or phase | Is everything settled and recorded? |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Agree closure criteria"] --> B["Verify and accept"]
    B --> C["Validate readiness"]
    C --> D["Transfer"]:::key
    D --> E["Settle contracts<br/>and finances"]
    E --> F["Lessons, archive,<br/>release, celebrate"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Closure applies to **phases** and **iterations** too, not only to whole projects.

---

### 10.2 Determine closure criteria

Set them at the start, not when you want to leave.

| Criterion | Example |
|---|---|
| Deliverables accepted | Signed against acceptance criteria |
| Quality | No open severe defects |
| Compliance | Certificates and permits in place |
| Operations ready | Trained staff, procedures, support contact |
| Contracts | Delivered, claims settled |
| Finance | Costs recorded, accounts closed |
| Records | Archived |
| Benefits | Owner and measures named |

In adaptive work, release criteria and the definition of done play this role, and a project may close when the remaining backlog is no longer worth its cost.

---

### 10.1 Obtain approval of completion

| Step | Detail |
|---|---|
| Identify who accepts | Sponsor, customer, receiving owner |
| Present evidence | Test results, inspections, criteria met |
| List open items | With owner, date and whether they block |
| Record the decision | Accept, accept with conditions, reject |

A **punch list** records minor items to finish. Conditional acceptance is legitimate when the conditions are written and owned.

If a customer will not sign, go back to the agreed criteria, find the real concern and resolve it or escalate. Silence is not acceptance.

---

### 10.3 Validate readiness for transition

| Area | Check |
|---|---|
| People | Named, trained, able to perform |
| Process | Procedures for normal and failure cases |
| Technology | Access, monitoring, backups, spares |
| Support | Who is called, response times, warranty |
| Money | Operating budget approved |
| Risk | Open risks transferred with owners |
| Fallback | Plan if the new service fails |

Test readiness by rehearsal: a drill, a mock incident, a week of supervised operation.

A period of intensified support after go-live, often called **hypercare**, should have exit criteria.

**Warranty** covers defects; it does not operate the product.

---

### 10.4 Conclude the closing activities

| Activity | Notes |
|---|---|
| Procurement closure | Verify, pay, settle, release retention when due |
| Financial closure | Final costs, unspent funds, charge codes closed, assets recorded |
| Lessons learned | Final review, added to organizational assets |
| Retrospective | Team reflection |
| Final report | Objectives, performance, variances, benefits outlook, open items |
| Archive | Records per retention rules |
| Release resources | Notice, recognition, next roles |
| Celebrate | It matters to people |

#### The final report

| Section | Content |
|---|---|
| Summary | What was delivered and whether objectives were met |
| Performance | Scope, schedule, cost, quality against baselines |
| Benefits | Achieved and expected, with owner |
| Open items | Owners and dates |
| Lessons | Most useful for the future |

#### Cancelled projects also close

When a project is stopped early, close it properly: record why, document what was completed and its condition, settle contracts using termination clauses, preserve useful work, capture lessons and support the team. A cancellation is not a failure to be hidden.

---

### Benefits after closure

Many benefits appear later. Hand the benefits plan to a named operational owner, with baselines, dates and reviews.

---

### Agile and hybrid closure

| Point | Practice |
|---|---|
| Each iteration | Review and retrospective |
| Each release | Release criteria, deployment, support |
| End | Confirm value delivered, hand over backlog and knowledge |

A **backlog handover** tells the owner what was deliberately not done and why.

---

### Planning closure from the start

| Planned early | Used at closure |
|---|---|
| Acceptance criteria | Approval |
| Operational owner | Transition |
| Records and retention rules | Archive |
| Contract closure terms | Procurement closure |
| Resource release plan | Fair reassignment |

A project that first thinks about closure in its last week will find that the receivers were never asked.

### A transition plan

| Element | Content |
|---|---|
| What is transferred | Products, data, licences, documents, knowledge |
| To whom | Named roles |
| When | Dates and support period |
| Readiness criteria | Observable tests |
| Fallback | What happens if it fails |
| Communication | What users are told |

### Cut-over

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Rehearse"] --> B["Go or no-go decision"]:::key --> C["Switch"] --> D["Verify"] --> E["Supported running"] --> F["Handover complete"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Agree the **go or no-go** criteria and who decides before the day. Include the point beyond which rollback is no longer possible.

### Lessons that travel

A final review benefits from a neutral facilitator. Ask what helped, what hindered and what you would tell the next team. Turn the best three into changes to templates or checklists, and name who will make them.

### The people

Closure can unsettle. Some team members do not know what comes next.

- Tell them dates early
- Give specific feedback and, with their agreement, send it to their managers
- Help with next assignments
- Mark the achievement

In Tuckman's terms this is **adjourning**, and it deserves the same attention as forming.

### Phase closure

At the end of a phase: confirm deliverables, review performance and risks, update the business case, decide at the gate and release or retain people. A phase closed properly means disputes about it do not resurface two phases later.

### After closure

A **post-implementation review**, some months later, asks whether benefits are appearing. It belongs to the organization or operational owner. The project should leave them the baseline, the measures and the date.

---

### Closure in depth: why it is skipped

At the end, energy is low, the next project is calling and the remaining tasks look like paperwork. The costs of skipping them arrive later and land on other people: an operations team with no manual, a licence still billing, a supplier claim with no records, a repeat of the same mistake next year. Plan closure effort and keep named people on it.

### Acceptance, examined

| Situation | Sound action |
|---|---|
| Acceptor changed during the project | Brief the new one on the agreed criteria early |
| Acceptor wants new features before signing | Separate new requests from criteria; use change control |
| Several acceptors disagree | Return to who holds authority; escalate |
| Product meets criteria but not expectations | Discuss openly; record lessons; consider a follow-on |

### Handing over knowledge

Documents are necessary and not sufficient. Add shadowing, rehearsals, a period where the receiver does the work while the team watches, and a named contact for a limited time. Ask the receivers to write or correct the procedures themselves: they will find the gaps.

### Financial closure checklist

| Item | Done when |
|---|---|
| Open purchase orders | Received, or formally cancelled |
| Outstanding invoices | Paid or disputed with an owner |
| Retentions | Release date recorded |
| Charge codes | Closed to further booking |
| Assets | Recorded with an owner |
| Remaining funds | Returned or reallocated by authority |
| Grant claims | Submitted with evidence |

### Contract closure and termination

Confirm delivery, acceptance, warranties and licences; recover property and access; settle claims; record performance. After termination, also confirm what partial work is delivered, who owns it and what is paid under the clause used.

### The final review meeting

1. Restate objectives and what was delivered.
2. Walk through the timeline with facts.
3. Collect what helped and hindered, silently first.
4. Discuss causes, not culprits.
5. Choose a few actions with owners.
6. Thank people specifically.

### An early ending, handled well

A sponsor cancels a half-built internal tool because a purchased product now does the job. The project manager records the reason, stops commitments, settles the contractor under the notice clause, stores the code and research, lists what the purchased product still lacks, holds a short review and writes to the functional managers about each person's contribution. The organization keeps what it paid to learn.

---

### Judgement drills: closure

**The informal thanks.** The customer says "great job" in a corridor. Kind words are not acceptance. Present the criteria and evidence and ask for the recorded decision.

**The departing team.** Members are reassigned before documentation is written. Negotiate their time now, prioritise the knowledge only they hold and record what will not be covered.

**The endless extra.** After go-live, small requests keep arriving and the project never closes. Agree the closure criteria, pass new requests to the operational backlog and close.

**The open claim.** All work is done but a supplier disputes a payment. Either resolve it or transfer it formally to a named owner with budget, as governance allows, and say so in the final report.

**The disappointing project.** The result delivered less than promised. Write the final report honestly, with causes. A softened account teaches the organization to repeat it.

**The unused data.** The old system holds records with a legal retention period. Migrate or archive them securely before switching it off.

**The forgotten access.** Contractors still have system access weeks after leaving. Removing access belongs on the closure checklist, with an owner and a date.

**The benefit review.** Nobody has set a date to check benefits. Set one with the operational owner before the team disperses, and give them the baseline figures.

---

### Extended example: closing a service move

A company has moved its payroll to a new provider.

**Criteria agreed at the start.** Two consecutive pay runs correct, data reconciled, staff able to view payslips, old provider's data returned, support route working.

**First pay run.** Eleven errors, all traced to one allowance code. Corrected the same day.

**Second pay run.** Clean. The criteria say two consecutive correct runs, so the count starts again. The sponsor asks to close anyway. You show the criterion and propose one more month of supervised running, with its cost. The sponsor agrees.

**Third and fourth runs.** Both correct.

**Readiness.** The payroll team runs month-end without the project team present. They find that nobody has documented how to handle a late starter. It is added.

**Accept.** The finance director signs acceptance, with one open item: a report format, owned and dated.

**Settle.** The old provider returns the data and confirms deletion after the retention copy is verified. Its final invoice is paid. The implementation contract is closed.

**Keep and release.** The reconciliation method goes into the organization's templates. The lesson that allowance codes need parallel testing is added to the checklist for system changes. Team members receive written thanks, copied to their managers.

**Later.** A review date is set in six months to check the benefit, fewer manual corrections, against the baseline of 40 a month.

---

### Case walkthrough: the intranet

*A new intranet is live. The sponsor considers it done; the help desk receives calls it cannot answer; the old system still runs, costing money.*

**Criteria.** Help desk able to resolve common questions; content owners named; old system retired.

**Readiness.** Run supervised support for two weeks, write answers for the top twenty questions and assign content owners.

**Approval.** Present evidence to the sponsor and the operations manager; record open items.

**Close.** Retire the old system after confirming data is migrated and retention duties met; end licences; report; release the team.

### Commonly confused

| Pair | The difference |
|---|---|
| Acceptance and closure | Customer approves, against all obligations concluded |
| Warranty and support | Fixing defects, against running and helping |
| Lessons learned and final report | Learning, against performance record |
| Termination and completion | Ended early, against objectives reached |
| Transition and handover of documents | Receivers able to operate, against papers delivered |

### Worked scenarios

**Scenario A.** *The sponsor asks you to skip lessons learned to save time.* Explain the value and run a short, focused session.

**Scenario B.** *Operations refuses the handover.* Understand the gaps against criteria, plan them with owners and agree conditional acceptance if safe.

**Scenario C.** *A project is cancelled and the team wants to leave at once.* Carry out closure, preserve assets and help people move on.

**Scenario D.** *A minor defect remains at acceptance.* Record it with owner and date; accept conditionally if criteria allow.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Closure trigger | Deliverables accepted | Value sufficient or release complete | Both |
| Acceptance | Formal at end or phase | Continuous | Continuous plus formal points |
| Lessons | Gates and end | Retrospectives | Combined |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Work finished, no sign-off | Obtaining formal acceptance | Releasing the team first |
| Customer declines to accept | Returning to criteria and concerns | Closing anyway |
| Project cancelled | Full closure activities | Walking away |
| Operations unready | Training and rehearsal before transfer | Handing over documents only |
| Benefits later | Named owner | Assuming someone will check |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 18: Three in the morning*
>
> Nadia asked Tom to sort his forty-three items into three heaps: *I won't take her without it*, *fix it by a date* and *I'm complaining*.
>
> Nine, thirty and four. He was quite cheerful about the four.
>
> The nine included the night alarm. Ffion and Marek wrote the procedure with two masters, then set off the alarm at 02:50 on a Sunday without warning Tom, who arrived in eleven minutes wearing one boot. The procedure changed in two places.
>
> Kallsen got the milestone, less a retention held until the thirty were done. Tom signed acceptance with the list attached and every line owned. Ruth got her ribbon nine days late and complained about four of them.
>
> *Northern Star* was given a date: spare until the second vessel had run thirty days, then sold. Sam was told before the crew, and the crew before the newspaper.
>
> The phase report said what had gone well, and what had cost three weeks of welding, and who owned the count of people left on the slipway from now on.
>
> Two hulls remained. So did a card on a crew-room wall.

**Check your answer.** The receiving owner and sponsor decide, on evidence measured against criteria agreed beforehand, with readiness proven and open items owned.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** All deliverables are complete. What should the project manager do before releasing the team?

- A. Archive the files and leave.
- B. Obtain formal acceptance and complete closure activities.
- C. Start another project without notice so that the team stays busy.
- D. Delete the lessons log.

**Question 2.** A project is cancelled halfway. What should the project manager do?

- A. Stop everything and say nothing.
- B. Continue in secret until a sponsor objects.
- C. Carry out closure, including documentation, settlement and lessons.
- D. Destroy records.

**Question 3.** When should closure criteria be defined?

- A. Early, and confirmed with those who will accept
- B. After the customer complains about the service
- C. When funds run out
- D. They are not needed

**Question 4.** Operations says it cannot yet support the new system. What is the **best** response?

- A. Hand over anyway, since development is finished.
- B. Ask the sponsor to force acceptance.
- C. Keep the project open indefinitely without a plan in case something arises.
- D. Identify the gaps against readiness criteria and close them with owners and dates.

**Question 5.** A minor cosmetic defect remains. The customer is otherwise satisfied. What is appropriate?

- A. Refuse all acceptance until every item is perfect.
- B. Accept with the item recorded, owned and dated, if the criteria permit.
- C. Hide the defect.
- D. Cancel the contract and start the procurement again.

**Question 6 (graphic-based).**

| Closure item | Status |
|---|---|
| Deliverables accepted | Done |
| Supplier final invoice | Disputed |
| Operations training | Done |
| Lessons recorded | Done |

Can the project be fully closed?

- A. Yes, three of four is enough.
- B. Yes, invoices are not project matters.
- C. No, the procurement dispute must be resolved or formally transferred.
- D. No, training must be repeated.

**Question 7.** Who should own benefits that appear a year after closure?

- A. The former project team informally who built it
- B. Nobody
- C. The supplier
- D. A named operational or business owner

**Question 8.** What does a warranty mainly provide?

- A. A remedy for defects for a period
- B. Daily operation of the product
- C. User training for life
- D. Benefit measurement

### Case set (questions 9–11)

*A new booking system went live two weeks ago. The team is being reassigned next week. Users raise issues daily; no support desk has been named; the old system's licence renews in a month.*

**Question 9.** What is the most urgent gap?

- A. No celebration is planned.
- B. No owner is ready to support the live system.
- C. The logo is old.
- D. The final report is not bound or signed.

**Question 10.** What should the project manager do?

- A. Release the team and forward calls to voicemail so that nobody is tied up while users settle in.
- B. Keep all users on both systems forever.
- C. Agree support ownership, transfer knowledge and define exit criteria for intensive support.
- D. Ask users to solve each other's issues.

**Question 11.** What should be done about the old licence?

- A. Renew automatically for five years so that the warranty question does not come up.
- B. Delete the old data today.
- C. Ignore it.
- D. Confirm migration and retention needs, then decide before the renewal date.

**Question 12. (Choose two.)** Which are closing activities?

- A. Developing the project charter
- B. Archiving project records
- C. Identifying stakeholders for the first time
- D. Releasing resources with recognition
- E. Creating the initial WBS

**Question 13.** A customer has not responded to the acceptance request. What should the project manager do?

- A. Treat silence as acceptance once the review period passes.
- B. Follow up, understand concerns and use agreed escalation if needed.
- C. Close without telling them.
- D. Withdraw the deliverables.

**Question 14.** At the end of a phase, what is the purpose of a gate review?

- A. Decide whether to continue, change or stop, on the evidence
- B. Celebrate only
- C. Remove all documentation
- D. Replace the sponsor with another one

**Question 15 (matching).**

| Term | Meaning |
|---|---|
| 1. Punch list | P. Intensive support after go-live |
| 2. Hypercare | Q. Money held until obligations are met |
| 3. Retention | R. Minor items still to finish |
| 4. Final report | S. Record of performance and outcomes |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Acceptance and closure precede release.

**2: C.** Cancelled projects close too.

**3: A.** Criteria agreed early avoid argument.

**4: D.** Make readiness concrete and owned.

**5: B.** Conditional acceptance, written.

**6: C.** Open obligations block full closure unless transferred with authority.

**7: D.** Benefits need an accountable owner.

**8: A.** A warranty remedies defects.

**9: B.** Live users have nowhere to go.

**10: C.** Plan the transition.

**11: D.** Decide with the facts before the deadline.

**12: B and D.** The others belong to earlier work.

**13: B.** Silence is not approval.

**14: A.** Governance decides at gates.

**15: 1-R, 2-P, 3-Q, 4-S.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** agree what done means, prove the receivers are ready, get acceptance, settle everything and keep the learning.

| Enabler | Remember |
|---|---|
| 10.1 Approval | Right acceptor, evidence, record |
| 10.2 Criteria | Set early |
| 10.3 Readiness | Rehearse |
| 10.4 Conclude | Contracts, money, lessons, archive, people |

**Flashcards**

| Front | Back |
|---|---|
| Cancelled project? | Still formally closed |
| Silence from customer? | Not acceptance |
| Benefits owner after closure? | Named operational role |
| Warranty covers? | Defects |
| Punch list? | Minor open items |

---

**You have finished Domain II.** One vessel is in service, two are building, and the project is still running. Domain III looks at the environment around it: governance, compliance, change, risk and the world outside.

<!-- nav -->
Previous: [Task 9: Evaluate project status](09%20-%20Evaluate%20project%20status.md) | [Contents](../README.md) | Next: [Task 1: Define and establish project governance](../5%20-%20DOMAIN%203%20-%20BUSINESS%20ENVIRONMENT/01%20-%20Define%20and%20establish%20project%20governance.md)
<!-- /nav -->
