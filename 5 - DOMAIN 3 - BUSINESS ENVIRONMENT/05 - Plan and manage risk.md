![Task 5: Plan and manage risk](../assets/d3t05.svg)

# Plan and Manage Risk

**Domain III: Business Environment, Task 5** | Reading time: about 40 minutes, plus 35 minutes of practice

Every plan contains guesses. Risk management is the habit of finding the guesses that could hurt or help, deciding in advance what to do about them and watching. It does not remove uncertainty. It removes surprise where surprise was avoidable.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 23: Leo's workshop*
>
> Leo had wanted to run a workshop since his second week. He was given this one because after the transformer Nadia did not trust herself to hear everything.
>
> He brought forty cards, a timer and an agenda timed to the minute. By minute twelve the agenda was gone.
>
> Aled Price had not been on the invitation list and came anyway, with mud on his boots. The new ferries were quiet, he said, and everybody kept saying quiet. They were also heavier than the old ones, and at the low spring tides they passed over the outer beds with a metre and a half to spare, and their wash lifted the silt.
>
> "Has that been measured?" said Marek.
>
> "I'm measuring it now," said Aled. "With mussels."
>
> Marek opened his mouth, and Leo, to everyone's surprise including his own, asked him to write it on a card first and argue afterwards.
>
> At the end there were sixty-one cards. Three were about the battery cell supplier, whose parent company had just announced a "strategic review".

**Before you read on:** which of the cards are risks, which are issues and which are neither?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 5.1 | Identify risks | What could happen? |
| 5.2 | Analyze risks | How likely, how much? |
| 5.3 | Monitor and control risks | What has changed? |
| 5.4 | Develop a risk management plan | How will we manage risk? |
| 5.5 | Maintain a risk register | Is the record alive? |
| 5.6 | Execute the plan | Are responses happening? |
| 5.7 | Communicate the status of risk impact | Who needs to know? |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Plan the<br/>approach"] --> B["Identify"]
    B --> C["Analyze"]
    C --> D["Plan<br/>responses"]
    D --> E["Implement"]:::key
    E --> F["Monitor"]
    F --> B
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

---

### Core ideas

A **risk** is an uncertain event or condition that, if it occurs, has a positive or negative effect on objectives. Negative risks are **threats**; positive ones are **opportunities**.

| Term | Meaning |
|---|---|
| Individual risk | One event or condition |
| Overall risk | The effect of uncertainty on the project as a whole |
| Risk appetite | The amount of risk an organization is willing to take in pursuit of objectives |
| Risk tolerance | Acceptable variation |
| Risk threshold | The level at which action or escalation is required |
| Known unknown | Identified risk |
| Unknown unknown | Not identified |

Risk is one of the seven performance domains in the *PMBOK® Guide*, Eighth Edition.

---

### 5.4 The risk management plan

| Section | Content |
|---|---|
| Approach and method | How risk work is done |
| Roles | Who does what; risk owners |
| Categories | Often a risk breakdown structure |
| Probability and impact scales | Defined levels |
| Matrix and thresholds | What is high |
| Timing | Reviews |
| Reporting | Formats and audiences |
| Reserves | How set and used |

---

### 5.1 Identify risks

| Technique | Note |
|---|---|
| Brainstorming and workshops | Breadth |
| Interviews | Candour |
| Checklists and lessons learned | Past patterns |
| Assumption and constraint analysis | Each assumption may be wrong |
| SWOT | Strengths, weaknesses, opportunities, threats |
| Pre-mortem (Gary Klein) | Imagine failure and explain it |
| Delphi | Anonymous expert rounds |
| Prompt lists | PESTLE and similar |

Involve the team, stakeholders, suppliers and operations. Identification is continuous.

Write risks clearly: **cause, event, effect**. "Because the supplier relies on one factory, delivery may be delayed, which would push installation past the funded date."

---

### 5.2 Analyze risks

#### Qualitative analysis

Rate probability and impact to prioritize. Consider also urgency, proximity, detectability and manageability.

| Probability \ Impact | Low (1) | Medium (2) | High (3) |
|---|---|---|---|
| **High (3)** | 3 | 6 | 9 |
| **Medium (2)** | 2 | 4 | 6 |
| **Low (1)** | 1 | 2 | 3 |

Scores rank; they do not measure money. A rare catastrophe can deserve attention despite a modest score.

#### Quantitative analysis

Used for significant risks or large projects.

**Expected monetary value:** EMV = probability × impact. Threats negative, opportunities positive, when used in decisions about value.

**Decision tree.** A company may build (cost 100,000) with a 60% chance of returning 300,000 and 40% of returning 50,000, or buy (cost 60,000) for a certain 150,000.

| Option | Expected value |
|---|---|
| Build | 0.6 × 300,000 + 0.4 × 50,000 − 100,000 = **100,000** |
| Buy | 150,000 − 60,000 = **90,000** |

Build has the higher expected value, but a 40% chance of losing 50,000. Appetite decides.

**Monte Carlo simulation** shows the probability of outcomes. **Sensitivity analysis**, often shown as a **tornado diagram**, shows which uncertainties move the result most.

---

### Plan responses

| Threats | Meaning | Example |
|---|---|---|
| Escalate | Outside the project's authority | Pass to programme or organization |
| Avoid | Remove the threat | Change the plan |
| Transfer | Shift ownership to another | Insurance, fixed price |
| Mitigate | Reduce probability or impact | Extra testing |
| Accept | Acknowledge | With reserve (active) or without (passive) |

| Opportunities | Meaning | Example |
|---|---|---|
| Escalate | Outside authority | Pass upward |
| Exploit | Make sure it happens | Assign the best people |
| Share | Partner with someone better placed | Joint venture |
| Enhance | Raise probability or impact | Add resources |
| Accept | Take it if it comes | No action |

| Term | Meaning |
|---|---|
| Risk owner | Accountable for the risk and response |
| Trigger | Warning sign |
| Contingency plan | Used if the trigger occurs |
| Fallback plan | Used if the main response fails |
| Residual risk | Remains after response |
| Secondary risk | Created by the response |

---

### 5.6 Execute the responses

A response written down and not done is the commonest failure. Put response actions into the schedule, backlog and budget, with owners and dates.

### 5.3 and 5.5 Monitor, control and maintain the register

| Register field | Example |
|---|---|
| ID and description | Cause, event, effect |
| Probability, impact, score | 2, 3, 6 |
| Owner | Named |
| Response and actions | With dates |
| Trigger | Early sign |
| Status and trend | Rising |
| Residual and secondary | Noted |

Monitoring includes reassessment, checking triggers, **risk audits** of how well the process works, reserve analysis and closing risks whose window has passed.

**Risk burndown** shows total exposure falling, or not, over time.

---

### 5.7 Communicate risk

Report the few that matter, the trend, the actions and any decision needed. State impact in terms the reader cares about. A **risk report** summarizes overall exposure; the register holds the detail.

---

### Security and sustainability risks

The outline names examples such as poor IT security and sustainability risks.

| Kind | Examples | Responses |
|---|---|---|
| Security | Weak access control, unpatched systems, data loss | Security by design, testing, least privilege, incident plan |
| Sustainability | Resource scarcity, emissions rules, climate effects, social harm | Life-cycle review, supplier standards, resilient design |

### Risk in agile delivery

Risk is managed through short cycles: early work on uncertain items, a **risk-adjusted backlog**, **spikes**, reviews, and visible risks discussed at planning and retrospectives. A simple method for voting on risks in meetings is **ROAM**, used in SAFe: resolved, owned, accepted, mitigated.

---

### Risk in depth: thresholds and attitude

Agree what "high" means before scoring, or each person will score against a private scale.

| Rating | Probability | Schedule impact | Cost impact |
|---|---|---|---|
| Low | Under 20% | Under 1 week | Under 1% |
| Medium | 20–60% | 1–4 weeks | 1–5% |
| High | Over 60% | Over 4 weeks | Over 5% |

These bands are only an example. An organization with a low appetite will set lower thresholds for action.

### Overall project risk

A register of individual risks can look manageable while the project as a whole is fragile: a new technology, a new team, a fixed date and one supplier. Say so to the sponsor. Responses to **overall risk** are larger: reshape scope, phase the work, run a pilot, add reserve, or decide not to proceed.

### Probabilities and their limits

A simulation might show an 80% chance of finishing by 30 June. That means that, under its assumptions, two runs in ten finished later. It is not a promise, and it is only as good as the ranges and dependencies fed into it. Use it to compare options and to discuss how much confidence the organization wants to buy.

### Response selection

| Ask | Why |
|---|---|
| Does it cost less than the exposure it removes? | Proportion |
| Can it be done in time? | Feasibility |
| Does it create new risk? | Secondary effects |
| Who will do it? | Ownership |
| How will we know it worked? | Residual |

A response costing 50,000 to remove an EMV of 5,000 needs a reason other than arithmetic, such as safety or law.

---

### Second example: a portfolio of small risks

A firm is moving two hundred users to new laptops.

| Risk | Probability | Impact per case | Response |
|---|---|---|---|
| A needed old application will not run | 60% | High | Inventory and test before ordering |
| Delivery slips | 30% | Medium | Order in two batches |
| Users lose local files | 40% | Medium | Automatic backup before swap |
| Support desk overwhelmed | 70% | Medium | Waves of twenty, extra cover |
| Old devices mishandled | 10% | High | Certified disposal with records |

The list looks ordinary. Its value is in the column on the right: each line changed the plan. Inventory moved before the order. The rollout became waves. Backup became a gate. Disposal entered a contract.

**After wave one**, file loss did not occur and the support load was half the estimate. The team reduces the probability, enlarges the waves and records why. Monitoring should lower ratings as readily as raise them.

### Bias in risk work

| Bias | Effect | Counter |
|---|---|---|
| Recency | Last failure dominates | Use lists and history |
| Group agreement | Dissent disappears | Write first, discuss after |
| Authority | Senior view sets scores | Anonymous scoring |
| Optimism | Probabilities too low | Compare with past outcomes |

### Explain it in your own words

Explain the difference between mitigating and avoiding, what a risk owner does and why an accepted risk still needs a record.

---

### Reading exam questions on risk

**Check the tense.** "May", "could" and "might" mean a risk. "Has", "did" and "is" mean an issue.

**Check the stage.** Newly found risks are recorded and analyzed. Analyzed risks get owners and responses. Occurred risks get the planned response. Passed risks are closed.

**Match the strategy to the action.** Ask what the action does: removes the threat, moves it to another party, makes it smaller, or simply acknowledges it.

| Action in the scenario | Strategy |
|---|---|
| Drop the risky feature | Avoid |
| Buy a warranty or insurance | Transfer |
| Add a prototype | Mitigate |
| Set money aside and proceed | Accept, actively |
| Send to the organization's legal function | Escalate |

**Walk-through.** *A stakeholder raises a new risk in a meeting and asks what you will do.* Promise neither action nor dismissal. Record it, analyze it with the right people, assign an owner and report back.

**Walk-through.** *A response reduced the probability, but some exposure remains.* That is residual risk. Decide whether it is acceptable and keep watching.

---

### Keeping risk work proportionate

A two-week internal task needs a short conversation and three lines in a list. A safety system for a public service needs formal analysis, independent review and evidence. Match the effort to what is at stake, and say in the plan what level you have chosen and why, so that nobody mistakes lightness for neglect.

---

### Case walkthrough: the outdoor event

*A charity plans a fundraising walk.*

**Identify.** Heavy rain; permit delay; first-aid provider withdraws; sponsor offers matching funds if registrations exceed a figure.

**Analyze.** Rain: high probability, medium impact. Provider: low probability, very high impact. Matching: opportunity.

**Respond.** Rain: mitigate with a covered route section and cancellation insurance (transfer for cost). Provider: backup agreement. Matching: enhance with an early-registration campaign.

**Monitor.** Weather forecast trigger seven days out; registrations weekly.

### Commonly confused

| Pair | The difference |
|---|---|
| Mitigate and avoid | Reduce, against remove |
| Transfer and share | Shift a threat, against partner on an opportunity |
| Exploit and enhance | Make certain, against make likelier or bigger |
| Residual and secondary | Left over, against newly created |
| Contingency and fallback | When triggered, against when the response fails |
| Qualitative and quantitative | Ranking by scales, against numerical modelling |

### Worked scenarios

**Scenario A.** *A new risk is found.* Record it, analyze it, assign an owner and plan a response; do not jump straight to action without assessment unless it is urgent.

**Scenario B.** *A risk exceeds the project's authority.* Escalate, note it and stop tracking it as yours once accepted elsewhere.

**Scenario C.** *A response failed.* Use the fallback plan and reanalyze.

**Scenario D.** *Stakeholders say risk meetings waste time.* Make them shorter, focused on changes and actions.

---

### Judgement drills: risk

**The unowned risk.** "The team" owns it. Name one person.

**The optimist.** A lead refuses to record a risk because it "won't happen". Record it with their view and a probability; review later.

**The huge improbable.** Low score, catastrophic effect. Do not let the arithmetic bury it.

**The insured problem.** Insurance covers money, not delay or reputation. Plan for what remains.

**The welcome surprise.** An early delivery could be used. Treat it as an opportunity with an owner.

**The frozen register.** Nothing has changed since planning. Hold a short review.

**The fear of bad news.** People raise risks late. Thank the messenger and act.

**The accepted risk.** Acceptance should be a decision by someone with authority, recorded, not neglect.

---

### Extended example: a risk, end to end

A firm is moving its data centre over a weekend.

**Identify.** In a pre-mortem, an engineer says: "It's Monday and payroll does not run." Written: *because payroll depends on an undocumented link to an old server, it may fail after the move, delaying salaries.*

**Analyze.** Probability medium, impact very high, urgency high.

**Respond.** Owner: the applications lead. Mitigate: map dependencies with traffic monitoring for one full pay cycle. Avoid: move payroll the following month. Contingency: run payroll before the move weekend. Fallback: the old server stays powered and restorable for two weeks.

**Execute.** Monitoring finds two links, not one. They are documented and tested.

**Residual.** Unknown links used only at year end. Accept, with a check before December.

**Secondary.** Keeping the old server creates a security exposure; isolate it and set a removal date.

**Trigger.** A failed test payment on Sunday night starts the rollback.

**Communicate.** The sponsor sees the exposure fall from high to low, with the one remaining item and its date.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Identification | Planned workshops and ongoing | Every planning and review | Both |
| Response | In plan and schedule | Backlog items and spikes | Both |
| Reserve | Contingency amount | Capacity buffer | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| New risk | Record, analyze, then respond | Immediate spending |
| Risk occurred | Planned response | New brainstorming first |
| Insurance or fixed price | Transfer | Calling it avoidance |
| Changing the plan to remove threat | Avoid | Calling it mitigation |
| Beyond authority | Escalate | Keeping it quietly |

### Key terms

Threat, opportunity, appetite, threshold, risk register, risk owner, EMV, decision tree, Monte Carlo, trigger, residual, secondary.

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 23: Sixty-one cards*
>
> They sorted on the floor. Nineteen were issues already and went to the log. Six were wishes. The rest were risks, once Leo made each say *because*, *may* and *which would*.
>
> Aled's went in under his own wording, with Marek as owner, which was Marek's request. A survey across a spring tide confirmed some lifting of silt at full speed and almost none at seven knots. The timetable had ninety seconds to give. The ferries now slow over the outer beds at low springs, and Aled keeps the readings, because he was going to anyway.
>
> The cell supplier's review ended in a sale. The risk had a trigger, a second qualified supplier half-approved and a priced order ready, none of which was needed.
>
> "All that for nothing," said Dele.
>
> "It was for the other outcome," said Nadia.
>
> One card said the shore battery might earn money at night by supporting the grid. It was the only opportunity in the pile. Leo had written it.

**Check your answer.** Risks may still happen, issues already have and wishes, complaints and facts are neither until someone states what uncertain event would affect which objective.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Buying insurance against equipment damage is which response?

- A. Avoid
- B. Mitigate
- C. Exploit
- D. Transfer

**Question 2.** A team removes a risky new technology from the design altogether. This is:

- A. Accept
- B. Transfer
- C. Avoid
- D. Enhance

**Question 3.** A risk has probability 0.3 and impact 50,000. What is the EMV?

- A. 15,000
- B. 50,000 in total
- C. 35,000
- D. 1,500

**Question 4.** What is a secondary risk?

- A. The least important risk
- B. A risk that arises from implementing a response
- C. The amount left after response is done
- D. A risk owned by the sponsor

**Question 5.** To make certain an opportunity occurs, which strategy is used?

- A. Enhance it
- B. Share
- C. Accept
- D. Exploit

**Question 6 (graphic-based).**

| Option | Outcome A (probability, value) | Outcome B (probability, value) | Cost |
|---|---|---|---|
| X | 0.5, 200,000 | 0.5, 60,000 | 40,000 |
| Y | 0.8, 120,000 | 0.2, 100,000 | 20,000 |

Which has the higher expected net value?

- A. Y, 96,000
- B. They are equal
- C. X, 90,000
- D. X, 130,000

**Question 7.** Which is the best risk statement?

- A. "Weather"
- B. "Because installation is in winter, storms may halt crane work, delaying commissioning"
- C. "Things could go wrong" with the project at some point before it finishes
- D. "The project is late"

**Question 8.** A tornado diagram mainly shows:

- A. Which uncertainties have the greatest effect on the result
- B. The sequence of activities
- C. The organization chart of the team
- D. Team velocity

### Case set (questions 9–11)

*A retailer's new online shop launches before a sales season. One developer knows the payment integration. A partner offers joint promotion that could double traffic. Capacity testing has not been planned.*

**Question 9.** How should the single developer be treated?

- A. As certain to stay until closure since it was recorded in the baseline
- B. As a threat, with a response such as cross-training and documentation
- C. As an opportunity
- D. As irrelevant

**Question 10.** The joint promotion is best described as:

- A. An issue only and should be handled only once it affects the schedule
- B. A constraint
- C. An opportunity, which also creates a capacity risk to manage
- D. A defect

**Question 11.** What should be done about capacity?

- A. Hope traffic is low.
- B. Cancel the launch.
- C. Test after the season so that the whole period of use informs the result.
- D. Record the risk, plan load testing and a contingency, and assign an owner.

**Question 12. (Choose two.)** Which are strategies for opportunities?

- A. Exploit
- B. Avoid
- C. Transfer
- D. Enhance
- E. Mitigate

**Question 13.** A risk can only be addressed by the organization's treasury. What is the response?

- A. Ignore it.
- B. Escalate it to the appropriate owner.
- C. Mitigate it by the team alone alone.
- D. Close it as impossible.

**Question 14.** What is the main purpose of a risk audit?

- A. To punish risk owners
- B. To estimate costs of tasks
- C. To replace the register with a simpler one
- D. To evaluate how effective risk management and responses are

**Question 15 (matching).**

| Term | Meaning |
|---|---|
| 1. Risk appetite | P. Warning that a risk is about to occur |
| 2. Trigger | Q. Used if the planned response fails |
| 3. Fallback plan | R. What remains after response |
| 4. Residual risk | S. Willingness to take risk for objectives |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: D.** Insurance shifts the financial impact.

**2: C.** The threat is removed.

**3: A.** 0.3 × 50,000.

**4: B.** It is created by the response.

**5: D.** Exploit seeks certainty.

**6: A.** X: 100,000 + 30,000 − 40,000 = 90,000. Y: 96,000 + 20,000 − 20,000 = 96,000. Y is higher.

**7: B.** Cause, event and effect.

**8: A.** It ranks sensitivity.

**9: B.** A single point of failure.

**10: C.** Opportunities can bring threats with them.

**11: D.** Manage it actively.

**12: A and D.** The others address threats.

**13: B.** It is outside project authority.

**14: D.** It improves the process.

**15: 1-S, 2-P, 3-Q, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** identify continually, analyze enough to decide, give each risk an owner, do the responses and tell people what changed.

| Enabler | Remember |
|---|---|
| Plan | Scales, thresholds, roles |
| Identify | Cause, event, effect |
| Analyze | Qualitative first; quantify what matters |
| Respond | Threat and opportunity strategies |
| Monitor | Triggers, trends, reserves |
| Communicate | Few, trend, decision |

**Flashcards**

| Front | Back |
|---|---|
| Threat strategies? | Escalate, avoid, transfer, mitigate, accept |
| Opportunity strategies? | Escalate, exploit, share, enhance, accept |
| EMV? | Probability × impact |
| Secondary risk? | Created by a response |
| Pre-mortem? | Assume failure and explain why |

<!-- nav -->
Previous: [Task 4: Remove impediments and manage issues](04%20-%20Remove%20impediments%20and%20manage%20issues.md) | [Contents](../README.md) | Next: [Task 6: Continuous improvement](06%20-%20Continuous%20improvement.md)
<!-- /nav -->
