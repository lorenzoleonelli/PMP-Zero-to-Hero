![Task 8: Evaluate external business environment changes](../assets/d3t08.svg)

# Evaluate External Business Environment Changes

**Domain III: Business Environment, Task 8** | Reading time: about 35 minutes, plus 30 minutes of practice

Projects are planned inside a picture of the world, and the world does not agree to hold still. Laws, markets, technology and politics move. The skill is noticing early and asking one question: what does this do to what we are building, and is it still worth it?

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 26: From the first of April*
>
> Dele read it on the train and telephoned from the platform.
>
> A tariff of thirty-five percent on imported battery cells, from the first of April. The cells for vessel three and the shore battery were due to ship in May.
>
> "One point one million," he said. "Give or take the currency."
>
> That was not all the week brought. A draft national rule would require a different fire barrier in passenger vessel battery rooms, for hulls completed after a date not yet fixed. And a regional newspaper had revived, with a drawing, the idea of a bridge.
>
> Ruth asked which of the three she should worry about. Tom said the bridge had been coming in ten years since before he was born. Marek wanted to redesign the battery room at once. Dele wanted the cells on a boat by Friday.
>
> Nadia drew three columns on the wall, next to what remained of the plan, and wrote at the top of each: *How sure? How soon? What does it change?*

**Before you read on:** which of the three deserves action now, which preparation and which only watching?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 8.1 | Survey changes to the external environment | What is moving out there? |
| 8.2 | Assess and prioritize the impact on scope or backlog | What does it change, and what first? |
| 8.3 | Continually review for impacts | Are we still looking? |

---

### 8.1 Survey the environment

**PESTLE** is a common prompt list.

| Letter | Area | Examples |
|---|---|---|
| P | Political | Elections, trade policy, public priorities |
| E | Economic | Inflation, exchange rates, demand |
| S | Social | Demographics, expectations, work patterns |
| T | Technological | New capabilities, obsolescence |
| L | Legal | Legislation, regulation, court decisions |
| E | Environmental | Climate, resource limits, extreme weather |

Geopolitical events, such as sanctions, conflict or supply route disruption, cut across several.

| Tool | Use |
|---|---|
| SWOT | Internal strengths and weaknesses; external opportunities and threats |
| Porter's five forces | Competitive pressure in an industry |
| Scenario planning | Prepare for several plausible futures |
| Horizon scanning | Look for weak early signals |
| Stakeholder and expert input | Early warning from those close to it |

**VUCA** (volatility, uncertainty, complexity, ambiguity) is shorthand for turbulent conditions.

#### Sources and owners

| Source | Watched by | Rhythm |
|---|---|---|
| Regulators and official notices | Compliance lead | Monthly and alerts |
| Supplier and market news | Procurement | Fortnightly |
| Technology | Technical lead | Each release |
| Competitors and users | Product owner | Continually |
| Economy and funding | Finance | Monthly |

---

### 8.2 Assess and prioritize impact

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Signal"] --> B["Verify"]
    B --> C["Assess: certainty,<br/>timing, effect"]:::key
    C --> D["Act now"]
    C --> E["Prepare and set a trigger"]
    C --> F["Watch"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

| Question | Why |
|---|---|
| Is it real and reliable? | Avoid acting on rumour |
| How certain? | Draft, announced or in force |
| When does it bite? | Time available |
| What is affected? | Scope, backlog, cost, schedule, risk, benefits |
| What are the options? | Including none |
| Who decides? | Governance level |

| Status of the change | Typical treatment |
|---|---|
| In force or certain | Issue or change request |
| Likely | Risk with a planned response |
| Possible | Risk to monitor, with a trigger |
| Speculative | Note and watch |

**Predictive work:** assess, raise a change request, update baselines if approved. **Adaptive work:** add or reorder backlog items; the product owner weighs them against value, and governance decides if objectives or funding change.

Mandatory changes (law, safety) come first; then those affecting whether the product is still worth having; then improvements.

#### Impact on value

Ask whether the business case still holds. A change can make a project more valuable, less valuable or pointless. Recommending that it stop can be the correct professional act.

---

### 8.3 Keep reviewing

- Put external change on the agenda of risk reviews and release planning
- Assign watchers
- Define triggers that prompt action
- Revisit earlier assessments: drafts change, dates move
- Record what was decided and why

---

### Turning change into opportunity

A new standard can favour early adopters; a new technology can cut cost; a competitor's withdrawal can open a market. Use the opportunity strategies from risk management.

### Ethics in responding

Speed does not excuse breaking rules. Front-loading imports before a tariff may be lawful commercial planning; mislabelling goods to avoid it is not. When the law is unclear, ask specialists.

---

### External change in depth: how sure, how soon, what it changes

Three questions sort most signals.

| How sure? | How soon? | Sensible stance |
|---|---|---|
| High | Near | Act: change or backlog, with decision |
| High | Far | Plan: schedule it, keep design options |
| Low | Near | Prepare: contingency and trigger |
| Low | Far | Watch: owner and review date |

### Scenario planning in an hour

1. Name the two uncertainties that matter most.
2. Combine their extremes into a few scenarios.
3. For each, ask what we would wish we had done.
4. Find actions that help in several of them.
5. Set the signs that show which is arriving.

It does not predict. It stops the team from assuming that only one future exists.

### Options that keep doors open

| Option | Example |
|---|---|
| Modular design | Swap a component when a standard changes |
| Short commitments | Renewable supplier terms |
| Phased funding | Decide the next stage later |
| Second source | Switch if trade rules change |
| Space and capacity | Leave room for a future fitting |

Keeping an option open has a cost. Pay it where uncertainty is high and reversal would otherwise be expensive.

### Communicating external change

State what has happened, what it may mean, how certain you are, what you are doing and when you will report again. Avoid both alarm and silence. Teams cope better with "we do not know yet, and here is how we will find out" than with confident statements that change each week.

---

### Second example: when the change is good news

A housing association is retrofitting insulation in 400 homes. Mid-programme, a government scheme offers funding for heat pumps installed in insulated homes, with applications closing in five months.

**Verify.** Published terms; eligibility confirmed by the finance lead.

**Assess.** It could cut residents' bills further. It would need surveys, electrical upgrades, resident consent and installers who are in short supply.

**Strategy.** An opportunity. Enhance the chance of winning by preparing surveys now; do not commit works before the award.

**Protect the core.** The insulation programme is what was promised. The new work must not starve it.

**Decide.** This changes objectives and budget, so it goes to the board, which approves a bid and, if successful, a separate phase with its own plan.

**Backlog and schedule.** Surveys for heat pump suitability are added to the existing home visits, at little extra cost.

**Review.** Watch the scheme for changes to terms and dates until the award.

Not every external change is a threat, and not every opportunity belongs inside the current project.

### The cost of not looking

Teams deep in delivery stop looking up. Put one short standing item in a regular meeting: what has changed outside since last time? Rotate who answers it. Most weeks the answer is nothing, which is cheap. The week it is not, you have time.

### Explain it in your own words

Explain how you treat a certain change, a likely one and a rumour, how an agile team responds to a new mandatory rule and when stopping a project is the right advice.

---

### Reading exam questions on the external environment

**Separate the signal from the response.** The exam rewards checking the facts and judging impact before doing anything expensive.

**Ask whether value survives.** An option that keeps building something no longer wanted is weak, however efficient.

**Respect authority.** A change that alters objectives, funding or contracts goes to governance even on an agile team.

**Walk-through.** *A new technology could replace your main component.* Assess maturity, benefit, switching cost and risk; consult the sponsor and product owner. "Switch immediately" and "ignore until release" both skip judgement.

**Walk-through.** *A regulator publishes a final rule that applies after your project ends but during the product's life.* The product will have to comply in use. Assess now whether designing for it is cheaper than changing later, and let the owner decide.

**Walk-through.** *Exchange rate movement raises imported costs by 8%.* This is happening. Quantify it, check contracts and reserves, look at options and report according to thresholds.

---

### Reading early signals

Weak signals are easy to dismiss because each is small: a consultation paper, a supplier's changed payment terms, a new question from customers, a job advertisement by a competitor. Keep a short list, note the date of each and look monthly for two or three pointing the same way. A pattern justifies attention before any single item would.

### Impact on contracts and suppliers

External change often reaches the project through its suppliers. Check which contracts allow price adjustment, who bears the risk of a change in law, what notice is required and whether a force majeure clause applies. These are legal questions; involve procurement and legal specialists before assuming the answer, and give any required notice in time.

### Keeping the business case alive

At each major external change, restate the case in three lines: what we expected to gain, what has changed, what we now expect. If the three lines no longer support the spending, that is information the sponsor needs promptly, even when the team has done everything well. Stopping or reshaping a project because the world moved is a sign that governance is working.

---

### Case walkthrough: the delivery app

*During development, the operating system maker announces that apps may no longer track location in the background without new consent.*

**Verify.** Official notice, effective in four months. **Assess.** The driver tracking feature breaks; customers' arrival times depend on it. **Priority.** Mandatory and dated. **Options.** New consent flow; track only during active deliveries; drop arrival times. **Decide.** Product owner reorders the backlog; the sponsor is told the date risk for another feature. **Review.** Test on the preview release.

### Commonly confused

| Pair | The difference |
|---|---|
| EEF and external change | Conditions present, against movement in them |
| Risk and issue from outside | Might affect, against is affecting |
| PESTLE and SWOT | External categories, against internal and external position |
| Change request and backlog update | Baseline alteration, against adaptive reordering |
| Monitoring and reacting | Regular looking, against responding after damage |

### Worked scenarios

**Scenario A.** *A news article predicts a new rule.* Verify the source and status, record as a risk, assign a watcher.

**Scenario B.** *A competitor launches the feature you are building.* Reassess value and differentiation with the product owner and sponsor.

**Scenario C.** *A key technology reaches end of support.* Assess security and cost, plan replacement as a change.

**Scenario D.** *A pandemic or disaster disrupts supply.* Protect people, assess, activate continuity plans, replan with governance.

---

### Judgement drills: external change

**The rumour.** A colleague says import rules are changing. Verify before acting.

**The distant date.** A law applies in three years; the product will live ten. Design for it now if cheap; otherwise record the decision.

**The exciting technology.** A new tool appears mid-project. Assess value, risk and switching cost; novelty is not a reason.

**The election.** A new government may cut the funding programme. Prepare scenarios and keep the sponsor informed.

**The currency swing.** Exposure grows. Involve finance, check contract terms and update the forecast.

**The customer shift.** Usage data show behaviour changing. Reorder the backlog with evidence.

**The quiet repeal.** A requirement is withdrawn. Consider removing the related scope, through the proper route.

**The regulator's draft.** A consultation is open. Contributing may shape the rule; coordinate with those who speak for the organization.

---

### Extended example: a tariff, a draft and a headline

A company assembling e-bikes hears three things in one month.

**A tariff on imported motors, gazetted, in ten weeks.** Certain and near. Effect: unit cost up, margin in the business case halved. Options: bring orders forward (cash and storage), qualify a second supplier (six months), raise price (demand risk), redesign for another motor. Action: partial early order within cash limits and start qualification. Route: sponsor and board, because the business case is affected.

**A draft battery labelling rule, date unknown.** Likely but not fixed. Effect: packaging and documentation. Action: leave space in the label design, assign a watcher, set the trigger "final text published".

**A newspaper claim that the city will ban e-bikes from a district.** Unverified. Action: check with the city's published agenda; no item found. Note and watch.

**Backlog.** For the companion app, the product owner moves a new cost-of-ownership feature up, since price sensitivity will rise.

**Review.** In three months the draft rule is published with a longer transition than expected. The risk is downgraded and the packaging change is scheduled with the next print run.

Three signals, three different responses. Treating them alike would have wasted money or time.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Scanning | Risk reviews and gates | Planning and reviews | Both |
| Response | Change request | Backlog reorder | By part |
| Value check | Gate | Each increment | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| External news | Verifying and assessing impact | Instant redesign |
| Confirmed regulation | Change process or backlog with priority | Waiting for enforcement |
| Possible future change | Risk with trigger | Ignoring it |
| Objectives now doubtful | Sponsor and governance review | Carrying on by momentum |
| Agile team, new rule | Product owner reprioritizes, governance if needed | A frozen backlog |

### Key terms

PESTLE, SWOT, scenario planning, horizon scanning, VUCA, trigger, business case review.

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 26: Three columns*
>
> The tariff was certain and ten weeks away. Dele had the supplier's terms read by a lawyer, paid a premium to ship in March and saved a little under nine hundred thousand after storage, insurance and the premium. It went through the board in one sitting, with the risk of damage in storage written beside it.
>
> The barrier rule was likely and undated. Marek did not redesign the room. He moved one pipe run while vessel three was still open, so that the barrier could be fitted later without cutting anything. It cost a day.
>
> The bridge was a drawing in a newspaper. Nadia wrote it down, wrote beside it what would make it real, which was money in a national budget, and gave Leo the job of reading the budget.
>
> Vessel three went into service in month thirty-one, a month late. Aled came to the ribbon and complained about it.
>
> Afterwards Nadia took the last of the brown paper down from the ticket hall wall. Yusuf, who had come for the day, asked what she would do differently. She started to answer, then stopped, and went to find Leo, because it was his turn to hear it.

**Check your answer.** Act on the certain and near, prepare cheaply for the likely, and watch the speculative with a named trigger.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A team hears an unconfirmed report of a new regulation. What should the project manager do **first**?

- A. Stop the project at once.
- B. Verify the source, status and likely applicability.
- C. Redesign the product to avoid the issue.
- D. Ignore it.

**Question 2.** In PESTLE, a change in exchange rates falls under:

- A. Political
- B. Social
- C. Legal
- D. Economic

**Question 3.** A mandatory rule takes effect before the next release of an agile product. What happens?

- A. The team ignores it until after release and tests are done.
- B. The developers decide alone.
- C. The product owner reprioritizes the backlog to meet it, escalating effects on objectives.
- D. The rule is added to the end of the backlog for later.

**Question 4.** An external change means the project's benefits will no longer materialize. What is **most** appropriate?

- A. Review the business case with the sponsor and governance, including stopping.
- B. Continue because work has started.
- C. Hide the change.
- D. Add features at random to restore interest.

**Question 5.** A draft law may or may not pass next year. It should be:

- A. Treated as an issue
- B. Implemented immediately in full by developers
- C. Deleted from consideration
- D. Recorded as a risk with a watcher and a trigger

**Question 6 (graphic-based).**

| Change | Certainty | Time to effect | Impact |
|---|---|---|---|
| W | Low | 3 years | Medium |
| X | High | 6 weeks | High |
| Y | Medium | 1 year | Low |
| Z | Low | 2 years | Low |

Which needs action first?

- A. W
- B. Y
- C. X
- D. Z

**Question 7.** Which tool best prepares for several plausible futures?

- A. Scenario planning
- B. Work breakdown structure
- C. Responsibility matrix
- D. Burndown chart

**Question 8.** How often should the external environment be reviewed?

- A. Only at initiation of the project
- B. Continually, with defined watchers and review points
- C. Only at closure
- D. Never after baselining for any reason

### Case set (questions 9–11)

*A software project depends on a third-party service. The provider announces a 40% price rise in six months. The business case assumed stable prices. The team works in iterations.*

**Question 9.** What should happen **first**?

- A. Assess the effect on cost, value and the business case.
- B. Switch provider today before checking.
- C. Remove the feature without analysis now.
- D. Wait for the invoice.

**Question 10.** Which is a sound set of options to present?

- A. None, since price is outside control of the team
- B. Only paying whatever is asked
- C. Ending the project without discussion with the client
- D. Negotiate, switch, redesign to use less, or accept with revised figures

**Question 11.** Who should decide if the change exceeds project tolerance?

- A. A developer on the team
- B. The provider
- C. The sponsor or governance body
- D. Nobody

**Question 12. (Choose two.)** Which are external environment factors?

- A. A change in trade tariffs
- B. The team's working agreement
- C. A new technology standard
- D. The project's WBS
- E. The sprint backlog

**Question 13.** A competitor releases the feature your team planned as its main advantage. What should the team do?

- A. Ignore competitors.
- B. Reassess value and priorities with the product owner and stakeholders.
- C. Copy it exactly without thought so that nothing is missed.
- D. Cancel all reviews.

**Question 14.** A consultation on a new rule opens. What is **appropriate**?

- A. Submit a personal response in the organization's name without telling anyone.
- B. Wait until the rule is enforced.
- C. Treat the draft as law.
- D. Alert those who represent the organization and contribute relevant evidence.

**Question 15 (matching).**

| Signal | Treatment |
|---|---|
| 1. Law now in force | P. Note and watch |
| 2. Announced change, date set | Q. Issue or immediate change |
| 3. Idea floated in the press | R. Risk with contingency and trigger |
| 4. Likely rule, no date | S. Plan and schedule the change |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Establish the facts.

**2: D.** Exchange rates are economic.

**3: C.** Mandatory items take priority within governance.

**4: A.** Value decides, not momentum.

**5: D.** Uncertain events are risks.

**6: C.** Certain, near and high.

**7: A.** It explores alternatives.

**8: B.** Change does not wait for milestones.

**9: A.** Impact before action.

**10: D.** Real alternatives with trade-offs.

**11: C.** Authority sits with governance.

**12: A and C.** The others are internal to the project.

**13: B.** Reassess openly.

**14: D.** Use the right representatives.

**15: 1-Q, 2-S, 3-P, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** keep looking outward, verify, judge certainty, timing and effect, then act, prepare or watch.

| Enabler | Remember |
|---|---|
| 8.1 Survey | PESTLE, named watchers |
| 8.2 Assess | Certainty, timing, effect, value |
| 8.3 Review | Continually, with triggers |

**Flashcards**

| Front | Back |
|---|---|
| PESTLE? | Political, economic, social, technological, legal, environmental |
| Certain change? | Issue or change request |
| Possible change? | Risk with trigger |
| Benefits gone? | Review business case; stopping is an option |
| Agile response? | Reorder backlog; escalate if objectives change |

---

**You have finished all three domains.** The last vessel is in service. The crossing is still there, and so is the work of keeping it dependable.

<!-- nav -->
Previous: [Task 7: Support organizational change](07%20-%20Support%20organizational%20change.md) | [Contents](../README.md) | Next: [Chapter 1: Formulas](../6%20-%20TOOLKIT/01%20-%20Formulas.md)
<!-- /nav -->
