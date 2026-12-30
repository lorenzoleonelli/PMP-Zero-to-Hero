![Task 4: Plan and manage resources](../assets/d2t04.svg)

# Plan and Manage Resources

**Domain II: Process, Task 4** | Reading time: about 30 minutes, plus 30 minutes of practice

Resources are the people, equipment, materials, facilities and services the work consumes. A plan that assumes they will be there when needed is not a plan. It is a hope with a Gantt chart.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 12: Ffion, everywhere*
>
> Nadia made the chart because Ffion said she was fine.
>
> Ffion owned the data feed from the vessels. She also supervised the gangway sensors, reviewed the shipyard's electrical drawings, sat on the berth charging design and, since Bert left, answered the telephone about the old boats. In month eleven the chart gave her two hundred and thirty-one percent.
>
> "It's fine," Ffion said again. "I just do them in the evenings."
>
> The other constraint weighed forty tonnes. The only crane on the estuary that could set the charging masts was also booked by the port for dredging equipment, in the one fortnight that the masts had to go in before the mussel season.
>
> "Hire another crane," said Ruth.
>
> "From where?" said Tom. "By road it doesn't fit under the railway bridge."
>
> Leo, who had been promoted from action logs to resource calendars and was enjoying himself, pointed out that Ffion was also the only person certified to sign off the temporary power for the crane.

**Before you read on:** which of these two problems can be solved by moving work within its float, and which cannot?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 4.1 | Define and plan resources based on requirements | What do we need, when and from where? |
| 4.2 | Manage and optimize resource needs and availability | How do we keep supply matched to demand? |

---

### Kinds of resource

| Type | Examples | Planning concern |
|---|---|---|
| People | Staff, contractors | Skills, availability, motivation |
| Equipment | Cranes, test rigs, vehicles | Booking, maintenance, transport |
| Materials | Steel, cable, consumables | Lead time, storage, waste |
| Facilities | Rooms, yards, laboratories | Capacity, access |
| Services and tools | Licences, cloud capacity | Setup time, renewal |

---

### 4.1 Define and plan resources

#### From work to resource needs

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Work packages"] --> B["Activities"]
    B --> C["Resource requirements<br/>skill, quantity, timing"]:::key
    C --> D["Compare with<br/>availability"]
    D --> E["Acquire, train,<br/>book or resequence"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

| Tool | What it shows |
|---|---|
| Resource breakdown structure | Resources grouped by category and type |
| Responsibility matrix (RACI) | Who does and owns what |
| Resource calendar | When each resource is available |
| Skills matrix | Who can do what |
| Resource histogram | Demand over time |

The **resource management plan** covers identification, acquisition, roles, team organization, training, recognition and release. The **team charter** covers how people work together.

#### Acquiring resources

| Route | Note |
|---|---|
| Pre-assignment | Named at the start, often in a proposal or charter |
| Negotiation with functional managers | Common in matrix organizations |
| Recruitment or contracting | Lead time matters |
| Procurement | For equipment, materials, services |
| Virtual teams | Widens the pool; needs deliberate communication |

#### Organizational structure

| Structure | Project manager's authority | Who controls staff |
|---|---|---|
| Functional | Low | Functional manager |
| Weak matrix | Low | Mostly functional |
| Balanced matrix | Shared | Shared |
| Strong matrix | High | Mostly project manager |
| Project-oriented | High to full | Project manager |

In a weak matrix, you will negotiate. Bring the functional manager dates, effort, priority and what happens if the person is unavailable.

---

### 4.2 Manage and optimize

#### Over-allocation

A person or item is **over-allocated** when demand exceeds capacity in a period. Options, roughly in order of cost:

| Option | Effect |
|---|---|
| Move non-critical work within float | No date change |
| Split or reassign tasks | Needs capable others |
| Reduce scope or defer | Needs agreement |
| Add resources | Cost; learning time |
| Overtime | Short term only |
| Extend the schedule | Needs approval |

#### Levelling and smoothing

| | Resource levelling | Resource smoothing |
|---|---|---|
| Purpose | Respect resource limits | Even out peaks |
| End date and critical path | May change | Not changed |
| Uses | Delaying activities as needed | Only float |

**Worked example.** Two activities both need one electrician in the same week. Activity X is critical; Y has eight days of float and takes five. Moving Y after X is smoothing: the end date is unchanged. If Y had no float, the move would be levelling and the project would finish later.

#### Adding people

Adding people to late work can slow it first, as newcomers need time from experienced members. Frederick Brooks observed this about software in *The Mythical Man-Month*. Adding people helps most when work can be divided and there is time to learn.

#### Capacity in agile teams

Agile teams are stable and cross-functional; work flows to the team rather than people moving to the work. Plan by **capacity** and past **velocity**, and limit work in progress.

| Item | Days |
|---|---|
| Five people × 10 days | 50 |
| Less leave | −6 |
| Less other duties (about 20%) | −9 |
| Capacity for sprint work | 35 |

Velocity belongs to one team. Comparing teams by velocity encourages inflated estimates.

#### Dedicated and shared people

Each extra project a person serves costs switching time. A visible allocation across projects, agreed by managers, is better than each manager assuming all of the person.

#### Physical resources

Track orders, deliveries, usage and waste. Compare planned with actual use; investigate variances. **Just-in-time** delivery cuts storage but raises exposure to supply disruption; hold a buffer where a shortage would stop the critical path.

#### Releasing resources

Plan release as carefully as acquisition: give notice, capture knowledge, recognize contribution and help people move to the next assignment.

---

### Single points of failure

A resource that only one person or one machine can supply is a **risk**. Record it, and choose a response: cross-train, book early, secure a backup, or redesign so it is not needed.

### The resource management plan

| Section | Content |
|---|---|
| Identification | Skills and items needed, and how quantified |
| Acquisition | Sources, approvals, lead times |
| Roles | Responsibilities and authority |
| Organization | Chart and reporting lines |
| Development | Training and coaching |
| Control | How physical resources are tracked |
| Recognition | How contribution is acknowledged |
| Release | When and how |

### Estimating resources

Start from activities, not job titles. For each, ask what skill level is needed, for how much effort and when. A senior person may do in two days what a newcomer does in six; the estimate must say who is assumed.

| Activity | Skill | Effort | Window |
|---|---|---|---|
| Design review | Senior electrical | 3 days | Week 6 |
| Cable installation | Two installers | 16 person-days | Weeks 8 to 9 |
| Commissioning | Certified engineer | 2 days | Week 10 |

**Realistic availability** is less than contracted hours. Meetings, support, leave and switching all take their share.

### Negotiating for people

| Prepare | Why |
|---|---|
| Exact need: skill, dates, effort | Vague requests are easy to refuse |
| Priority and sponsor backing | Shows where the work ranks |
| What the person gains | Managers care about development |
| The manager's peak periods | Shows respect |
| A fallback | Keeps the talk constructive |

Put the agreement in writing and review it, because operational pressure erodes informal promises.

### Virtual and contracted resources

| Question | Action |
|---|---|
| Will they have access on day one? | Request accounts and equipment in advance |
| Who directs their work? | Follow the contract's channel |
| How will they learn the context? | Plan onboarding time |
| What leaves with them? | Plan knowledge transfer from the start |

### Levelling, step by step

Three activities need the same technician.

| Activity | Duration | Float | Planned week |
|---|---|---|---|
| J | 3 days | 0 | 1 |
| K | 3 days | 6 days | 1 |
| L | 2 days | 3 days | 1 |

Eight days of work fall in a five-day week. J stays because it is critical. L takes days four and five: it uses its float and finishes on time. K moves to week two, within its six days of float. The end date is unchanged, so this was achieved by smoothing. Had K's float been only one day, the finish would have moved: levelling.

### Physical resources on site

Track what was ordered, received, used and wasted. Inspect on arrival, store to protect quality and reconcile quantities. A large gap between received and used is a finding: waste, theft, error or an estimate that was wrong.

Sustainability belongs here too: order what is needed, reuse where standards allow, and plan the disposal of packaging and surplus.

### Signs of resource trouble

| Sign | Likely meaning |
|---|---|
| Tasks start late although predecessors finished | People are not free |
| The same names on every critical task | Concentration risk |
| Rising overtime | Plan exceeds capacity |
| Idle equipment with hire charges | Poor sequencing |

---

### Resources in depth: the difference a plan makes

Imagine two project managers with the same team. The first lists names against tasks. The second asks of each task what skill it needs, how sure the estimate is, who else wants that person and what happens if they are ill. The first discovers conflicts when they occur. The second discovers them while there are still choices. Planning resources is mostly the act of finding conflicts early.

### Developing capability

Acquiring people is only the start. Where a skill is missing, compare the options.

| Option | Time to effect | Lasting value | Risk |
|---|---|---|---|
| Train existing staff | Medium | High | Learning curve on live work |
| Pair with an expert | Medium | High | Expert's time |
| Hire | Slow | High | Recruitment fails or is late |
| Contract | Fast | Low unless knowledge transfers | Cost and dependence |
| Redesign the work | Varies | Varies | May reduce scope |

### Acquiring late or losing early

If a promised person does not arrive, assess which activities are affected, whether they are critical, and what can proceed meanwhile. Update the risk or issue log, and speak to the person who made the promise before going over their head. If someone leaves mid-project, the urgent task is knowledge: what did only they know, what was in progress and who takes each part.

### Ethical and legal limits

Working-time law, safety rules and qualifications constrain plans. A schedule that requires illegal hours or an unqualified signature is not a schedule. Raise it. Consider also wellbeing: a sustainable pace protects quality and retention, and tired people make expensive mistakes.

### Material and equipment planning

| Question | Why it matters |
|---|---|
| Lead time, including approvals | Order dates come before use dates |
| Storage and protection | Damage and theft cost money |
| Transport and access | The item may not fit through the route |
| Commissioning | Delivered is not ready |
| Return or disposal | Hire charges and environmental duties |

**Buffer or just-in-time?** Hold stock where a shortage would stop critical work and supply is uncertain. Deliver close to use where supply is reliable and storage is costly or harmful to the item.

### Practice with a histogram

| Week | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Engineer days needed | 4 | 9 | 7 | 3 | 2 |

Capacity is five days a week. Total demand is 25 days and total capacity is 25 days, so the work fits in principle. Whether it fits in practice depends on the logic and float of each activity: week 2 and 3 work must be able to move into weeks 4 and 5. If it cannot, a total that balances is no comfort.

### Signals to report

Report resource risks in terms a sponsor can act on: "Without a second certified tester by 1 May, system testing will finish three weeks late. Options are a contractor at a stated cost or moving the release." That is a decision request, not a complaint.

---

### Judgement drills: resources

**The borrowed expert.** A colleague from another team helps informally every Friday, and your schedule now depends on it. Make it explicit: agree the time with that person's manager, or plan without it.

**The new starter on the critical path.** A newly hired specialist is assigned to the most urgent task. Pair them with someone who knows the context, or give them a meaningful task with some float first. Learning time is real effort.

**The idle team.** A contracted crew arrives and the site is not ready. Record the cause, redirect them to any useful ready work within the contract, and fix the readiness check so that the next booking is confirmed against prerequisites.

**The quiet overload.** One person says yes to every request. Make their work visible, agree an order of priority and protect them from direct requests. It is a risk to them and to the project.

**The conflict over a room.** Two teams want the only laboratory. Start with the two leads and the dates. If they cannot agree, take it to whoever allocates the room, with the consequences for each project.

**The departure.** A key member resigns with four weeks' notice. Plan the handover immediately: list what they own, pair a successor, record decisions and access. Update the risk and schedule view, and thank them.

**The tool that is late.** Licences for an essential tool wait on a purchasing approval. Follow up with the approver with the date the work stops, look for a permitted temporary option and do not use unlicensed copies.

**The bargain hire.** A cheaper contractor lacks a required certification. Cost does not outweigh a legal or safety requirement. Choose a qualified resource or make the plan include certification before the work.

---

### Extended example: a resource plan under strain

A museum has twelve weeks to install an exhibition. Needed: a curator, two mount makers, a lighting technician, an electrician and hired display cases.

**Map demand.** Mount makers are needed in weeks three to eight, the technician in weeks seven to eleven, the electrician for six days spread across weeks five to ten. Cases must arrive by week six.

**Check calendars.** One mount maker has booked leave in week five. The electrician is shared with the estates team. The case supplier quotes eight weeks, which means ordering at once.

**Find the pressure.** Week five: one mount maker away, and demand for two. Float analysis shows that mounts for the final gallery can wait until week seven.

**Act.** Move those mounts within float. Agree the electrician's six days in writing with the estates manager, attaching the dates. Order the cases before design detail is complete, having confirmed the sizes that are already fixed, and record the risk that one late change may need an adjustment.

**Cover the single points.** Only the technician knows the lighting control system. A second person shadows the programming, and the settings are documented.

**When it breaks.** In week six the electrician is pulled to an urgent building fault for three days. The agreement lets you raise it with the estates manager as a known commitment. A contractor covers one critical day; the rest moves within float. Nothing was prevented, but every consequence had already been thought about.

---

### Case walkthrough: the event venue

*A conference team needs audio engineers, a rented stage and a registration system. The only in-house engineer is shared with the building team.*

**Define.** Engineer: 12 days across three periods, two on fixed dates. Stage: delivered two days before. Registration: ready eight weeks before.

**Availability.** The engineer's calendar clashes with a building inspection on one fixed date.

**Options.** The inspection is movable within a week: ask the facilities manager, with the dates and consequence. If refused, hire a freelance engineer for two days and budget it. Cross-train a technician for future events.

**Protect.** Confirm the stage supplier in writing, check access for the delivery vehicle and hold a fallback supplier.

**Track and release.** Review the histogram fortnightly. Tell the freelancer early if days fall away, within contract terms.

### Commonly confused

| Pair | The difference |
|---|---|
| Levelling and smoothing | May move the end date, against stays within float |
| Capacity and velocity | Time available, against work typically completed |
| Resource breakdown structure and WBS | Resources, against deliverables |
| Histogram and calendar | Demand over time, against availability |
| Acquiring and developing a team | Getting people, against building their ability |

### Worked scenarios

**Scenario A.** *A functional manager withdraws a key analyst without notice.* Talk to the manager first: understand why, show the impact and seek an alternative or a phased handover. Escalate with facts if you cannot agree.

**Scenario B.** *A material's price doubles and lead time lengthens.* Assess effect on cost and schedule, consider substitutes with quality and design owners, and update the risk register.

**Scenario C.** *A team works long hours to hold a date.* Treat it as unsustainable. Re-plan with the sponsor; do not rely on heroics.

**Scenario D.** *Two projects claim the same test laboratory.* Agree priority with the portfolio or those who own the laboratory, and book it formally.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Planning unit | Activities and roles | Stable team capacity | Both, with shared specialists explicit |
| Balancing | Levelling and smoothing | Limit work in progress; pull | Protect shared people first |
| Skills gaps | Recruit, contract, train | Pairing, T-shaped growth | Mix |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A shared resource conflict | Negotiating with the owner, with data | Immediate escalation |
| Over-allocation with float available | Using the float | Extending the end date |
| A missing skill | Training, pairing or contracting as time allows | Assigning it anyway |
| Sustained overtime | Re-planning | Praising dedication |
| Late project | Analyzing the constraint before adding people | Adding many people at once |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 12: Two percent of a crane*
>
> The crane was easier. Leo's chart showed the port's dredging lift had nine days of float; the masts had none. Nadia took one page to the harbour master, and they swapped the order in ten minutes. Nothing else moved.
>
> Ffion was not easier, because nothing on her list was optional and most of it had no slack at all.
>
> "Which of these can only you do?" Nadia asked.
>
> Ffion thought about it honestly, which took a while. Two. The interface and the temporary power.
>
> The drawing review went to a contract electrical engineer whom Marek grudgingly rated. The sensors went to one of Priya's developers, who had been hoping to go outdoors. The telephone about the old boats went to the two masters Bert had trained. The berth design meeting moved to fortnightly.
>
> A second person started the certification course for temporary power, at a cost that Dele called reasonable without being asked.
>
> In month twelve Ffion was at ninety percent. She said she didn't know what to do with her evenings, and Sam, overhearing, offered several suggestions.

**Check your answer.** The crane clash was solved within float. Ffion's overload needed reassignment, extra help and training.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Resource use has sharp peaks, but the end date must not change. What should be applied?

- A. Resource levelling
- B. Crashing
- C. Resource smoothing
- D. Fast tracking

**Question 2.** In which structure does a project manager usually have the **least** authority?

- A. Functional
- B. Strong matrix
- C. Project-oriented
- D. Balanced matrix

**Question 3.** A functional manager says a needed specialist is unavailable next month. What should the project manager do **first**?

- A. Escalate to the sponsor.
- B. Discuss needs, dates and priorities with the manager to find options.
- C. Assign an untrained person without telling anyone and help them later if needed.
- D. Cancel the activity.

**Question 4.** Which tool displays resources grouped by category and type?

- A. Assign an untrained person quietly and help them later if needed
- B. Network diagram
- C. Risk register
- D. Resource breakdown structure

**Question 5.** A team of six, each with 9 working days in a sprint, spends about one third of its time on support. What is the capacity for sprint work?

- A. A WBS dictionary
- B. Resource breakdown structure
- C. 54 days
- D. 18 days

**Question 6 (graphic-based).** One tester's demand, with 5 days of capacity each week:

| Week | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Days required | 3 | 8 | 2 | 5 |

Activities in week 2 have 6 days of float. What is the **best** first action?

- A. Delay the project by a week.
- B. Hire a second tester permanently.
- C. Ask for weekend work every week.
- D. Move about 3 days of non-critical work from week 2 to week 3.

**Question 7.** A late project's manager proposes doubling the team next week. What is the main risk?

- A. New people need time and support, which may slow progress at first.
- B. Velocity doubles instantly.
- C. The WBS becomes invalid.
- D. Stakeholders will disengage and stop attending the reviews.

**Question 8.** Two team velocities are 30 and 60 points. What can be concluded?

- A. The second team is twice as productive.
- B. Nothing reliable, because point scales are specific to each team.
- C. The first team needs discipline.
- D. Work should move to the second team so that it can continue.

### Case set (questions 9–11)

*A laboratory fit-out needs a certified gas fitter for three activities. Only one is employed, and they also cover emergency repairs for the hospital next door. Specialist cabinets have a 14-week lead time.*

**Question 9.** How should the gas fitter dependency be treated?

- A. As certain availability
- B. As the fitter's personal problem
- C. As a risk, with a planned response such as agreed cover or a contractor
- D. As irrelevant until an emergency happens requiring any action

**Question 10.** When should the cabinets be ordered?

- A. In time to allow the lead time and a buffer before installation
- B. When installation starts
- C. After the gas work finishes, whatever the lead time, so that only one crew is on site
- D. At project closure

**Question 11.** An emergency takes the fitter for a week. What should the project manager do?

- A. Ask an unqualified person to do the gas work so that the date is protected and have it checked later.
- B. Say nothing and hope to catch up.
- C. Terminate the project.
- D. Assess the impact, apply the planned response and update the schedule and stakeholders.

**Question 12. (Choose two.)** Which actions reduce a single point of failure?

- A. Cross-training a colleague
- B. Asking the person never to take leave
- C. Arranging qualified external cover
- D. Removing the task from the risk register
- E. Scheduling more meetings

**Question 13.** When should resource release be planned?

- A. Only on the last day
- B. From the start, and updated as the project proceeds
- C. After people have left and report on what happened
- D. Never for contractors

**Question 14.** Resource levelling on a fully loaded specialist is **most** likely to:

- A. Shorten the project however possible
- B. Remove all risk
- C. Change the critical path or extend the finish date
- D. Reduce scope automatically

**Question 15 (matching).**

| Tool | Shows |
|---|---|
| 1. Resource calendar | P. Who is responsible or accountable |
| 2. Histogram | Q. When a resource is available |
| 3. RACI | R. Demand over time |
| 4. Skills matrix | S. Who can do what |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** Smoothing works within float.

**2: A.** Functional managers control staff and priorities.

**3: B.** Negotiate with information before escalating.

**4: D.** That is its purpose.

**5: C.** 54 days less one third is 36.

**6: D.** Week 2 is over by 3 days and float allows the move.

**7: A.** Onboarding takes capacity.

**8: B.** Velocity is not comparable across teams.

**9: C.** A single shared specialist is a risk.

**10: A.** Order backwards from the need date.

**11: D.** Use the response and be open. A is unsafe and unlawful.

**12: A and C.** Both add capable supply.

**13: B.** Release planned early protects people and knowledge.

**14: C.** Honouring limits can push work out.

**15: 1-Q, 2-R, 3-P, 4-S.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** derive needs from the work, check them against real availability, protect the scarce and release people well.

| Enabler | Remember |
|---|---|
| 4.1 Plan | Requirements, calendars, RACI, acquisition |
| 4.2 Manage | Smooth, level, negotiate, train, track |

**Flashcards**

| Front | Back |
|---|---|
| Smoothing? | Within float, end date unchanged |
| Levelling? | Respects limits, may move the end |
| Least PM authority? | Functional organization |
| Brooks's observation? | Adding people to late software can delay it |
| RBS? | Resources grouped by category |

<!-- nav -->
Previous: [Task 3: Help ensure value-based delivery](03%20-%20Help%20ensure%20value-based%20delivery.md) | [Contents](../README.md) | Next: [Task 5: Plan and manage procurement](05%20-%20Plan%20and%20manage%20procurement.md)
<!-- /nav -->
