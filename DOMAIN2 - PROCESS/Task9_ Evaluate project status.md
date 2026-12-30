![Task 9: Evaluate project status](../assets/d2t09.svg)

# Evaluate Project Status

**Domain II: Process, Task 9** | Reading time: about 35 minutes, plus 35 minutes of practice

Status is the honest answer to three questions: where are we, where will we end up and what should we do about it? A dashboard can answer the first and hide the other two.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 17: All green*
>
> Leo was proud of the dashboard, and it was a good-looking one. Seven workstreams, seven green circles.
>
> Dele's figures, on the next screen, said that the project had spent nine percent more than the value of the work done. Marek's tracker said hull two was "ninety percent complete" and had said so for five weeks. The risk register had last been updated before the welding.
>
> "Where did the colours come from?" said Nadia.
>
> "I asked each lead."
>
> "What did you ask them?"
>
> "If they were on track."
>
> Ruth would see this page on Wednesday, and the grant officer on Friday. Ruth had said, more than once, that she liked green.
>
> Leo looked from the circles to the figures and back. "Nobody lied," he said.
>
> "No," said Nadia. "Nobody was asked anything they could get wrong."

**Before you read on:** what would make a status colour something that can be checked?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 9.1 | Develop project metrics, analysis and reconciliation | What do we measure, and do sources agree? |
| 9.2 | Identify and tailor needed artifacts | What records do we actually need? |
| 9.3 | Help ensure artifacts are created, reviewed, updated and documented | Are they kept alive? |
| 9.4 | Help ensure accessibility of artifacts | Can the right people find them? |
| 9.5 | Assess current progress | Where are we? |
| 9.6 | Measure, analyze and update project metrics | What do the numbers say now? |
| 9.7 | Communicate project status | Who needs to know? |
| 9.8 | Continually assess the effectiveness of artifact management | Is the system working? |

---

### 9.1 Metrics, analysis and reconciliation

A good metric is tied to an objective, defined the same way by everyone, cheap enough to collect, hard to game and linked to an action.

| Area | Example |
|---|---|
| Schedule | Milestones met, float remaining, SPI |
| Cost | CPI, forecast at completion |
| Scope | Accepted deliverables, backlog burnup |
| Quality | Defect rate, rework |
| Risk | Exposure, overdue responses |
| Team | Turnover, sustainable pace |
| Value | Benefit measures |

**Leading** indicators warn early; **lagging** indicators confirm later. **Goodhart's law**, often paraphrased, warns that a measure used as a target stops being a good measure.

**Reconciliation** means making sources agree: schedule with cost, invoices with progress, the team's board with the report. A disagreement is a finding, not an inconvenience.

#### Status colours need rules

| Colour | Example definition |
|---|---|
| Green | Forecast within 5% of baseline; no unmanaged threat to a milestone |
| Amber | 5–10% off, or a threat with a credible recovery plan |
| Red | Over 10% off, or a milestone will be missed without a decision |

---

### Earned value in full

| Item | Formula |
|---|---|
| Cost variance | CV = EV − AC |
| Schedule variance | SV = EV − PV |
| Cost performance index | CPI = EV / AC |
| Schedule performance index | SPI = EV / PV |
| Estimate to complete | ETC = EAC − AC |
| Variance at completion | VAC = BAC − EAC |

| Estimate at completion | Use when |
|---|---|
| EAC = BAC / CPI | Current cost performance will continue |
| EAC = AC + (BAC − EV) | The past variance was one-off; the rest goes to plan |
| EAC = AC + (BAC − EV) / (CPI × SPI) | Both cost and schedule performance affect the rest |
| EAC = AC + new bottom-up ETC | The original estimate is no longer valid |

**To-complete performance index**: the efficiency needed on the remaining work.

> TCPI = (BAC − EV) / (BAC − AC)

Use EAC in place of BAC in the denominator if a new target is approved.

**Worked example.** BAC 1,000, PV 500, EV 400, AC 500.

| Result | Value |
|---|---|
| CV | −100 |
| SV | −100 |
| CPI | 0.80 |
| SPI | 0.80 |
| EAC (typical) | 1,250 |
| EAC (one-off) | 1,100 |
| VAC (typical) | −250 |
| TCPI to meet BAC | 600 / 500 = 1.20 |

Needing 1.20 when you have achieved 0.80 is very unlikely without real change.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
xychart-beta
    title "Cumulative value: planned (grey), actual cost (teal bars)"
    x-axis [M1, M2, M3, M4, M5]
    y-axis "Thousands" 0 --> 600
    line [80, 180, 290, 400, 500]
    bar [90, 200, 310, 410, 500]
```

Actual cost tracks the plan closely here, which looks healthy until you learn that earned value is only 400. **Spending to plan is not progress.**

#### Measuring percent complete

| Rule | Method |
|---|---|
| 0/100 | No value until finished |
| 50/50 | Half at start, half at finish |
| Weighted milestones | Value at defined points |
| Units complete | Counted items |

These stop "ninety percent complete" lasting for weeks.

---

### Agile status

| Chart | Shows |
|---|---|
| Burndown | Work remaining |
| Burnup | Completed against total scope |
| Cumulative flow | WIP, cycle time and bottlenecks |
| Velocity chart | Completed per iteration |

Working, accepted product is the primary measure of progress in agile thinking. A story is done or not done.

---

### 9.2 Identify and tailor artifacts

An **artifact** is a document, template, output or record.

| Family | Examples |
|---|---|
| Strategy | Charter, business case, vision |
| Logs and registers | Risk, issue, assumption, change, stakeholder, lessons |
| Plans | Management and subsidiary plans |
| Hierarchy charts | WBS, RBS, risk breakdown |
| Baselines | Scope, schedule, cost |
| Visual data | Dashboards, burn charts, boards |
| Reports | Status, quality, risk |
| Agreements | Contracts, team charter |

Tailor by asking: who uses it, for what decision, what happens without it, is it required, and can two be merged? An artifact nobody uses is waste; a missing required one is exposure.

---

### 9.3 and 9.4 Keep artifacts alive and accessible

| Practice | Purpose |
|---|---|
| Owner and review rhythm per artifact | It stays current |
| Version control | One truth, history kept |
| Configuration management | Controlled versions of deliverables and documents |
| One repository, clear naming | It can be found |
| Access rights by need | Confidentiality and availability |
| Retention rules | Legal and audit obligations |

Accessibility includes people with disabilities and people without the project's tools.

---

### 9.5 to 9.7 Assess, update and communicate

1. Collect actuals from agreed sources.
2. Reconcile.
3. Compare with baseline or forecast.
4. Analyze causes and trends.
5. Forecast the finish.
6. Identify decisions.
7. Report to each audience.
8. Follow up.

**Trend** beats snapshot.

| Month | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| CPI | 1.02 | 0.99 | 0.95 | 0.91 |

Still "amber" by a rule, but heading one way. Say so.

---

### 9.8 Assess artifact management

Ask periodically: Are records current? Do people find what they need? Are decisions traceable? Which artifacts has nobody opened? Then change the system.

### Planning measurement

Decide before work starts.

| Decision | Example |
|---|---|
| Questions to answer | Will we meet the date? Is quality holding? |
| Metrics | Milestone forecast, defect escape rate |
| Collection | Automated where possible |
| Frequency | Weekly for flow, monthly for cost |
| Thresholds | Values that trigger action |
| Owner | Who explains and acts |

Measuring costs effort. A metric that never changes a decision should go.

### Analyzing variance

| Step | Question |
|---|---|
| Size | How large, absolute and relative? |
| Significance | Does it cross a threshold or affect the critical path? |
| Cause | What produced it? |
| Trend | Is it growing? |
| Forecast | Where does it lead? |
| Action | Correct, prevent, accept or escalate? |

### Interpreting the four quadrants

| CPI | SPI | Reading | First questions |
|---|---|---|---|
| Above 1 | Above 1 | Under cost, ahead | Were estimates padded? Is quality holding? |
| Above 1 | Below 1 | Under cost, behind | Is the work under-resourced? |
| Below 1 | Above 1 | Over cost, ahead | Did we crash or use overtime? |
| Below 1 | Below 1 | Over cost, behind | What is the root cause, and is the plan realistic? |

Good indices deserve a question too.

### Reading a burndown

| Shape | Possible meaning |
|---|---|
| Flat, then a cliff | Work accepted only at the end; items too large |
| Rises | Scope added |
| Steadily above the ideal line | Over-commitment or blockers |
| Far below early | Estimates too high or scope removed |

Charts raise questions; the team supplies answers. Do not use them to judge individuals.

### Information radiators and dashboards

A good dashboard is current, small, honest and understandable without a narrator. State the date of the data. Show trend arrows with their basis. Avoid averages that hide a failing stream.

| Poor | Better |
|---|---|
| "Testing 80%" | "240 of 300 tests passed; 12 failed; 48 not run" |
| "On track" | "Forecast finish 12 June; baseline 10 June" |
| "Some risks" | "Two high risks without an active response" |

### Logs that earn their keep

| Log | Minimum fields |
|---|---|
| Issue | Description, impact, owner, action, due date, status |
| Change | Request, impact analysis, decision, decider, date |
| Decision | What, why, who, date |
| Assumption | Statement, owner, how and when tested |

Review them in the meetings where action is decided, not in a separate ritual.

---

### Status in depth: a report that drives decisions

A useful status report fits its reader and answers, in this order: what has changed, where we will end up, what is at risk, what decision is needed.

| Section | Content |
|---|---|
| Headline | One or two sentences in plain words |
| Forecast | Finish date and final cost, against baseline |
| Since last report | Achieved and missed |
| Top risks and issues | With owner and next step |
| Decisions needed | What, by whom, by when |
| Changes | Approved and pending |

If the report needs no decision, say so. Readers learn to open reports that respect their time.

### Gathering data without distorting it

| Practice | Effect |
|---|---|
| Take data from the work itself | Less opinion, less effort |
| Agree definitions once | Comparable over time |
| Do not punish bad numbers | People report early |
| Separate progress reporting from performance appraisal | Less inflation |
| Record the data date | No mixing of old and new |

### A forecast comparison

BAC 300,000, PV 150,000, EV 120,000, AC 140,000.

| Assumption | EAC |
|---|---|
| Past variance will not recur | 140,000 + 180,000 = 320,000 |
| Cost performance continues (CPI 0.857) | about 350,000 |
| Cost and schedule both affect (SPI 0.80) | 140,000 + 180,000 / (0.857 × 0.80) = about 402,500 |

The spread is 82,500. The choice of formula is a claim about the future, so say which claim you are making and why.

### Value of earned value, and its limits

Earned value combines scope, time and cost in one view, and gives early warning. It depends on a sound baseline and honest progress rules. It says nothing about quality or benefits, and its schedule index weakens near the end. Use it with milestone forecasts, quality measures and benefit measures.

### Flow status in agile teams

| Observation on a cumulative flow diagram | Likely meaning |
|---|---|
| "In test" band widening | Testing is the constraint |
| "Done" line flat | Nothing is finishing |
| Bands steady and parallel | Stable flow |
| Scope line stepping up | Items added |

Act on the constraint: help testing rather than starting more work.

### Artifact retention and control

Know which records must be kept and for how long, which are confidential and who may change them. Keep superseded versions where audit requires it, clearly marked. Remove access when people leave the project.

---

### Judgement drills: status

**The reassuring average.** Five workstreams are on plan and one is far behind, so the combined figure looks fine. Report the failing stream. Averages hide what needs a decision.

**The chart with no date.** A dashboard is shown in a meeting and nobody knows when its data was taken. Date every view and name its source.

**The private tracker.** A lead keeps their own spreadsheet because the official tool is awkward. Find out what the tool lacks, fix it if possible and return to one source.

**The report nobody wants.** A monthly forty-page pack takes three days to build. Ask each reader what they decide with it and cut to that, keeping whatever obligation requires.

**The awkward number.** The sponsor will dislike the forecast. Tell them before the meeting, with cause and options. Surprise damages trust more than bad news.

**The metric that is gamed.** Closed tickets rise while customers still wait, because tickets are split. Measure the outcome, such as time to resolve a customer's problem, alongside counts.

**The missing decision.** A meeting reviews status for an hour and ends with nothing agreed. Put the decisions needed first, with the owner of each.

**The stale register.** Risks have not changed in two months. That rarely means the risk picture is stable. Review it with the team and retire or revise entries.

---

### Extended example: one month's status, assembled

A project to open a new service desk is in month six of ten.

**Collect.** Schedule tool: three of four milestones met. Finance: spend 540,000. Earned value from completed work packages: 500,000. Planned value: 560,000. Quality log: 14 open defects, two severe. Risk register: recruitment risk now an issue.

**Reconcile.** Finance shows 540,000 but 30,000 of completed partner work is not yet invoiced. Actual cost is 570,000.

**Calculate.** CV = −70,000. SV = −60,000. CPI = 0.88. SPI = 0.89.

**Interpret.** The cost gap is mostly the partner's extra days on integration. The schedule gap is recruitment: training cannot start without staff.

**Forecast.** BAC 1,000,000. If cost performance continues, about 1,140,000. A bottom-up review of the remaining work suggests 1,080,000. Opening date: two weeks late unless four temporary staff are hired.

**Decide.** The report's first lines: "Forecast opening is two weeks late and cost 8% over. Approving temporary staff by the 10th recovers the date for an added 24,000. Decision needed from the service director."

**Tailor.** The director receives that page. The team sees the defect list and integration tasks. Finance gets the accrual correction. The same facts, three views.

---

### Case walkthrough: the training rollout

*Forty courses are planned over ten months at 2,000 each. At month five, twenty were planned, sixteen delivered and 36,000 spent.*

BAC 80,000. PV 40,000. EV 32,000. AC 36,000. CPI 0.89. SPI 0.80. EAC = 80,000 / 0.89 = about 90,000. Cause: cancellations from low enrolment, with room fees still paid. Options: merge sessions, change booking terms or reduce course count with sponsor approval. Report the forecast, the cause and the decision needed.

### Commonly confused

| Pair | The difference |
|---|---|
| Variance and trend | Gap now, against direction |
| EAC and ETC | Total expected, against remaining |
| BAC and EAC | Original budget, against forecast |
| Metric and target | What is measured, against the value wanted |
| Change log and issue log | Change requests, against current problems |

### Worked scenarios

**Scenario A.** *A team member asks you to report green until next month's recovery.* Report accurately with the recovery plan.

**Scenario B.** *Two reports give different completion figures.* Find the definitions and sources, reconcile and fix the process.

**Scenario C.** *Nobody reads the weekly report.* Ask what readers need and tailor or replace it.

**Scenario D.** *A new team member cannot find the current plan.* Fix the repository and naming, not just the one request.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Progress | EVM, milestones | Burnup, flow, accepted work | Combined view with definitions |
| Artifacts | More formal | Lighter, visible | Tailored per stream |
| Rhythm | Periodic | Continuous | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| CPI and SPI below 1 | Over cost and behind | Reading spend as progress |
| Original estimate flawed | New bottom-up estimate | BAC / CPI |
| One-off variance | AC + (BAC − EV) | Assuming it repeats |
| Conflicting data | Reconcile before reporting | Picking the nicer figure |
| Unused artifacts | Tailoring with agreement | Adding more |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 17: Amber*
>
> Nadia and Leo wrote the rules for the colours on one card. A lead did not choose a colour. A lead gave a forecast date and a forecast cost, and the card chose.
>
> Hull two could no longer be ninety percent anything. It had twelve blocks, and a block counted when it had passed inspection. It was seven of twelve.
>
> Three circles turned amber and one red.
>
> "I preferred last week's," said Ruth.
>
> "Last week's was the same project."
>
> Ruth read the red one twice. It was the Northbank connection, where a permit had stalled, and under it was a line saying what decision was wanted, from whom and by when. The name was hers.
>
> She made the call that afternoon.
>
> Leo kept a copy of the all-green page. He said it was to remind him. Nadia suspected that he also still thought it was the better-looking one.

**Check your answer.** A colour can be checked when it follows a written rule applied to a forecast that rests on evidence.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

Use for questions 1 to 4: BAC 600, PV 300, EV 240, AC 320.

**Question 1.** What is the CPI?

- A. 1.33 or so
- B. 0.80
- C. 0.75
- D. 1.25

**Question 2.** What is the schedule variance?

- A. −60
- B. +60
- C. −80
- D. −20

**Question 3.** If current cost performance continues, what is the EAC?

- A. 680, in the same currency
- B. 600
- C. 480
- D. 800

**Question 4.** What TCPI is needed to finish within the original budget?

- A. 0.75
- B. 1.00
- C. About 1.29
- D. About 0.78 so far

**Question 5.** A one-time equipment failure caused an overrun; the remaining work is expected to go to plan. Which formula fits?

- A. BAC / CPI
- B. AC + (BAC − EV) / (CPI × SPI)
- C. BAC − AC
- D. AC + (BAC − EV)

**Question 6 (graphic-based).**

| Sprint | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Total scope | 200 | 200 | 230 | 260 |
| Completed (cumulative) | 25 | 50 | 75 | 100 |

What best explains the slipping finish?

- A. The team's velocity has collapsed.
- B. Scope is growing.
- C. Completed work has stopped.
- D. Sprints are longer.

**Question 7.** A task has been reported "90% complete" for four weeks. What would **best** prevent this?

- A. Objective rules for earning progress, such as defined milestones
- B. Asking more often whether it is on track or not
- C. Removing the task from reports until they are finished
- D. Reporting 100%

**Question 8.** Which log records a problem currently affecting the project?

- A. Risk register
- B. Assumption log
- C. Issue log
- D. Stakeholder register

### Case set (questions 9–11)

*A project has a schedule tool, a finance system and a team board. The finance system shows 70% of budget used, the schedule shows 50% complete and the board shows 40% of stories done. A steering meeting is tomorrow.*

**Question 9.** What should the project manager do **first**?

- A. Report the highest completion figure, since it reflects the most recent view.
- B. Cancel the meeting without explanation and send the slides.
- C. Average the three.
- D. Reconcile the sources and definitions, and state clearly what is not yet confirmed.

**Question 10.** What might the figures indicate?

- A. A possible overrun, since spend is well ahead of completed work
- B. Certain success
- C. That finance data is irrelevant
- D. That the project is finished and can close

**Question 11.** What longer-term change is **best**?

- A. Three separate reports with no link, one from each team
- B. Common definitions, agreed sources and a regular reconciliation
- C. Banning the team board
- D. Reporting only budget used

**Question 12. (Choose two.)** Which make artifacts accessible and reliable?

- A. Personal copies on each laptop
- B. A single controlled repository
- C. Undated files
- D. Version control and named owners
- E. Passwords shared by everyone

**Question 13.** CPI was 1.02, 0.99, 0.95 and 0.91 over four months. What should be reported?

- A. Nothing, until a threshold is crossed
- B. Only the latest figure without context so the report stays short
- C. The adverse trend, its likely cause and proposed action
- D. That performance is stable

**Question 14.** How should a required but rarely read compliance record be treated?

- A. Keep it, since obligation matters, and make it efficient to produce and find
- B. Delete it
- C. Fill it with placeholder text so that the report goes out complete and on time
- D. Stop updating it

**Question 15 (matching).**

| Term | Meaning |
|---|---|
| 1. ETC | P. Expected over or under run |
| 2. VAC | Q. Efficiency needed on remaining work |
| 3. TCPI | R. Value of work actually done |
| 4. EV | S. Cost still to be spent |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** 240 / 320 = 0.75.

**2: A.** 240 − 300 = −60.

**3: D.** 600 / 0.75 = 800.

**4: C.** (600 − 240) / (600 − 320) = 360 / 280 ≈ 1.29.

**5: D.** The variance is treated as atypical.

**6: B.** Completion is a steady 25 a sprint while scope rises.

**7: A.** Objective earning rules.

**8: C.** Issues are current; risks are potential.

**9: D.** Do not report unreconciled figures as fact.

**10: A.** It needs confirming but is a warning.

**11: B.** Fix the system.

**12: B and D.** One controlled truth with ownership.

**13: C.** Trends warn early.

**14: A.** Required records stay.

**15: 1-S, 2-P, 3-Q, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** define measures, reconcile evidence, forecast the finish and tell each audience what needs deciding.

| Enabler | Remember |
|---|---|
| Metrics | Defined, actionable, reconciled |
| Artifacts | Tailored, owned, findable |
| Progress | Evidence, not opinion |
| Status | Trend, forecast, decision |

**Flashcards**

| Front | Back |
|---|---|
| CPI, SPI? | EV/AC, EV/PV |
| Typical EAC? | BAC / CPI |
| Atypical EAC? | AC + (BAC − EV) |
| TCPI? | (BAC − EV) / (BAC − AC) |
| Watermelon? | Green outside, red inside |

<!-- nav -->
Previous: [Task 8: Plan and manage schedule](Task8_%20Plan%20and%20manage%20schedule.md) | [Contents](../README.md) | Next: [Task 10: Manage project closure](Task10_%20Manage%20project%20closure.md)
<!-- /nav -->
