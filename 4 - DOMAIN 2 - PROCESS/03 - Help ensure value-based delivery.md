![Task 3: Help ensure value-based delivery](../assets/d2t03.svg)

# Help Ensure Value-Based Delivery

**Domain II: Process, Task 3** | Reading time: about 35 minutes, plus 30 minutes of practice

A project can finish on time, on budget and on specification and still be a waste. Value is the difference the result makes, compared with what it took to get it. Your job is to keep that difference visible while there is still time to change course.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 11: Nothing until month nineteen*
>
> Ruth had been to a conference and come back with a question.
>
> "When does anyone get anything?"
>
> Nadia showed her the wall. First vessel trials, month nineteen. First passengers on a new boat, month twenty-three.
>
> "I'm not asking about boats. My term is reviewed in month fourteen. What has a passenger got by then?"
>
> It was a selfish question and a good one. Dele had a version of it too: the grant's interim review wanted "evidence of benefit to users", and a photograph of a hull plate would not do.
>
> Priya had an answer ready, which worried Nadia a little. The app could show live departures and how full each boat was, using the old ferries, by month nine. It would cost a sensor on each gangway and two months of her team's time, taken from features for the new fleet.
>
> "Old boats," said Marek. "We're spending project money on boats we're scrapping."
>
> "We're spending it on people who are on them," said Priya.

**Before you read on:** what would you need to know before agreeing to Priya's proposal?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 3.1 | Identify value components with key stakeholders | What counts as value, and to whom? |
| 3.2 | Prioritize work based on value and stakeholder feedback | What first? |
| 3.3 | Assess opportunities to deliver value incrementally | Can some benefit arrive sooner? |
| 3.4 | Examine the business value throughout the project | Is it still worth it? |
| 3.5 | Verify a measurement system is in place to track benefits | How will we know? |
| 3.6 | Evaluate delivery options to demonstrate value | What can we show, and how? |

---

### 3.1 Identify value components

**Value** is the worth of something to someone, set against what it costs. It can be financial or not.

| Component | Examples |
|---|---|
| Financial | Revenue, savings, avoided cost |
| Customer | Time saved, ease, reliability |
| Strategic | New capability, market position |
| Social and environmental | Safety, access, emissions |
| Compliance | Legal obligation met, penalties avoided |
| Organizational | Staff skill, reduced risk, knowledge |

Different stakeholders value different things. Ask each, "What will be better, and how would you notice?"

#### From work to value

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["<b>Outputs</b><br/>what we produce"] --> B["<b>Outcomes</b><br/>what changes"]
    B --> C["<b>Benefits</b><br/>gains from the change"]:::key
    C --> D["<b>Value</b><br/>benefits set against cost"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

A new booking system is an output. Patients booking themselves is an outcome. Less telephone time is a benefit. Value weighs that benefit against what was spent and disrupted.

#### Financial measures

| Measure | Meaning | Prefer |
|---|---|---|
| Net present value (NPV) | Today's value of future cash flows, less investment | Higher; positive |
| Internal rate of return (IRR) | Discount rate at which NPV is zero | Higher |
| Return on investment (ROI) | Net gain divided by cost | Higher |
| Benefit-cost ratio (BCR) | Benefits divided by costs | Above 1 |
| Payback period | Time to recover the investment | Shorter |

**Worked example.** Invest 100,000. Receive 60,000 at the end of year one and 60,000 at the end of year two. Discount rate 10%. Present values: 60,000 / 1.10 = 54,545; 60,000 / 1.21 = 49,587. Total 104,132. NPV = **4,132**. Positive, so it adds value at that rate. Payback is 1 year plus 40,000 / 60,000, about **1.7 years**.

NPV already accounts for project duration, so do not divide it by years. Payback ignores money received after the payback point.

---

### 3.2 Prioritize by value and feedback

| Technique | How it works |
|---|---|
| MoSCoW | Must, should, could, won't |
| Value against effort | Quick wins, major projects, fill-ins, avoid |
| Weighted scoring | Criteria and weights |
| Kano | Basic, performance, excitement |
| Cost of delay and WSJF | Value lost by waiting, divided by job size; highest first |
| Risk-adjusted order | Attack large uncertainty early |

**WSJF**, weighted shortest job first, is used in the Scaled Agile Framework and builds on Don Reinertsen's cost of delay.

| Item | Cost of delay | Job size | WSJF | Order |
|---|---|---|---|---|
| A | 20 | 10 | 2.0 | 3 |
| B | 12 | 3 | 4.0 | 1 |
| C | 15 | 5 | 3.0 | 2 |

Priority also respects **dependencies** and **obligations**. A legal requirement with a date is not optional because it scores low.

In Scrum the **product owner** orders the backlog, informed by stakeholders. Feedback changes the order; loud voices should not.

---

### 3.3 Deliver value incrementally

| Term | Meaning |
|---|---|
| Increment | A usable addition to the product |
| Minimum viable product (MVP), popularized by Eric Ries | The smallest version that tests a key assumption with real users |
| Minimum marketable feature | The smallest feature worth releasing for its own value |
| Release | What is put into use |

Why release early:

- Benefits start sooner
- Feedback arrives while change is cheap
- Risk is reduced
- Confidence and funding are easier to keep
- If stopped, something useful remains

Why not always: some things cannot be split (half a tunnel is not useful), each release has a cost, and users can tire of change.

**Slicing** should be vertical: a thin piece that works end to end, not all the database first and all the screens later.

Predictive projects can deliver incrementally too: phase by phase, site by site or a pilot.

---

### 3.4 Examine business value throughout

The **business case** justified the start. Conditions change, so revisit it.

| When | Ask |
|---|---|
| Phase gates | Do forecast cost and benefit still justify continuing? |
| Major change | What does it do to value? |
| Release reviews | Are users getting what we assumed? |
| External shocks | Is the need still there? |

Options are **continue, change, pause or stop**. **Sunk cost**, money already spent, should not decide it; only future costs and future benefits matter. Stopping a project that no longer delivers value is a sign of good governance.

**Opportunity cost** is the value given up by not choosing the next best option.

---

### 3.5 Verify a measurement system for benefits

The **benefits management plan** sets out:

| Element | Example |
|---|---|
| Benefit | Fewer missed deliveries |
| Measure | Percentage missed per week |
| Baseline | 9% |
| Target | 3% |
| Timeframe | Six months after release |
| Owner | Operations manager |
| Data source | Dispatch system |
| Assumptions and risks | Drivers use the new app |

Verify that the data can actually be collected, that the baseline is recorded before change and that someone will still be responsible **after** the project closes.

| Leading measures | Lagging measures |
|---|---|
| Early signals: sign-ups, task success | Final results: revenue, error rate over a year |

Beware **vanity metrics**, such as downloads, that rise without showing benefit.

---

### 3.6 Evaluate delivery options to demonstrate value

| Option | Shows value through | Watch for |
|---|---|---|
| Prototype | Feedback on a model | Not real value yet |
| Pilot | Real use, small group | Is the group typical? |
| Phased rollout | Benefits site by site | Long mixed operation |
| Feature release | Frequent small gains | Release overhead |
| Parallel run | Evidence against the old way | Double effort |

Demonstrate with **working results and measured effects**, not slides about progress. **Earned value** shows work performed against budget; it does not show that the work is valuable.

---

### Choosing between projects

Organizations rarely have money for everything. Selection methods fall into two groups.

| Group | Examples |
|---|---|
| Benefit measurement | NPV, IRR, BCR, payback, scoring models |
| Constrained optimization | Mathematical models of the best mix |

**A scoring model.**

| Criterion | Weight | Project X | Project Y |
|---|---|---|---|
| Strategic fit | 0.4 | 5 | 3 |
| Financial return | 0.3 | 2 | 5 |
| Risk (higher is safer) | 0.2 | 3 | 4 |
| Social benefit | 0.1 | 4 | 2 |
| **Score** | | **3.6** | **3.7** |

Y leads narrowly. A change in the weight of strategic fit would reverse it, which is worth saying to the decision makers.

### Value stream thinking

A **value stream** is the sequence of steps that takes a request to a delivered result. **Value stream mapping**, from lean practice, records work time and waiting time.

| Step | Work time | Waiting time |
|---|---|---|
| Request | 1 hour | 3 days |
| Analysis | 4 hours | 8 days |
| Build | 3 days | 2 days |
| Approval | 1 hour | 10 days |

Most elapsed time is waiting. Faster building would barely help; faster approval would.

### Feedback that changes priorities

| Source | What it tells you |
|---|---|
| Review comments | Whether the increment meets expectations |
| Usage data | What people really do |
| Support requests | Where they struggle |
| Interviews | Why |
| Market signals | What is changing outside |

Weigh evidence, not volume. One regulator's observation may outweigh a hundred cosmetic requests.

### Defining the minimum well

Ask: **What is the riskiest assumption?** Then ask what is the cheapest way to test it with real users. An MVP can be a manual service behind a simple screen. If people will not use the manual version, automating it will not help. An MVP still has to be safe, lawful and honest.

### Release decisions

| Release when | Hold when |
|---|---|
| It meets the definition of done | Quality would harm users |
| Users can absorb the change | It is their busiest period |
| Value outweighs release cost | Dependencies are missing |

**Release on demand** separates deploying software from switching features on, often with **feature flags**.

### Value for non-commercial projects

Public and charitable work still has value: lives protected, access widened, time saved, trust kept. State it in measurable terms where possible, and do not invent money figures that no one believes. **Compliance projects** are valuable because they avoid harm and keep the licence to operate; prioritize them by the consequence and date of non-compliance.

### Reporting value

| Report this | Alongside |
|---|---|
| Benefits achieved against target | Cost to date and forecast |
| Value delivered this period | What feedback changed |
| Assumptions still untested | How they will be tested |

A short value statement in each status report keeps the question alive: what is better today than last month, and for whom?

---

### Why value slips away

Projects rarely lose value in one dramatic moment. It leaks.

| Leak | Sign | Response |
|---|---|---|
| The need changed | Stakeholders stop attending reviews | Revisit the business case |
| Benefits depend on behaviour nobody planned | "They will just use it" | Add adoption work |
| Scope trimmed until useless | What remains serves no user | Check the minimum that still delivers |
| Delay erodes the advantage | A window or season will be missed | Compare cost of delay with other options |
| Running costs ignored | Operations cannot afford it | Life-cycle view |

### Adoption is part of value

A delivered system that people avoid produces no benefit. Plan for adoption as deliberately as for construction: involve users early, train at the point of need, support the first weeks and measure use. **ADKAR**, a model from Prosci, lists what an individual needs in order to change: awareness, desire, knowledge, ability and reinforcement. If people know how but do not want to, more training will not help.

### Cost of delay

Cost of delay asks what is lost for each week something is not available: revenue not earned, cost not saved, penalty incurred or opportunity missed.

**Example.** Feature A saves 4,000 a week and takes four weeks. Feature B saves 3,000 a week and takes one week. One team does them in turn.

| Order | Delay cost while waiting |
|---|---|
| A then B | B waits 5 weeks in total: 15,000. A waits 4 weeks: 16,000. Total 31,000 |
| B then A | B waits 1 week: 3,000. A waits 5 weeks: 20,000. Total 23,000 |

Doing the smaller, quick item first loses less, even though A is worth more each week. This is the reasoning behind weighted shortest job first.

### Value and risk together

Early work can buy information as well as features. If the largest uncertainty is whether customers will trust an online identity check, test that first, even though a profile page would be easier to show. A backlog ordered only by visible value can postpone the discovery that the whole idea fails.

### Who decides when value is disputed

| Level | Decides |
|---|---|
| Team | How to build |
| Product owner | What comes next within the product |
| Sponsor | Whether the investment still makes sense |
| Portfolio or governance | Which investments continue |

The project manager supplies evidence to each and keeps the question at the right level.

### Value in predictive projects

A bridge cannot be released in halves, yet value thinking still applies. Phase the works so that a temporary route opens early. Sequence to reduce disruption. Use value engineering, which looks for ways to provide the same function at lower life-cycle cost, without reducing what users need. Review the business case at every gate.

---

### Judgement drills: value

**The favourite feature.** A sponsor wants an animated welcome screen first. Ask what it is meant to achieve and compare it openly with the items it would delay. The sponsor may still choose it. Your duty is to make the trade visible.

**The finished but unused.** A new expenses tool is live and most staff still email spreadsheets. Do not report success. Find out why through observation and questions, then address the barrier, whether it is usability, habit, access or an unmet need.

**The shrinking case.** Halfway through, the forecast benefit has fallen by half because a policy changed. Update the business case and put continue, change and stop options to the sponsor. Waiting for the next gate may waste a quarter's spending.

**The early release that hurts.** A team wants to release a payment feature with a known error that affects a few customers. Value is not only speed. Money errors damage trust and may breach rules. Fix first, or release a narrower slice that avoids the fault.

**The benefit with no data.** The plan promises "improved collaboration". Ask what people would do differently and measure that: fewer duplicated files, faster approval, fewer meetings to reconcile versions. If nothing observable can be named, the benefit is not yet defined.

**Two good projects.** One has a higher NPV; the other meets a legal deadline. Compliance with a deadline may be a constraint that comes before comparison. Fund the obligation in its least costly adequate form, then compare the rest.

**The loud customer.** One large client demands features that few others want. Weigh that client's importance against the wider market, show both and let the product owner decide, informed by strategy.

**The last tenth.** The remaining backlog holds only low-value items and the budget is not exhausted. It can be right to finish early and release the money. Spending everything is not an objective.

---

### Extended example: value across a year

A regional clinic network funds a project to reduce missed appointments, which run at 14%.

**Value components.** Patients want easy rescheduling. Clinicians want full lists. Finance wants the cost of empty slots reduced. The equality lead wants to be sure that people without smartphones are not disadvantaged.

**Measures and baseline.** Missed appointment rate by clinic and by patient group, recorded for three months before any change. Target: 9% within six months of rollout.

**Options.** Text reminders are cheap and quick. Online rescheduling takes longer. A predictive model to overbook is expensive and carries fairness risk.

**Order.** Reminders first, in two clinics. They test the largest assumption, that people miss appointments because they forget.

**What happens.** The rate falls to 11%. Follow-up calls show many of the remaining misses are people who knew about the appointment and could not get there. The assumption was partly right.

**Respond.** Online and telephone rescheduling moves up. The predictive model moves down and may never be built. A transport problem appears that software cannot solve, and it is passed to the sponsor as information, not absorbed silently into the project.

**Demonstrate.** Each month the report shows the rate by group against baseline, the cost to date and what was learned. In month eight the rate is 9.4%. The remaining work would cost more than it is likely to recover, and the team recommends stopping and handing monitoring to operations.

Stopping short of the full plan, with the benefit nearly achieved, is a success.

---

### Case walkthrough: the archive

*A county archive will digitize records over three years. The original plan opens the online search when everything is scanned. Funding is reviewed each year.*

**Value.** Researchers want access; staff want fewer retrieval requests; the county wants preservation.

**Prioritize.** Request logs show 20% of collections account for 70% of requests. Scan those first, apart from any at physical risk, which go earlier.

**Increment.** Open search after the first collection. It delivers value in month five and tests the indexing on real users.

**Measure.** Baseline retrieval requests per month before launch. Target a one-third fall for released collections. Owner: the archive manager.

**Re-examine.** At each annual review, compare cost per record and use. Users report that handwriting search matters more than image quality: reorder the backlog.

### Commonly confused

| Pair | The difference |
|---|---|
| MVP and first release of everything important | A test of assumptions, against a full product |
| Output and outcome | Thing produced, against change caused |
| Business case and benefits management plan | Why invest, against how benefits are measured and owned |
| Earned value and business value | Work done against budget, against worth to stakeholders |
| NPV and payback | Total worth today, against speed of recovery |

### Worked scenarios

**Scenario A.** *A low-value feature is championed by a senior manager.* Show the value comparison and let the product owner or sponsor decide openly. Seniority is information, not a priority method.

**Scenario B.** *Half the budget is spent, and a competitor has made the product largely obsolete.* Reassess the business case and present options including stopping. Ignore sunk cost.

**Scenario C.** *Benefits are due a year after closure and nobody owns them.* Assign an operational owner and agree measurement before closing.

**Scenario D.** *An increment is released and hardly used.* Find out why before building the next one.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Value arrives | Mainly at end, or by phase | Each increment | Early from adaptive parts |
| Prioritization | At planning and change control | Continually in the backlog | Both |
| Review of value | Phase gates | Every review | Gates plus reviews |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Choice between projects | Highest NPV, all else equal | Shortest duration alone |
| Uncertain user need | MVP and feedback | Building everything first |
| Benefits doubted midway | Revisiting the business case | Carrying on because of money spent |
| "We delivered everything" | Checking outcomes and benefits | Declaring success |
| Conflicting priorities | Product owner or sponsor with evidence | First come, first served |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 11: The 07:40 is nearly full*
>
> Nadia asked Priya for three numbers: what it cost, what it delayed and how anyone would know it had worked.
>
> The third took longest. They settled on the count of people left behind on the slipway, which nobody had ever recorded. Tom had a master stand there with a clicker for a month. It was thirty-one a day.
>
> "And if it doesn't move?" said Ruth.
>
> "Then we've learned that knowing doesn't help, before we build the same screen for the new boats."
>
> Marek's objection turned out to be worth something. The gangway sensors, he said, should be the model that would go on the new vessels, so that they could be moved across. It added a week and saved a second purchase.
>
> Live departures went out in month nine. By month twelve the number left behind was nineteen. Some people had moved to the 07:20. The bakery fleece woman told Leo she no longer ran.
>
> Ruth put the figure in her review. Dele put it in the grant report. Marek put it nowhere, but was seen checking the screen.

**Check your answer.** You would need the cost, what it displaces, the benefit and how it will be measured.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Project A has an NPV of 80,000 over five years. Project B has an NPV of 70,000 over two years. Based on NPV alone, which should be chosen?

- A. B, because it is shorter
- B. Neither
- C. A, because its NPV is higher
- D. Both must have equal value before either one

**Question 2.** What is the main purpose of a minimum viable product?

- A. To test key assumptions with real users at least cost
- B. To deliver every feature at low quality
- C. To replace all testing
- D. To finish the project early regardless of value delivered

**Question 3.** Items have these cost of delay and size: P (30, 10), Q (18, 3), R (20, 5). Using WSJF, which goes first?

- A. P
- B. R
- C. All together
- D. Q

**Question 4.** Sixty per cent of the budget is spent and forecasts show benefits will never cover total remaining cost. What should weigh in the decision?

- A. Only the money already spent
- B. The future costs and future benefits of each option
- C. The team's attachment to the work
- D. The original enthusiasm of the sponsor who approved it

**Question 5.** Who orders the Product Backlog in Scrum?

- A. The Scrum Master
- B. The developers
- C. The product owner
- D. Each stakeholder for their own items

**Question 6 (graphic-based).**

| Month | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| App downloads | 2,000 | 5,000 | 9,000 | 14,000 |
| Orders placed in app | 300 | 310 | 305 | 300 |

The goal was to increase orders. What does the data suggest?

- A. The benefit is achieved, since downloads rise.
- B. Stop measuring orders.
- C. Add more download advertising.
- D. Downloads are not turning into the intended benefit; investigate why.

**Question 7.** When should the baseline for a benefit measure be captured?

- A. Before the change is introduced
- B. A year after closure
- C. Only if benefits disappoint fall short
- D. It is not needed

**Question 8.** Which slice best represents incremental value?

- A. The whole database, with no screens
- B. One customer task working end to end
- C. All screen designs without function
- D. A complete requirements document

### Case set (questions 9–11)

*A bank plans a new loan system over eighteen months with one release at the end. A competitor is about to launch. Small business customers are frustrated mainly by slow document upload.*

**Question 9.** What should the project manager explore?

- A. Adding more features to the single release
- B. Delaying until the competitor's product can be copied
- C. An earlier increment that solves document upload
- D. Removing customers from reviews

**Question 10.** Which measure best shows the value of that increment?

- A. Lines of code written
- B. Number of meetings held about the feature
- C. Pages of documentation produced for it
- D. Time to complete an application, against the baseline

**Question 11.** A director insists a cosmetic feature be first. What is the **best** response?

- A. Present its value and cost of delay against alternatives for the product owner and director to discuss.
- B. Build it secretly last.
- C. Do it first without discussion so that any problems surface while there is still time.
- D. Refuse to talk about it.

**Question 12. (Choose two.)** Which belong in a benefits management plan?

- A. Each developer's holiday dates
- B. Benefit owner
- C. Source code
- D. Measure and target
- E. Office seating plan

**Question 13.** Invest 50,000 and receive 20,000 a year, undiscounted. What is the payback period?

- A. 2 years years
- B. 3 years
- C. 2.5 years
- D. 4 years

**Question 14.** A benefit-cost ratio of 0.8 means:

- A. Benefits are less than costs
- B. Benefits exceed costs by 80% in total
- C. Payback takes 0.8 years
- D. The return is 80%

**Question 15 (matching).**

| Example | Level |
|---|---|
| 1. A self-service portal | P. Benefit |
| 2. Customers update their own details | Q. Value |
| 3. 20 fewer staff hours a week | R. Output |
| 4. The hours saved weighed against cost and disruption | S. Outcome |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** NPV already reflects time.

**2: A.** It buys learning.

**3: D.** P = 3.0, Q = 6.0, R = 4.0.

**4: B.** Sunk cost cannot be recovered and should not steer.

**5: C.** The product owner is accountable for ordering.

**6: D.** A rising vanity figure with flat orders is a warning.

**7: A.** Without it, change cannot be shown.

**8: B.** A vertical slice can be used.

**9: C.** It brings value and learning forward.

**10: D.** It measures the outcome customers care about.

**11: A.** Evidence and open decision.

**12: B and D.** Ownership and measurement are core.

**13: C.** 50,000 / 20,000 = 2.5 years.

**14: A.** Below 1, costs exceed benefits.

**15: 1-R, 2-S, 3-P, 4-Q.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** agree what value means, do the most valuable work first, release it early where you can, and keep checking that it is real.

| Enabler | Remember |
|---|---|
| 3.1 Components | Financial and non-financial; outputs to value |
| 3.2 Prioritize | MoSCoW, WSJF, value against effort |
| 3.3 Increment | MVP, vertical slices |
| 3.4 Examine | Business case; ignore sunk cost |
| 3.5 Measure | Baseline, target, owner |
| 3.6 Options | Pilot, phase, release, parallel |

**Flashcards**

| Front | Back |
|---|---|
| NPV rule? | Higher and positive is better |
| BCR below 1? | Costs exceed benefits |
| WSJF? | Cost of delay / job size |
| Sunk cost? | Spent; do not let it decide |
| Owner of benefits after closure? | A named operational role |

<!-- nav -->
Previous: [Task 2: Develop and manage project scope](02%20-%20Develop%20and%20manage%20project%20scope.md) | [Contents](../README.md) | Next: [Task 4: Plan and manage resources](04%20-%20Plan%20and%20manage%20resources.md)
<!-- /nav -->
