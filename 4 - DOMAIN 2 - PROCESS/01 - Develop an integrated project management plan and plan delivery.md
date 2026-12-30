![Task 1: Develop an integrated project management plan and plan delivery](../assets/d2t01.svg)

# Develop an Integrated Project Management Plan and Plan Delivery

**Domain II: Process, Task 1** | Reading time: about 35 minutes, plus 30 minutes of practice

A project has many plans hiding inside it: what will be built, when, by whom, at what cost, to what standard and with what risks. Integration is the work of making them one plan that does not contradict itself. It is the part of the job that nobody else can do for you.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 9: Sixty-two pages, again*
>
> Leo found it first, which pleased him for about a second.
>
> The vessel schedule had the first new ferry arriving for trials in month nineteen. The berth schedule had the Northbank charging connection live in month twenty-one. The app backlog had "live battery status" released in month twelve, for a battery that would not exist for seven more.
>
> Each plan was good. Marek's was meticulous. Priya's was honest about what it did not know. Dele's cash profile assumed a fourth version of the dates that nobody else had seen.
>
> "So which one's the plan?" said Leo.
>
> Nadia still had the sixty-two pages from her second week. Nobody had opened the file since, and that included her.
>
> Ruth wanted a single page for the board on Monday. The grant officer wanted a "comprehensive project management plan" by the end of the month, with a template of forty headings. Tom wanted to know whether the old boat number three needed a dry dock in month twenty, because if the new one was late he would have nothing to put on the water.
>
> "All of them," said Nadia. "All of them are the plan. That's what's wrong with it."

**Before you read on:** what is the difference between several good plans and one integrated plan?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 1.1 | Assess project needs, complexity and magnitude | What kind of project is this? |
| 1.2 | Recommend a development approach | Predictive, adaptive or hybrid? |
| 1.3 | Determine critical information requirements, such as sustainability | What must we know to plan well? |
| 1.4 | Recommend a project execution strategy | How will we get it done? |
| 1.5 | Create an integrated project management plan | Do the parts fit together? |
| 1.6 | Estimate work effort and resource requirements | How much, and with whom? |
| 1.7 | Assess consolidated plans for dependencies, gaps and continued business value | What is missing or clashing, and is it still worth it? |
| 1.8 | Maintain the integrated plan | Does the plan still describe reality? |
| 1.9 | Collect and analyze data to make informed decisions | What do the facts say? |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Assess the project"] --> B["Choose the approach"]
    B --> C["Plan the parts"]
    C --> D["Integrate and<br/>check dependencies"]:::key
    D --> E["Baseline or agree"]
    E --> F["Execute, measure,<br/>update"]
    F --> D
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

---

### 1.1 Assess needs, complexity and magnitude

Before choosing how to plan, understand what you are planning.

| Dimension | Ask | If high, plan for... |
|---|---|---|
| Size | Cost, duration, number of people | More structure, delegation, formal reporting |
| Requirements uncertainty | Do we know what is wanted? | Short cycles and feedback |
| Technical uncertainty | Do we know how to build it? | Experiments, prototypes, contingency |
| Interdependence | How many parts affect each other? | Interface management and integration testing |
| Stakeholder diversity | How many groups, how aligned? | Engagement effort |
| Regulation and safety | What must be proven? | Evidence, reviews, documentation |
| Criticality | What happens if it fails? | Assurance and fallback |

**Complicated** and **complex** are different. A complicated thing has many parts but predictable behaviour: experts can plan it. A complex thing has parts that react to one another, so results emerge: you plan, try, observe and adjust.

A **needs assessment** establishes the problem or opportunity, the gap between the present and desired states, and whether a project is the right response. It feeds the **business case**, and the business case feeds the **charter**.

---

### 1.2 Recommend a development approach

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    P["<b>Predictive</b><br/>plan first, then build"] --- H["<b>Hybrid</b><br/>deliberate combination"]:::key --- A["<b>Adaptive</b><br/>plan and build in cycles"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

| Approach | Suits | Delivery | Change |
|---|---|---|---|
| Predictive | Stable requirements, costly rework, strong regulation | Often once, at the end | Formal change control |
| Iterative | Uncertain solution that improves by repeating | Usually one final delivery, refined | Expected between iterations |
| Incremental | Value can be released in pieces | Several usable parts | Planned by increment |
| Agile | Uncertain requirements and fast feedback possible | Frequent small increments | Backlog reordered continually |
| Hybrid | Parts of the project differ in nature | Mixed | Both, clearly routed |

Factors to weigh: the deliverable (can it be delivered in pieces? can it be changed cheaply?), the project (certainty, size, safety, regulation) and the organization (culture, skills, funding model, willingness of customers to give frequent feedback).

**Hybrid is not "a bit of everything".** It states which parts follow which approach, how they meet and which decisions rule when they conflict.

**Tailoring** is the deliberate adaptation of approach, processes and artifacts to the project. Tailoring up or down is good practice; skipping necessary controls because they are tiresome is not.

---

### 1.3 Determine critical information requirements

Decide early what information the plan depends on, where it comes from and who maintains it.

| Area | Examples |
|---|---|
| Objectives and constraints | Success measures, fixed dates, funding limits |
| Technical | Standards, interfaces, existing systems |
| Regulatory | Permits, safety cases, data protection |
| Resource | Availability, calendars, lead times |
| Sustainability | Energy, materials, waste, social effects across the product's life |
| Organizational | Policies, templates, governance thresholds |

**Sustainability** appears explicitly in the outline and as a principle in the current *PMBOK® Guide*. In planning, that means asking about effects beyond delivery: operation, maintenance and disposal, and environmental, social and economic impact. It becomes real when it is written as requirements and measures, not as a paragraph of good intentions.

---

### 1.4 Recommend a project execution strategy

The execution strategy answers *how* the work will be carried out.

| Decision | Options |
|---|---|
| Make or buy | Internal team, contractor, supplier, mixture |
| Phasing | Single release, staged rollout, pilot first |
| Team structure | Dedicated, matrix, cross-functional, several teams |
| Location | Colocated, distributed, hybrid |
| Integration | Continuous, at milestones, at the end |
| Transition | Cut-over, parallel running, gradual |

| Transition style | Advantage | Risk |
|---|---|---|
| Big bang | Fast, one change | Failure affects everything |
| Phased | Learn from early sites | Longer period of mixed operation |
| Parallel | Safe fallback | Double cost and effort |
| Pilot | Cheap learning | Pilot may not be typical |

---

### 1.5 Create the integrated project management plan

The **project management plan** describes how the project will be executed, monitored, controlled and closed. It is not a schedule. It brings together:

| Component | Examples |
|---|---|
| Subsidiary plans | Scope, requirements, schedule, cost, quality, resources, communications, risk, procurement, stakeholder engagement |
| Baselines | Scope, schedule and cost |
| Other elements | Change management plan, configuration management, life cycle, approach, governance |

**Project documents**, such as the risk register, issue log and assumption log, support the plan and change far more often.

| | Plan | Documents |
|---|---|---|
| Purpose | How we will manage | What is happening and what we know |
| Change | Through change control once baselined | Updated as work proceeds |

The three **baselines** together are sometimes called the performance measurement baseline. Performance is measured against them; changing one needs approval.

**Charter and plan:** the charter authorizes and is short. The plan directs and is as detailed as the project needs.

In adaptive work the plan is lighter and layered:

| Level | Artifact |
|---|---|
| Vision | Product vision |
| Roadmap | Themes and rough timing |
| Release | Release goal and forecast |
| Iteration | Iteration goal and backlog |
| Day | Daily coordination |

This is **rolling wave planning** or progressive elaboration: detail the near, sketch the far.

---

### 1.6 Estimate work effort and resources

| Technique | How | Use when | Accuracy |
|---|---|---|---|
| Analogous | Compare with a similar past project | Little detail, early | Lower, quick |
| Parametric | Rate multiplied by quantity | Reliable rates exist | Better if the model is sound |
| Bottom-up | Estimate work packages and add | Detail is known | Higher, slow |
| Three-point | Optimistic, most likely, pessimistic | Uncertainty matters | Shows range |
| Expert judgement | Ask those who know | Always as a check | Depends on expert |
| Relative (story points) | Compare items with each other | Adaptive teams | Good for forecasting with velocity |

**Three-point formulas**

- Triangular: (O + M + P) / 3
- Beta, often called PERT: (O + 4M + P) / 6
- Beta standard deviation: (P − O) / 6

**Worked example.** O = 8 days, M = 11 days, P = 26 days. Triangular = 45 / 3 = **15**. Beta = (8 + 44 + 26) / 6 = **13**. Standard deviation = 18 / 6 = **3** days.

**Effort** is work content, such as 80 hours. **Duration** is elapsed time, such as three weeks. Two people do not always halve the duration.

Estimates belong to those who will do the work, are given as ranges early and are revised as knowledge grows.

---

### 1.7 Assess consolidated plans for dependencies, gaps and value

Put the plans side by side and look for trouble.

| Check | Question |
|---|---|
| Dependencies | What does each part need from another, and when? |
| Dates | Do the schedules agree on shared milestones? |
| Resources | Is anyone booked twice? |
| Money | Does the spending profile match the schedule? |
| Gaps | Who does integration testing, training, data, transition? |
| Risks | Does one plan's mitigation create another's problem? |
| Assumptions | Do two plans assume opposite things? |
| Value | Does the combined plan still deliver the benefits at an acceptable cost? |

A **dependency board** or integration calendar makes cross-team needs visible:

| Needs | From | By | Status |
|---|---|---|---|
| Interface specification | Hardware team | Month 6 | Agreed |
| Test environment | Operations | Month 9 | At risk |
| Trained users | HR | Month 14 | Not planned |

The third row is a gap: nobody owns it.

If integration shows that benefits no longer justify the cost, say so to the sponsor. Continuing to plan a project that should be reshaped or stopped wastes money.

---

### 1.8 Maintain the integrated plan

A plan is maintained, not finished.

- Update after **approved** changes, and keep versions
- Refine near-term detail as each wave arrives
- Review dependencies on a regular rhythm
- Record decisions and assumptions
- Retire information that is no longer true

**Rebaselining** replaces a baseline after an approved change makes the old one meaningless. It needs authority. Rebaselining to hide poor performance is unethical.

---

### 1.9 Collect and analyze data for decisions

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["<b>Data</b><br/>raw observations"] --> B["<b>Information</b><br/>data in context"] --> C["<b>Report</b><br/>information for a reader"]
    C --> D["<b>Decision</b>"]:::key
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

In the *PMBOK® Guide* vocabulary you may see **work performance data**, **work performance information** and **work performance reports**. Data is "40% of tests run"; information is "testing is two weeks behind plan"; a report sets this out for a decision.

Before acting on data, ask: Is it accurate? Current? Complete? Compared with what? Does it show cause or only correlation?

| Decision tool | Use |
|---|---|
| Weighted scoring | Choose among options on several criteria |
| Decision tree | Compare options with uncertain outcomes |
| Trend analysis | See direction before a threshold is crossed |
| Alternatives analysis | Make options explicit |

---

### Inside the subsidiary plans

The exam rarely asks you to recite a plan, but it often asks which plan should have answered a question.

| Plan | Answers |
|---|---|
| Scope management | How will scope be defined, validated and controlled? |
| Requirements management | How will needs be collected, prioritized and traced? |
| Schedule management | Which method, units, thresholds and update rhythm? |
| Cost management | How are costs estimated, budgeted and controlled? |
| Quality management | Which standards, reviews and records? |
| Resource management | How are people and things acquired, developed and released? |
| Communications management | Who receives what, when and how? |
| Risk management | How are risks identified, rated and owned? |
| Procurement management | How is buying run? |
| Stakeholder engagement | How will people be involved? |
| Change management | Who can approve what, and how is a change requested? |
| Configuration management | How are versions of items identified and controlled? |

**Change management** and **configuration management** are easy to mix. Change management controls *decisions* about altering baselines. Configuration management controls the *identity and versions* of products and documents, so that everyone works from the right one.

### The life cycle and its gates

A **project life cycle** is the series of phases from start to finish. A **phase gate** at the end of a phase reviews evidence and decides to continue, change, repeat, pause or stop.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Initiate"] --> G1{"Gate"} --> B["Design"] --> G2{"Gate"} --> C["Build"] --> G3{"Gate"} --> D["Transition"]
```

Phases can run in sequence or overlap. Overlapping saves time and increases the chance of rework.

The *PMBOK® Guide*, Eighth Edition, also groups management activity into five **focus areas**: initiating, planning, executing, monitoring and controlling, and closing. They are not phases. All five can happen within one phase or iteration.

### Assumptions and constraints

| Term | Meaning | Example |
|---|---|---|
| Assumption | Believed true for planning, without proof | "The vendor will have capacity in spring" |
| Constraint | A limit on choices | "Must be live before the licence expires" |

Keep an **assumption log**. Each important assumption deserves an owner, a way to test it and a date. An untested assumption with large consequences is a risk in disguise.

### Planning with the team

A plan written alone contains one person's blind spots. Planning together brings real estimates, exposes dependencies and creates commitment.

| Workshop | Produces |
|---|---|
| Kick-off | Shared purpose and ground rules |
| WBS session | Deliverables and gaps |
| Dependency mapping | Sequence and interfaces |
| Risk identification | Register entries and owners |
| Release planning | Roadmap and first iterations |

### Integrating a hybrid plan

Three devices keep two rhythms together.

1. **Integration milestones**: dates when both streams must deliver something that works together.
2. **Interface agreements**: written statements of what passes between them.
3. **A shared dependency review**: short and frequent, with someone from each stream.

**Worked example.** A hardware team works to a twelve-month plan. A software team releases every two weeks. The integration milestones are a bench test in month four, a field test in month eight and acceptance in month eleven. The software backlog is ordered so that what each test needs arrives one iteration early. If the hardware prototype slips, the team tests against a simulator and records the added risk.

### Sustainability in the plan

| Planning element | Sustainability question |
|---|---|
| Requirements | What energy, material and end-of-life standards apply? |
| Approach | Can we learn before we consume resources? |
| Procurement | How do suppliers treat workers and waste? |
| Quality | Will it last, and can it be repaired? |
| Benefits | Which social and environmental effects will we measure? |

### A decision tree

A sponsor asks whether to prototype first. Without a prototype there is a 40% chance of rework costing 100,000. A prototype costs 15,000 and reduces that chance to 10%.

| Option | Expected cost |
|---|---|
| No prototype | 0.4 × 100,000 = 40,000 |
| Prototype | 15,000 + 0.1 × 100,000 = 25,000 |

The prototype has the lower expected cost. The sponsor's tolerance for the worst case still matters.

---

### When the plan meets the first week

A plan is tested the moment work starts. Expect three things. Someone will not have read it. An assumption will turn out wrong. Two people will interpret one sentence differently. None of this shows that planning was wasted. It shows why the plan needs a kick-off that explains it, an owner for each part and a short, regular occasion to correct it. A good test of an integrated plan is whether a team member can answer, from it, what they must deliver next, to whom and by when.

---

### Judgement drills: integration

**The separate plans.** Each lead offers an excellent plan and none mentions the others. Hold one dependency session before any baseline, with the leads drawing what they need from each other.

**The inherited plan.** You take over mid-project and the plan does not match what people are doing. Learn what is actually happening, compare, and update through the proper route. Neither force the team back blindly nor discard the plan.

**The fashionable method.** A director asks for agile on a regulated installation. Explain which parts could gain from short cycles and which need planned assurance, and propose a hybrid with reasons.

---

### Case walkthrough: the museum

*A museum will refit two galleries and launch a digital guide before an anniversary. Building work needs heritage permits. Curators have not decided what visitors want from the guide.*

**Assess.** The building work has high regulation and costly rework. The guide has high requirements uncertainty and cheap change. Both share a fixed date.

**Approach.** Hybrid: predictive for the galleries, adaptive for the guide, with shared milestones at which the two must meet, such as when gallery layouts are frozen so that guide routes can be designed.

**Information.** Permit lead times, visitor research, accessibility requirements, energy use of new lighting.

**Execution.** Contract the building work. Build the guide with an internal team and release a trial version in one existing gallery.

**Integrate.** The guide needs room numbers from the architect; the architect needs the guide team's wireless access points before walls close. Both go on the dependency board. Nobody had planned content writing: assign it.

**Value check.** If permits push the galleries past the anniversary, the guide trial still delivers value on the date. Tell the sponsor that option now.

### Commonly confused

| Pair | The difference |
|---|---|
| Charter and project management plan | Authorizes, against directs how work is managed |
| Plan and schedule | The whole management approach, against the timing of activities |
| Iterative and incremental | Refining by repetition, against delivering in usable parts |
| Effort and duration | Work content, against elapsed time |
| Baseline and forecast | Approved reference, against current expectation |
| Complicated and complex | Predictable with expertise, against emergent |

### Worked scenarios

**Scenario A.** *Two teams' plans assume the same test environment in the same fortnight.* Bring the leads together, look at what each really needs and resequence or add capacity. Update the plan.

**Scenario B.** *A sponsor asks you to start building immediately and plan later.* Explain the risk, propose planning enough to start the well-understood work safely, and agree when the rest will be planned.

**Scenario C.** *Your organization's template requires twenty documents for a three-week project.* Tailor, with the agreement of whoever owns the standard. Do not silently ignore it.

**Scenario D.** *A key assumption in the plan proves false.* Record it, assess the effect across all parts, and take changes to baselines through change control.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Plan form | Detailed plan and baselines | Roadmap, release and iteration plans | Master plan with adaptive parts |
| Who plans | Project manager with experts | Whole team with product owner | Joint, with shared integration points |
| Update | Change control | Every cycle | Each by its own rule, plus integration reviews |
| Estimates | Time and cost | Relative size and velocity | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Unclear requirements and engaged users | Adaptive or hybrid | Detailed upfront specification |
| Safety-critical, regulated, stable work | Predictive with strong controls | Changing approach for fashion |
| Conflicting component plans | Integrated review with owners | Choosing the loudest team's dates |
| A baseline no longer realistic | Impact analysis and formal request | Quietly moving the dates |
| A request to skip planning | Just enough planning, explained | Plain refusal or blind compliance |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 9: The wall*
>
> Nadia did not write a sixty-three-page plan. She borrowed the longest wall in the ticket hall and a roll of brown paper.
>
> Months ran left to right. Marek put up vessel milestones, Priya app releases, the marine contractor the berths, Dele the dates money left and the dates the grant came back. Then Nadia handed out red string. "If you need something from someone else, run a line to it."
>
> There were twenty-three lines. Four ran backwards in time.
>
> Battery status in the app moved to month twenty and was replaced, in month twelve, by something passengers could use on the old boats. The Northbank connection moved forward, at a price. Boat three's dry dock went in, for Tom, as a named line with money against it.
>
> One thing on the wall had no owner at all: training the masters on a vessel with no engine noise. Everyone had assumed somebody.
>
> The board got one page. The grant officer got forty headings, most of them two lines and a pointer. Both came from the same wall.
>
> "You'll have to take it down sometime," said Ruth.
>
> "Every two weeks we'll change it," said Nadia. "That's rather the point."

**Check your answer.** Several plans describe parts. An integrated plan shows what each part owes the others, and gives every gap an owner.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A project has stable, well-understood requirements, strict safety regulation and very expensive rework. Which approach is **most** suitable?

- A. Agile with two-week releases
- B. Predictive
- C. No planning until design is complete
- D. Incremental release to the public

**Question 2.** Optimistic is 4 days, most likely 6, pessimistic 14. What is the beta (PERT) estimate?

- A. 8 people
- B. 6
- C. 9
- D. 7

**Question 3.** Two component plans assume the same specialist full time in the same month. What should the project manager do **first**?

- A. Let the specialist decide whom to disappoint on the day.
- B. Hire a second specialist immediately before looking at priorities.
- C. Review both needs with the leads and assess options for sequencing or capacity.
- D. Extend the project end date.

**Question 4.** Which document formally authorizes the project?

- A. Project charter
- B. Project management plan
- C. Business case
- D. Scope statement

**Question 5.** After an approved change doubles part of the work, the old schedule baseline is meaningless. What should happen?

- A. Keep measuring against it and explain variances forever so that the history stays comparable.
- B. The team edits the dates when convenient.
- C. Delete the baseline.
- D. Rebaseline through the authorized change process and keep the history.

**Question 6 (graphic-based).**

| Deliverable | Requirements certainty | Cost of change | Can be released in parts? |
|---|---|---|---|
| Bridge foundations | High | Very high | No |
| Visitor mobile app | Low | Low | Yes |

Both are in one project. What should the project manager recommend?

- A. Agile for both, for consistency
- B. Predictive for both, for control
- C. Hybrid, with defined integration points
- D. Two unrelated projects with no coordination

**Question 7.** Which statement about effort and duration is correct?

- A. They are always equal.
- B. Effort is work content; duration is elapsed time.
- C. Doubling people always halves duration on any activity.
- D. Duration ignores calendars.

**Question 8.** "Thirty of fifty tests have failed" is best described as:

- A. Work performance data
- B. A baseline
- C. A project charter
- D. A change request

### Case set (questions 9–11)

*A retailer is replacing tills in 80 stores before a holiday peak. Hardware delivery takes twelve weeks. Store staff need training. The software team works in iterations. The sponsor wants every store switched on one weekend.*

**Question 9.** What is the greatest concern with the sponsor's preference?

- A. It takes too long.
- B. It requires no training before the people using it can rely on it.
- C. It prevents iteration.
- D. A single failure would affect all stores at a critical time.

**Question 10.** Which execution strategy is **most** reasonable to recommend?

- A. Pilot in a few stores, then roll out in waves that finish before the peak.
- B. Switch all stores during the peak.
- C. Wait until software is finished before ordering hardware so that nothing is ordered against a design that may change.
- D. Let each store choose its date without coordination.

**Question 11.** The integrated review finds that no plan includes staff training. What should the project manager do?

- A. Assume HR will handle it.
- B. Add it to the closure checklist.
- C. Add it to the integrated plan with an owner, estimate and dependencies, using change control if baselines are affected.
- D. Remove the need by simplifying the report until there is only one figure that nobody can dispute.

**Question 12. (Choose two.)** Which belong to the performance measurement baseline?

- A. Scope baseline
- B. Issue log
- C. Schedule baseline
- D. Stakeholder register
- E. Assumption log

**Question 13.** Early in a project, with little detail, the sponsor wants a rough cost quickly. Which technique fits?

- A. Bottom-up estimating
- B. Analogous estimating
- C. Detailed parametric takeoff of every part
- D. No estimate is permissible

**Question 14.** Integration shows the combined cost now exceeds the expected benefit. What should the project manager do?

- A. Continue, because planning is under way and the permit will follow.
- B. Cut testing to close the gap.
- C. Stop all work personally.
- D. Present the analysis and options to the sponsor and governance.

**Question 15 (matching).**

| Situation | Term |
|---|---|
| 1. Detailing near-term work, sketching later work | P. Parallel running |
| 2. Old and new systems operate together | Q. Tailoring |
| 3. Adapting processes to the project | R. Rolling wave planning |
| 4. Rate multiplied by quantity | S. Parametric estimating |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Stability, regulation and costly rework favour predictive planning.

**2: D.** (4 + 24 + 14) / 6 = 7.

**3: C.** Understand the real need and options before spending or slipping.

**4: A.** The charter authorizes.

**5: D.** A baseline that no longer reflects approved work cannot measure performance.

**6: C.** The deliverables differ in nature but must still meet.

**7: B.** Effort is work, duration is time.

**8: A.** A raw observation is data.

**9: D.** Big bang concentrates risk.

**10: A.** Learn early, spread risk and protect the peak.

**11: C.** A gap needs an owner and a place in the plan.

**12: A and C.** Scope, schedule and cost form the baseline. Logs and registers are project documents.

**13: B.** Analogous estimating is quick and suits little detail.

**14: D.** Value decisions belong to governance, informed by your analysis.

**15: 1-R, 2-P, 3-Q, 4-S.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** understand the project, choose an approach that fits, plan the parts, make them agree and keep them true.

| Enabler | Remember |
|---|---|
| 1.1 Assess | Size, uncertainty, interdependence, regulation |
| 1.2 Approach | Predictive, adaptive, hybrid by fit |
| 1.3 Information | Include sustainability and regulation |
| 1.4 Strategy | Make or buy, phasing, transition |
| 1.5 Plan | Subsidiary plans and three baselines |
| 1.6 Estimate | Analogous, parametric, bottom-up, three-point |
| 1.7 Consolidate | Dependencies, gaps, value |
| 1.8 Maintain | Approved changes, rolling wave |
| 1.9 Data | Data, information, report, decision |

**Flashcards**

| Front | Back |
|---|---|
| Beta estimate? | (O + 4M + P) / 6 |
| Beta standard deviation? | (P − O) / 6 |
| Three baselines? | Scope, schedule, cost |
| Charter versus plan? | Authorizes versus directs |
| Rolling wave? | Detail near, outline far |

<!-- nav -->
Previous: [Task 8: Plan and manage communication](../3%20-%20DOMAIN%201%20-%20PEOPLE/08%20-%20Plan%20and%20manage%20communication.md) | [Contents](../README.md) | Next: [Task 2: Develop and manage project scope](02%20-%20Develop%20and%20manage%20project%20scope.md)
<!-- /nav -->
