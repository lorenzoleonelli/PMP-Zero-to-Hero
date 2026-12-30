![Task 8: Plan and manage schedule](../assets/d2t08.svg)

# Plan and Manage Schedule

**Domain II: Process, Task 8** | Reading time: about 40 minutes, plus 35 minutes of practice

A schedule is a model of how work depends on other work. Used well, it tells you which delays matter and which do not. Used badly, it is a picture of hopes with dates attached.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 16: Six weeks*
>
> Kallsen's email was short and courteous. Hull one would float six weeks late.
>
> Leo's first reaction was to add six weeks to everything. Ruth's was to ask why it was not possible to add none.
>
> The truth, Nadia suspected, was somewhere in the network. Vessel trials followed the launch, obviously. Crew training needed a vessel, or did it? The charging connectors had to be tested with a real battery, but the battery was at the supplier and could be tested on land. The app's occupancy screen did not care which boat it was on. The winter timetable cared very much.
>
> And there was the date that could not move at all: the grant required the first new vessel in passenger service by the end of month twenty-four. It was now forecast for the middle of month twenty-four, with two weeks to spare, assuming nothing else went wrong.
>
> "We've used the float," said Leo, reading it carefully.
>
> "Whose float?" said Nadia.

**Before you read on:** does a six-week delay to one activity always delay the project six weeks?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 8.1 | Prepare a schedule based on the development approach | Which kind of schedule? |
| 8.2 | Coordinate with other projects and operations | What else affects our dates? |
| 8.3 | Estimate project tasks (milestones, dependencies, story points) | How long, and in what order? |
| 8.4 | Utilize benchmarks and historical data | What does experience say? |
| 8.5 | Create a project schedule | When will each thing happen? |
| 8.6 | Baseline a project schedule | What do we measure against? |
| 8.7 | Execute a schedule management plan | Are we running it? |
| 8.8 | Analyze schedule variation | How far off, and why? |

---

### 8.1 Choose the form of schedule

| Approach | Schedule form |
|---|---|
| Predictive | Network and Gantt chart with baseline |
| Agile | Roadmap, release plan, iteration plans, or continuous flow |
| Hybrid | Milestones linking a predictive network with iteration cadence |

| View | Best for |
|---|---|
| Milestone chart | Leaders: key dates |
| Gantt (bar) chart | Timing and progress |
| Network diagram | Logic and dependencies |
| Roadmap | Direction without false precision |
| Kanban board | Flow of work |

---

### 8.3 Estimate and sequence

#### Dependency types

| Relationship | Meaning | Example |
|---|---|---|
| Finish-to-start (FS) | B starts after A finishes | Pour, then build |
| Start-to-start (SS) | B starts after A starts | Drafting and review |
| Finish-to-finish (FF) | B finishes after A finishes | Testing and documentation |
| Start-to-finish (SF) | B finishes after A starts | Night guard ends when the new one starts |

A **lag** is a required delay: paint, wait two days. A **lead** lets the successor start early.

| Kind | Meaning |
|---|---|
| Mandatory (hard logic) | Physical or contractual necessity |
| Discretionary (soft logic) | Preference; can be changed |
| External | Depends on something outside the project |
| Internal | Within the project |

#### Story points and relative estimates

Teams size items relative to one another, often using a modified Fibonacci sequence (1, 2, 3, 5, 8, 13) and **planning poker**: everyone reveals at once to avoid anchoring, then discusses differences. **Affinity estimating** sorts many items quickly into size groups. **T-shirt sizing** gives rough bands.

---

### 8.4 Benchmarks and historical data

Use records of similar work, industry rates and your team's own velocity or throughput. Check that the comparison is fair: scale, conditions, skills. **Reference class forecasting**, developed from work by Daniel Kahneman and Amos Tversky and applied to projects by Bent Flyvbjerg, asks how long comparable projects actually took, to counter optimism.

---

### 8.5 Create the schedule

#### Critical path method

The **critical path** is the longest path through the network. It sets the shortest possible project duration. Its activities usually have zero float.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["A: 3"]:::key --> B["B: 5"]:::key
    A --> C["C: 2"]
    B --> D["D: 4"]:::key
    C --> D
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

**Forward pass** (earliest start and finish), counting from day 0:

| Activity | Duration | ES | EF |
|---|---|---|---|
| A | 3 | 0 | 3 |
| B | 5 | 3 | 8 |
| C | 2 | 3 | 5 |
| D | 4 | 8 | 12 |

D starts at the **largest** early finish of its predecessors.

**Backward pass** (latest start and finish):

| Activity | LS | LF | Total float |
|---|---|---|---|
| D | 8 | 12 | 0 |
| B | 3 | 8 | 0 |
| C | 6 | 8 | 3 |
| A | 0 | 3 | 0 |

When several successors follow, take the **smallest** late start.

- **Total float** = LS − ES: delay possible without delaying the project
- **Free float**: delay possible without delaying the next activity's early start. For C: 8 − 5 = 3
- **Negative float**: the plan misses a required date

Path A-B-D = 12 is critical. Path A-C-D = 9.

A project can have more than one critical path, which raises risk. A **near-critical** path deserves watching.

#### Compressing the schedule

| | Crashing | Fast tracking |
|---|---|---|
| Method | Add resources to critical activities | Overlap activities normally in sequence |
| Cost | Increases | May not, directly |
| Risk | Some | Rework |
| Rule | Crash the critical activity with the **lowest cost per day saved** | Only where logic is discretionary |

| Activity | Critical | Days that can be saved | Cost per day |
|---|---|---|---|
| B | Yes | 2 | 800 |
| D | Yes | 1 | 500 |
| C | No | 1 | 100 |

Crash D first, then B. Crashing C saves nothing. Recheck the path after each step.

#### Resources

The critical path ignores resource limits until levelled. The **critical chain** method of Eliyahu Goldratt includes them and protects the finish with buffers.

#### Simulation

**Monte Carlo** runs the network many times with ranges and gives probabilities, such as 80% confidence of finishing by a date. **Path convergence**, where many paths meet, increases the chance of delay.

---

### Agile scheduling

**Timeboxes** have fixed length; scope varies.

**Velocity** is the points a team completes per iteration.

> Remaining 180 points, average velocity 30: about **6 iterations**. With a range of 25 to 36, say **5 to 8**.

**Flow** measures:

| Measure | Meaning |
|---|---|
| Lead time | Request to delivery |
| Cycle time | Start of work to delivery |
| Throughput | Items finished per period |
| WIP | Items in progress |

**Little's Law**: average cycle time = average WIP / average throughput. With 20 items in progress and 5 finished a week, cycle time is 4 weeks. Limiting WIP shortens it.

---

### 8.2 Coordinate with other projects and operations

Operations have freezes, peaks and shutdowns. Other projects share people, environments and suppliers. Keep a calendar of external constraints, agree dependencies with their owners and know who decides priority.

---

### 8.6 and 8.7 Baseline and execute

The **schedule baseline** is the approved schedule used for comparison. The **schedule management plan** states the method, tools, units, thresholds, update rhythm and change rules.

Running it: record actual starts and finishes, estimate remaining work (do not rely on "percent complete" alone), update forecasts and communicate.

---

### 8.8 Analyze variation

| Method | What it tells you |
|---|---|
| Actual against baseline dates | Slippage |
| Float consumption | How much protection is left |
| SV and SPI | Value of work behind or ahead |
| Burndown and burnup | Trend of remaining and completed work |
| Trend of forecast dates | Whether the finish is drifting |

SPI is measured in money and tends toward 1.0 at completion even for late projects, so check the critical path too.

**Response order:** confirm the facts, find whether the critical path or float is affected, understand the cause, analyze options (resequence, compress, reduce scope, move date), then use change control if the baseline must move.

---

### From work packages to activities

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Work package"] --> B["Activity list"] --> C["Sequence"] --> D["Estimate durations"] --> E["Network and dates"]:::key
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Each **activity** has a verb, a single owner and an observable end. "Design" is too vague; "Approve screen layouts" can be finished.

A **milestone** has no duration. Use milestones for decisions, deliveries and external dates.

### A second network, worked fully

| Activity | Duration | Predecessor |
|---|---|---|
| G | 2 | none |
| H | 7 | G |
| I | 4 | G |
| J | 3 | I |
| K | 1 | H, J |

| Activity | ES | EF | LS | LF | Float |
|---|---|---|---|---|---|
| G | 0 | 2 | 0 | 2 | 0 |
| H | 2 | 9 | 2 | 9 | 0 |
| I | 2 | 6 | 2 | 6 | 0 |
| J | 6 | 9 | 6 | 9 | 0 |
| K | 9 | 10 | 9 | 10 | 0 |

Both G-H-K and G-I-J-K equal 10. There are **two critical paths**. Shortening H alone saves nothing, because I-J still takes seven days. To gain a day you must shorten G or K, or one activity on each branch.

Some textbooks count from day 1 instead of day 0. The dates differ by one; the float does not.

### Effect of a delay

| Delay | Float | Project effect |
|---|---|---|
| 2 days | 3 days | None; 1 day of float remains |
| 5 days | 3 days | 2 days late |
| 1 day | 0 | 1 day late |

### Release planning

1. Set the release goal.
2. Order the backlog.
3. Estimate relative size.
4. Use recent velocity, as a range.
5. Allow for holidays and known interruptions.
6. Forecast either what fits by a date, or when a set of items will be done.
7. Update after every iteration.

| Iterations left | Velocity range | Likely points |
|---|---|---|
| 5 | 18 to 24 | 90 to 120 |

With 105 points of essential items, the lower bound does not cover them. Agree now what would be dropped.

### Kanban

Kanban manages flow without fixed iterations: visualize the work, **limit work in progress**, manage flow, make rules explicit and improve. When a column reaches its limit, people help finish before pulling new work.

### Compressing with care

| Before compressing, ask | Because |
|---|---|
| Is the date truly fixed? | Scope or date may be negotiable |
| Which paths will become critical? | The gain may be smaller than expected |
| What does rework cost? | Overlap can add time |
| Are people available? | Money alone does not supply skill |

### Schedule health checks

- Activities without predecessors or successors
- Many fixed dates forcing the logic
- Very long activities that hide progress
- No float anywhere, which suggests optimism
- Actual dates not recorded

A schedule with broken logic cannot tell you what a delay means.

---

### Schedule in depth: what a date is worth

A date produced by adding durations is not a promise. It carries assumptions: people available, approvals on time, suppliers as quoted. Say which assumptions carry the most weight. "12 June, assuming the permit arrives by 1 April" is far more useful than "12 June", because it tells the listener what to watch.

### Estimation biases

| Bias | Effect | Counter |
|---|---|---|
| Optimism | Too short | Reference data |
| Anchoring | First number sticks | Estimate independently first |
| Planning fallacy | Ignores past overruns | Compare with finished projects |
| Padding | Hidden buffers | Visible, shared contingency |
| Student syndrome | Starting late despite slack | Short checkpoints |
| Parkinson's law | Work expands to fill time | Timeboxes, clear done |

**Student syndrome** is a term used by Goldratt; **Parkinson's law** comes from C. Northcote Parkinson.

### Buffers in critical chain

Rather than padding each task, critical chain places a **project buffer** at the end and **feeding buffers** where side paths join the chain. Teams watch how fast the buffer is consumed compared with progress on the chain.

### Fast tracking example

Design takes six weeks and build eight, in sequence: 14 weeks. Start building stable parts after week four: the finish can move to week 12. The two weeks saved carry the risk that late design changes force rework. Overlap the parts least likely to change.

### Crashing example

| Option | Days saved | Extra cost | Cost per day |
|---|---|---|---|
| Second crew on framing | 3 | 3,000 | 1,000 |
| Overtime on wiring | 2 | 1,200 | 600 |
| Weekend delivery | 1 | 900 | 900 |

All three are on the critical path. To save three days, take wiring (2 days, 1,200) and delivery (1 day, 900), total 2,100, which is cheaper than framing at 3,000. Look at combinations as well as unit cost, and check that no other path becomes critical.

### Hybrid schedules

Tie iterations to predictive milestones by dates, not by hope. A simple device is a table of "needed by" points.

| Milestone | Needed from the agile team | Iteration |
|---|---|---|
| Installation start | Device configuration | 6 |
| Acceptance test | Reporting screens | 10 |

### When the date cannot be met

Say so early and bring choices: reduce scope, add resource with its cost, overlap with its risk, move the date, or release in two parts. Each option needs its effect on value. A sponsor can manage bad news received in March. The same news in June leaves them with none of the choices.

---

### Judgement drills: schedule

**The optimistic update.** Every task is "nearly done". Ask for remaining effort and observable completion points, and record actual dates.

**The new fixed date.** A regulator brings a deadline forward by a month. Identify what must be true by then, separate it from what can follow and present options with their risks.

**The float owner.** Two teams each plan to use the same float. Float belongs to the path, not to whoever takes it first. Agree its use openly.

**The missing link.** A task has no successor, so its delay appears harmless. Check the logic: something almost certainly needs its output.

**The holiday.** A forecast ignores a two-week shutdown at a supplier. Add calendars to the model and reforecast, then tell those affected.

**The second critical path.** Recovery of one path leaves another equally long. Watch and manage both; further gains need action on each.

**The unstable velocity.** A team's velocity swings widely. Look for causes such as large items, interruptions or changing membership, and forecast with a wider range until it settles.

**The demand for certainty.** A director says "give me one date". Give the date you would commit to, say its confidence and name the two assumptions that could break it.

---

### Extended example: building and defending a schedule

A community hall refurbishment has these activities, in weeks.

| Activity | Duration | Predecessor |
|---|---|---|
| Survey (S) | 2 | none |
| Design (D) | 4 | S |
| Permit (P) | 6 | D |
| Order materials (M) | 5 | D |
| Build (B) | 8 | P, M |
| Fit out (F) | 3 | B |

Paths: S-D-P-B-F = 2 + 4 + 6 + 8 + 3 = **23**. S-D-M-B-F = **22**. The permit is critical; materials have one week of float.

The trustees want to open in 20 weeks. Options:

- Crash building by two weeks with a larger crew, at a known price
- Fast track: order long-lead materials during late design
- Ask the permit authority about phased approval
- Open the main room first and the kitchen later

Crashing two weeks of building gives 21. Phased approval, if granted, might also save two weeks on the permit path, which would fall to 19. Materials would then be the longest path, at 20 weeks. Each gain on one path exposes the next.

The honest answer to the trustees is a table of options with cost, risk and the date each supports, and a statement that 20 weeks depends on an approval the project does not control.

---

### Case walkthrough: the exhibition

*Stands must be built before an immovable opening. The lighting supplier will be five days late. Lighting has two days of float.*

The project slips three days unless something changes. Options: fast track signage alongside lighting installation (discretionary logic), crash installation with a second crew at a known daily cost, or open one section with temporary lighting (scope decision for the sponsor). Compare cost and risk, choose, update the schedule and watch the path, which may have moved.

### Commonly confused

| Pair | The difference |
|---|---|
| Crashing and fast tracking | Add resources, against overlap |
| Total float and free float | Against project end, against next activity |
| Lead and lag | Start early, against wait |
| Lead time and cycle time | From request, against from start |
| Milestone and activity | Zero duration marker, against work |

### Worked scenarios

**Scenario A.** *A non-critical activity slips within its float.* Monitor; no baseline change.

**Scenario B.** *Management sets an end date earlier than the critical path allows.* Show options with cost and risk; do not simply shorten estimates.

**Scenario C.** *A team's velocity falls for three iterations.* Ask the team why in a retrospective, then reforecast.

**Scenario D.** *A stakeholder asks for a date for the whole backlog.* Give a range based on velocity and state the assumptions.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Fixed | Scope, then date is derived | Time boxes and team | Key milestones |
| Progress | Against baseline | Burnup, velocity, flow | Both |
| Recovery | Compress or replan | Reorder and reduce scope | Choose by stream |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A delay | Checking float and critical path first | Immediate crashing |
| Need to shorten, money available | Crashing cheapest critical activity | Crashing non-critical work |
| Need to shorten, no money | Fast tracking where logic allows | Ignoring rework risk |
| Forced date | Options and risk to sponsor | Cutting estimates |
| Agile date question | Range from velocity | Single certain date |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 16: Whose float*
>
> Nadia and Leo traced it on the wall. The six weeks landed on trials, and trials were on the critical path. Training was not, if the masters used Bert's videos and a simulator first. The connector test could be done on land with the battery, a week of rented load bank instead of five weeks of waiting.
>
> That left three.
>
> Kallsen offered a second shift, priced. Nadia asked which activities it shortened, and by how much each, and learned that half the price bought time on fitting out the passenger cabin, which was not holding anything up. She bought the other half.
>
> Crew training overlapped sea trials, which the maritime inspector allowed for daylight sessions only.
>
> Forecast service: month twenty-three and three weeks. She reported it with the confidence Marek would put on it, which was not much, and listed the two things that could break it.
>
> "You told me we had float," said Ruth.
>
> "We had it. We've spent it. From here every day is a real one."

**Check your answer.** No. It depends on the float on that activity and on whether the path through it becomes critical.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

Use this network for questions 1 to 3: A (4) precedes B (6) and C (3). B precedes D (2). C precedes E (8). D and E precede F (1).

**Question 1.** What is the project duration?

- A. 13
- B. 15
- C. 16
- D. 24

**Question 2.** What is the total float of activity B?

- A. 3
- B. 0 days
- C. 2
- D. 6

**Question 3.** To shorten the project by one day, which should be considered?

- A. B or D alone
- B. Only B
- C. Only D
- D. A, C, E or F

**Question 4.** Adding resources to shorten critical activities is:

- A. Fast tracking
- B. Levelling
- C. Crashing
- D. Smoothing

**Question 5.** A team has 240 points remaining and averages 40 points per two-week sprint. What is the best forecast?

- A. 6 weeks
- B. About 12 weeks, stated with a range
- C. Exactly 12 weeks, guaranteed from today
- D. 24 weeks

**Question 6 (graphic-based).**

| Activity | On critical path | Max days saved | Cost per day saved |
|---|---|---|---|
| P | Yes | 2 | 900 |
| Q | No | 3 | 100 |
| R | Yes | 1 | 600 |
| S | Yes | 2 | 700 |

Which should be crashed first?

- A. Q
- B. P
- C. S
- D. R

**Question 7.** Concrete must cure for five days before building on it. This five-day wait is a:

- A. Lag
- B. Lead
- C. Float
- D. Milestone

**Question 8.** WIP averages 30 items and throughput 10 items a week. What is the average cycle time?

- A. 300 weeks
- B. 20 weeks
- C. 3 weeks
- D. 0.3 weeks

### Case set (questions 9–11)

*A product launch is fixed for a trade show. Development is iterative; packaging is predictive with a supplier. The supplier reports a two-week delay; packaging had one week of float.*

**Question 9.** What is the effect if nothing changes?

- A. None
- B. The launch is threatened by about one week
- C. The launch moves two weeks earlier than planned
- D. Development stops

**Question 10.** What should the project manager do **first**?

- A. Cancel the trade show and accept the loss.
- B. Add developers.
- C. Confirm the facts and analyze options with the supplier and team.
- D. Report that everything is on track.

**Question 11.** Which option is fast tracking?

- A. Paying the supplier for a night shift to hurry
- B. Removing a feature
- C. Moving the trade show to a date that suits the team
- D. Starting packaging assembly while final artwork checks continue

**Question 12. (Choose two.)** Which statements about the critical path are true?

- A. It is the longest path through the network.
- B. It is always the path with the most activities.
- C. Delay to it delays the finish unless recovered.
- D. It contains only the most important work.
- E. It never changes.

**Question 13.** Why do planning poker participants reveal estimates simultaneously?

- A. To reduce anchoring on the first voice
- B. To finish without discussion
- C. To compare individuals' productivity and set targets
- D. To calculate cost

**Question 14.** SPI is 0.99 near the end of a project that is clearly two months late. Why?

- A. The project is actually on time.
- B. SPI is always accurate at the end and can be relied on to show the final position.
- C. Money-based SPI tends toward 1.0 as remaining work is earned, so dates must also be checked.
- D. The budget changed.

**Question 15 (matching).**

| Relationship | Example |
|---|---|
| 1. Finish-to-start | P. Testing cannot finish until development finishes |
| 2. Start-to-start | Q. A new guard starting allows the old one to finish |
| 3. Finish-to-finish | R. Print after proof approval |
| 4. Start-to-finish | S. Editing can begin once writing has begun |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** A-B-D-F = 4 + 6 + 2 + 1 = 13; A-C-E-F = 4 + 3 + 8 + 1 = 16.

**2: A.** The B-D path is 3 days shorter than the critical path.

**3: D.** Only critical activities shorten the project.

**4: C.** Crashing buys time with resources.

**5: B.** Six sprints of two weeks, with honest uncertainty.

**6: D.** R is critical and cheapest per day among critical activities.

**7: A.** A required wait is a lag.

**8: C.** 30 / 10.

**9: B.** Two weeks of delay less one week of float.

**10: C.** Facts and options first.

**11: D.** Overlapping work normally done in sequence.

**12: A and C.** It is defined by duration.

**13: A.** Simultaneous reveal protects independent judgement.

**14: C.** A known weakness of SPI.

**15: 1-R, 2-S, 3-P, 4-Q.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** model the logic, know the critical path and float, forecast honestly and respond with options.

| Enabler | Remember |
|---|---|
| Form | Network, roadmap or flow by approach |
| Estimate | Dependencies, points, history |
| Create | Forward and backward pass |
| Compress | Crash or fast track |
| Analyze | Float, SPI, trend |

**Flashcards**

| Front | Back |
|---|---|
| Total float? | LS − ES |
| Crash which? | Cheapest critical activity |
| Fast track risk? | Rework |
| Little's Law? | Cycle time = WIP / throughput |
| Critical path? | Longest path |

<!-- nav -->
Previous: [Task 7: Plan and optimize quality of products and deliverables](07%20-%20Plan%20and%20optimize%20quality%20of%20products%20and%20deliverables.md) | [Contents](../README.md) | Next: [Task 9: Evaluate project status](09%20-%20Evaluate%20project%20status.md)
<!-- /nav -->
