![Task 6: Plan and manage finance](../assets/d2t06.svg)

# Plan and Manage Finance

**Domain II: Process, Task 6** | Reading time: about 35 minutes, plus 30 minutes of practice

A project can be profitable on paper and still stop on a Friday because the money arrives the following month. Finance is about how much, when, from where, on what conditions and what you hold back for what you cannot foresee.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 14: The fourteenth of June*
>
> Dele drew one line on the whiteboard and it went below zero on the fourteenth of June.
>
> The grant paid in arrears. The yard was paid on milestones, and the second milestone, keel and frames, was large. The grant claim for it could be filed only after the work was certified, and was paid ninety days later.
>
> "We're not short," said Dele. "We're early."
>
> Three other things had happened that week. The currency in which the battery supplier invoiced had moved seven percent. The Northbank piles had needed to go deeper than the survey promised, and two hundred and forty thousand had gone into the mud. And a board member had asked why the contingency was not simply "the money left over", and whether some of it might fund a new roof for the ticket hall.
>
> Nadia looked at the line, then at the date. It was four months away, which felt like a long time until she counted the meetings.

**Before you read on:** what is the difference between being over budget and being out of cash?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 6.1 | Analyze project financial needs | How much, and when? |
| 6.2 | Quantify risk and contingency financial allocations | What do we hold back? |
| 6.3 | Plan spend tracking throughout the life cycle | How will we watch it? |
| 6.4 | Plan financial reporting | Who needs which figures? |
| 6.5 | Anticipate future finance challenges | What is coming? |
| 6.6 | Monitor financial variations and work with governance | What do we do when it moves? |
| 6.7 | Manage financial reserves | Who may use what, and when? |

---

### 6.1 Analyze financial needs

#### Cost types

| Type | Meaning | Example |
|---|---|---|
| Direct | Traceable to the project | Team time, materials |
| Indirect | Shared overheads | Building services |
| Fixed | Unchanged by volume | Site rent |
| Variable | Changes with volume | Cable per metre |
| Capital (CAPEX) | Creates an asset | New equipment |
| Operating (OPEX) | Running cost | Licences, support |

**Life-cycle cost** includes acquisition, operation, maintenance and disposal. A cheaper build can be a dearer asset.

#### Estimate ranges

| Estimate | Typical range often cited in study materials | When |
|---|---|---|
| Rough order of magnitude | −25% to +75% | Initiation |
| Budget estimate | −10% to +25% | Planning |
| Definitive | −5% to +10% | Detailed planning |

#### From estimates to budget

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart TB
    A["Activity estimates"] --> B["Work package estimates"]
    B --> C["plus contingency reserve"]
    C --> D["<b>Cost baseline</b>"]:::key
    D --> E["plus management reserve"]
    E --> F["<b>Project budget</b>"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

The cost baseline is time-phased; plotted cumulatively it forms an **S-curve**.

**Funding limit reconciliation** compares planned spending with the funds available in each period and reschedules work or seeks funding where they clash.

**Cash flow** is the timing of money in and out. A project can be within budget and unable to pay.

| Month | Out | In | Cumulative |
|---|---|---|---|
| 1 | 100 | 150 | 50 |
| 2 | 120 | 0 | −70 |
| 3 | 80 | 150 | 0 |

Month 2 needs bridging even though the total balances.

---

### 6.2 Quantify risk and contingency

| | Contingency reserve | Management reserve |
|---|---|---|
| Covers | Identified risks ("known unknowns") | Unforeseen work within scope ("unknown unknowns") |
| In cost baseline? | Yes | No |
| In project budget? | Yes | Yes |
| Usually controlled by | Project manager, within rules | Management |

**Expected monetary value (EMV)** = probability × impact.

| Risk | Probability | Impact | EMV |
|---|---|---|---|
| Ground conditions | 30% | 200,000 | 60,000 |
| Currency movement | 40% | 100,000 | 40,000 |
| Early permit (opportunity) | 20% | −50,000 | −10,000 |
| **Total** | | | **90,000** |

90,000 is a defensible contingency for these three. No single risk will cost exactly its EMV; the figure works across many.

Other methods: a percentage of estimate (simple, weak justification), ranges from three-point estimates, and simulation such as **Monte Carlo**, which shows the probability of staying within a figure.

---

### 6.3 and 6.4 Plan tracking and reporting

Decide what is tracked, how often, against which baseline, and who sees it.

| Term | Meaning |
|---|---|
| Committed | Ordered or contracted, not yet paid |
| Accrued | Work done, invoice not yet paid |
| Actual cost | Cost incurred |
| Forecast | Expected final cost |

Watching only payments makes a project look cheap until the invoices arrive.

#### Earned value essentials

| Term | Meaning |
|---|---|
| PV | Budgeted value of work planned to date |
| EV | Budgeted value of work actually done |
| AC | Actual cost of work done |
| BAC | Total budget at completion |

| Formula | Good when |
|---|---|
| CV = EV − AC | Positive |
| SV = EV − PV | Positive |
| CPI = EV / AC | Above 1 |
| SPI = EV / PV | Above 1 |

**Worked example.** BAC 500,000. Planned by now 40% (PV 200,000). Done 35% (EV 175,000). Spent 210,000. CV = −35,000; SV = −25,000; CPI = 0.83; SPI = 0.88. Over cost and behind schedule.

Task 9 covers forecasting in detail.

Reporting matches the reader: sponsor, finance department, funder and auditors often need different periods and categories. Funders may require evidence for each claim.

---

### 6.5 Anticipate future challenges

| Challenge | Early action |
|---|---|
| Inflation and price rises | Index clauses, early orders |
| Currency movement | Contract currency, hedging through finance |
| Funding cycles | Align milestones; secure carry-over |
| Payment timing | Cash-flow forecast, bridging |
| Funder conditions | Track eligibility and deadlines |
| Operating costs after handover | Agree the budget owner now |

---

### 6.6 Monitor variations and work with governance

1. Measure against the baseline.
2. Find the cause: price, quantity, timing or scope.
3. Forecast the effect on the final cost.
4. Act within your authority.
5. Report and escalate when **thresholds** are crossed.
6. Use change control for baseline changes.

| Variance cause | Typical response |
|---|---|
| Timing only | Reforecast cash flow |
| One-off event that was a known risk | Draw contingency |
| Persistent inefficiency | Fix the process; revise forecast |
| Added scope | Change request with funding |

---

### 6.7 Manage reserves

- Contingency is used for the risks it covers, with a record of each draw
- Release it when a risk passes, under the organization's rules
- Management reserve needs management approval; when used for new work it usually enters the baseline through change control
- Reserves are not spare money for extras

A **burn-down of reserve** against remaining risk shows whether the buffer is still enough.

| | Start | Now |
|---|---|---|
| Contingency | 400 | 150 |
| Open risk exposure (EMV) | 390 | 260 |

Less is left than the open exposure: act now.

---

### Finance in adaptive work

Stable teams have a predictable cost per iteration: five people at a known rate, plus tools. The budget is often fixed and scope flexes. Funding may be released in increments, each dependent on demonstrated value. **Cost per increment** and forecast releases replace detailed cost baselines, though organizations may still require them.

### The cost management plan

| Question | Example answer |
|---|---|
| Units and precision | Thousands of euros |
| Level of control | Control account |
| Thresholds | Explain at 5%, escalate at 10% |
| Measurement rules | 50/50 for short packages, milestones for long |
| Reporting | Monthly, five working days after period end |
| Reserve rules | Who approves each draw |

### Estimating cost well

| Include | Often forgotten |
|---|---|
| Labour at loaded rates | Onboarding and handover time |
| Materials and equipment | Delivery, storage, waste |
| Services and licences | Renewals during the project |
| Travel and facilities | Test environments |
| Quality | Rework allowance |
| Risk | Response actions themselves |

A **loaded rate** includes employment costs and overheads as the organization defines them.

### A budget built step by step

| Line | Amount |
|---|---|
| Work package estimates | 800,000 |
| Contingency reserve | 70,000 |
| **Cost baseline** | **870,000** |
| Management reserve | 40,000 |
| **Project budget** | **910,000** |

Earned value is measured against the cost baseline, so BAC here is 870,000. An exam question may offer 910,000 as a distractor.

### Accruals in practice

A supplier completes 60,000 of work in March and invoices in April. Payments for March show nothing; actual cost for earned value should include the 60,000. Otherwise March looks excellent and April terrible. Agree with finance how work done but not invoiced is recorded.

### Depreciation and accounting words

You may meet these terms. **Depreciation** spreads the cost of an asset over its useful life. **Straight-line** depreciation charges the same amount each year. An asset of 50,000 with no residual value over five years is charged 10,000 a year. It is an accounting treatment, not a cash payment.

### Funder conditions

Grants and external funding often carry conditions.

| Condition | What to do |
|---|---|
| Eligible costs only | Code spending correctly from day one |
| Deadlines for spending | Plan backwards from them |
| Evidence for claims | File it as work happens |
| Change approval | Ask before altering scope |
| Publicity and reporting | Add to the communications plan |

Breaking a condition can mean repaying money already spent. Treat it as compliance, and the risk as real.

### Telling finance news

| Situation | Message |
|---|---|
| Timing difference | "The total is unchanged; payment moves to April. Cash is covered." |
| Risk drawn | "The ground risk occurred. We used 40,000; 30,000 remains against 45,000 exposure." |
| Forecast overrun | "Forecast is 6% over. Cause, options and the decision needed follow." |

State the cause, the effect, the confidence and the decision. A number without these invites guesses.

### Ethics with money

Do not move costs between codes or periods to hide performance, split purchases to avoid approval limits or commit funds without authority. If asked to, decline and use the organization's reporting route.

---

### Finance in depth: following one amount through the project

Take 50,000 for equipment. At planning it is an **estimate**, part of a work package and the cost baseline. When the order is placed it becomes a **commitment**. When the equipment arrives it is **accrued**. When the invoice is paid it is **cash out**. When the asset enters use it may be **capitalised** and depreciated. One amount appears in five forms on five dates, and reports that mix them will disagree.

### Funding arrangements

| Arrangement | Feature | Project effect |
|---|---|---|
| Full approval upfront | Stable | Change control guards it |
| Stage-gate release | Money per phase | Evidence needed at each gate |
| Annual allocation | May not carry over | Timing risk |
| Incremental or per increment | Funds follow value | Can stop early |
| Grant in arrears | Spend first, claim later | Cash bridge needed |
| Customer milestone payments | Income follows delivery | Delay hits cash |

### Forecasting cash simply

List expected payments by month and expected receipts by month, then carry the balance forward. Update as dates move. A one-month slip in a single milestone can move a large sum across a period end, so the cash forecast must be tied to the schedule.

| Month | Receipts | Payments | Balance |
|---|---|---|---|
| Opening | | | 100 |
| April | 0 | 180 | −80 |
| May | 150 | 40 | 30 |

April is the problem, although May ends positive.

### Comparing options over a life

| | Machine A | Machine B |
|---|---|---|
| Purchase | 40,000 | 60,000 |
| Running cost a year | 12,000 | 6,000 |
| Life | 5 years | 5 years |
| Total, undiscounted | 100,000 | 90,000 |

B costs more today and less in all. Discounting would narrow the gap, because B's savings arrive later; at high interest rates the answer could change.

### When the money is cut

A funder reduces the budget by 15%. Do not spread the cut evenly across every line, which tends to leave everything underpowered. Revisit priorities with the product owner and sponsor, identify what can be removed or deferred with the least loss of value, keep essential quality and compliance, re-estimate and submit the revised baseline through change control.

### Reserve drawdown rules

| Rule | Reason |
|---|---|
| Each draw names the risk | Traceability |
| Balance reported with open exposure | Shows adequacy |
| Release when the risk window closes | Money returns to the organization |
| No silent transfers between reserves and lines | Honest performance data |

### Working with finance colleagues

Meet them early. Learn the coding, approval limits, period-end dates and what counts as capital. Share the schedule. They often know about timing and rules that the project plan has never heard of.

---

### Judgement drills: finance

**The year-end spend.** Funds will lapse next week and someone suggests paying for work not yet done. Paying or recording work that has not happened misstates the accounts. Ask finance what is legitimately possible, such as carry-over approval or bringing real deliveries forward.

**The invoice surprise.** A large invoice appears for work nobody forecast. Verify that the work was authorized and done, correct the accrual process and update the forecast. Then find out how it escaped.

**The hidden overrun.** A lead proposes booking hours to another project "for now". Refuse. It distorts two sets of figures and may be misconduct.

**The currency gain.** Exchange movement leaves money unspent. It is not automatically free to use. Report it and follow the organization's rules.

**The optimistic recovery.** The forecast is kept at budget because the team "will catch up", although cost performance has been poor for five months. Base the forecast on evidence. If recovery actions exist, state them and what they are expected to save.

**The missing operating budget.** The product is nearly ready and no one has budgeted its hosting. Raise it now with the operational owner and sponsor. A benefit cannot appear from a system nobody can afford to run.

**The threshold.** A variance is just under the reporting limit and rising. Mention it. A threshold sets when you must escalate, not when you may first be honest.

**The approval split.** Someone divides a purchase into two so that each falls under an approval limit. This circumvents control. Submit it as one.

---

### Extended example: a budget from the bottom up

A small organization plans a nine-month move to a new customer system.

| Item | Amount |
|---|---|
| Internal team time | 120,000 |
| Implementation partner | 90,000 |
| Licences during the project | 18,000 |
| Data cleaning | 22,000 |
| Training | 15,000 |
| **Estimates** | **265,000** |

Risks with figures: data quality worse than sampled (40% × 30,000 = 12,000), partner consultant replaced (20% × 15,000 = 3,000), parallel running extended (30% × 20,000 = 6,000). Contingency: **21,000**. Cost baseline: **286,000**. Management reserve set by the organization at 5% of the baseline: 14,300. Budget: **300,300**.

**Phase it.** Spending is light in months one to three and heavy in months five to seven, when the partner and data work overlap. The finance year ends after month six, so finance confirms that unspent approval carries forward.

**Track.** At month five, PV is 160,000, EV 145,000 and AC 158,000. CPI is 0.92 and SPI 0.91. The cause is data cleaning.

**Respond.** The data risk has occurred: draw from contingency and record it. Forecast the effect on the total, BAC / CPI = 286,000 / 0.918, about 311,600, if the same performance continued. But the cleaning problem is confined to one data set, so a bottom-up estimate of the remaining work is more honest than the ratio. It gives 298,000: above the baseline, within the budget. Report both figures and why you chose one.

---

### Case walkthrough: the sports hall

*A school builds a hall funded 60% by a donor in two instalments and 40% from reserves. The roof supplier wants payment in advance.*

**Needs.** Time-phased estimate and life-cycle cost, including heating.

**Cash flow.** The advance falls before the second instalment. Options: negotiate staged payments, ask the donor to bring the date forward, or borrow from reserves with approval.

**Risk.** EMV for ground, price and weather gives the contingency.

**Track.** Commitments, actuals and forecast monthly; donor evidence filed as work happens.

**Vary.** Steel rises 8%. Forecast the effect, draw contingency only if the risk was identified, and tell the governors because a threshold is crossed.

### Commonly confused

| Pair | The difference |
|---|---|
| Cost baseline and budget | Excludes management reserve, against includes it |
| Contingency and management reserve | Known risks, against unforeseen work |
| Budget and cash flow | How much, against when |
| Committed and actual | Promised, against incurred |
| EV and AC | Value of work done, against what it cost |

### Worked scenarios

**Scenario A.** *A manager suggests using contingency for an attractive extra.* Decline: reserve is for identified risks. The extra needs its own change request.

**Scenario B.** *An identified risk occurs.* Carry out the response, draw contingency, record it and report.

**Scenario C.** *An unforeseen event within scope exceeds contingency.* Request management reserve through the agreed process.

**Scenario D.** *The forecast shows an overrun beyond tolerance.* Tell the sponsor early with cause and options; do not wait for it to happen.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Budget | Baseline by phase | Fixed per period or team | Both |
| Control | Variance and EVM | Burn rate and value delivered | EVM for fixed parts, burn rate for adaptive |
| Funding | Approved upfront or by gate | Incremental | Mixed |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Identified risk occurs | Contingency | Management reserve |
| Surprise within scope | Management reserve with approval | Cutting quality |
| Spending clashes with funding | Reschedule or arrange funding | Ignoring cash timing |
| Overrun forecast | Early, factual escalation with options | Hiding it in other lines |
| New scope | Change request with funding | Using reserves |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 14: Early*
>
> Four months turned out to be enough for two of the three answers.
>
> The yard agreed to split the milestone, keel first and frames after, for no charge except a faster payment term. The grant office, asked in writing, allowed a claim on certified materials. The line still dipped in June, but only by an amount the Authority's finance committee could approve without meeting twice.
>
> The piles came out of contingency. "Ground conditions" had been on the register, with a figure, since month three. Nadia recorded the draw and the new balance, and then, because the balance was now less than the open risks, said so in the same report.
>
> Dele moved the next battery payments into the supplier's currency as they fell due, with the Authority's bank.
>
> The ticket hall roof was discussed. Nadia said that the contingency was not left over, it was spoken for, and that a roof could have a business case like anything else.
>
> The board member said it leaked. Nadia agreed that it did.

**Check your answer.** Over budget means the total will exceed what was approved. Out of cash means money is not there when a bill falls due.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** The project budget consists of:

- A. The cost baseline only and nothing more
- B. Contingency only
- C. The cost baseline plus management reserve
- D. Actual cost plus forecast

**Question 2.** A risk has a 25% probability and a cost impact of 80,000. What is its EMV?

- A. 80,000 in total
- B. 20,000
- C. 60,000
- D. 25,000

**Question 3.** PV = 400, EV = 360, AC = 450. Which is correct?

- A. Under budget, ahead of schedule
- B. Under budget, behind schedule
- C. Over budget, ahead of schedule
- D. Over budget, behind schedule

**Question 4.** An identified risk in the register occurs. Which funds are normally used?

- A. Contingency reserve
- B. Management reserve
- C. Another project's budget
- D. The sponsor's personal approval of new funding is always required

**Question 5.** Planned spending in March exceeds the funding released for March, though the annual total is sufficient. What is needed?

- A. Nothing, since the total balances
- B. Cancel the project
- C. Reconcile with funding limits by rescheduling or arranging timing
- D. Delete the March costs from reports until the budget recovers

**Question 6 (graphic-based).**

| Month | 1 | 2 | 3 |
|---|---|---|---|
| Money in | 200 | 0 | 100 |
| Money out | 120 | 130 | 90 |

In which month does the cumulative position first become negative?

- A. Month 1
- B. Month 3
- C. It never does
- D. Month 2

**Question 7.** Which estimate is **most** likely at initiation?

- A. Rough order of magnitude
- B. Definitive
- C. Bottom-up to the last activity
- D. Actual cost

**Question 8.** CPI is 0.80. What does it mean?

- A. Work is 80% complete.
- B. Each unit of money spent is earning 0.80 units of budgeted work.
- C. The project is 20% ahead.
- D. 80% of the budget remains and is therefore available.

### Case set (questions 9–11)

*A health service is building a records system funded in yearly allocations that cannot be carried over. A main milestone falls two weeks after year end. Contingency is 300,000; open risks now have an EMV of 340,000.*

**Question 9.** What is the main concern about the milestone?

- A. Funds for it may fall in the wrong financial year.
- B. It is too early.
- C. It has no technical content that stakeholders care about.
- D. Contingency is too large.

**Question 10.** What should the project manager do about it?

- A. Record the work as done before it is so that the report shows progress.
- B. Work early with finance and the sponsor on timing and allocation options.
- C. Wait until year end.
- D. Pay the supplier from personal funds.

**Question 11.** What should be said about the reserve?

- A. Nothing, since it has not been exceeded and the forecast may yet improve before the date.
- B. Raise it to 340,000 without approval.
- C. Report that exposure exceeds what remains, with response options.
- D. Remove risks until the numbers match.

**Question 12. (Choose two.)** Which are true of management reserve?

- A. It is part of the cost baseline.
- B. It covers unforeseen work within scope.
- C. It funds any attractive new feature.
- D. Its use usually requires management approval.
- E. It equals the sum of all EMVs.

**Question 13.** An organization compares a cheaper machine with high running costs and a dearer one with low running costs. What should it use?

- A. Purchase price only
- B. Sunk cost
- C. The supplier's preference
- D. Life-cycle cost

**Question 14.** A sponsor wants contingency removed to make the business case look better. What is the **best** response?

- A. Remove it quietly and hide it in estimates so that the baseline stays unchanged.
- B. Agree without comment.
- C. Explain the identified risks it covers and the consequences of removing it.
- D. Refuse to submit the case.

**Question 15 (matching).**

| Term | Meaning |
|---|---|
| 1. Committed cost | P. Time-phased approved spending |
| 2. Cost baseline | Q. Ordered but not yet paid |
| 3. S-curve | R. Recurring running cost |
| 4. OPEX | S. Cumulative cost over time |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** Baseline plus management reserve.

**2: B.** 0.25 × 80,000.

**3: D.** EV is below both AC and PV.

**4: A.** It was set for identified risks.

**5: C.** Timing matters as much as totals.

**6: D.** The cumulative position is +80 after month 1 and −50 after month 2.

**7: A.** Little detail gives a wide range.

**8: B.** CPI measures cost efficiency.

**9: A.** Non-carry-over funds make timing critical.

**10: B.** Early, honest planning with those who control funds.

**11: C.** Exposure above reserve needs a decision.

**12: B and D.** It sits outside the baseline.

**13: D.** Compare the whole life.

**14: C.** Make the trade-off visible.

**15: 1-Q, 2-P, 3-S, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** estimate over the whole life, phase it against real funding, reserve for risk openly, and watch commitments as closely as payments.

| Enabler | Remember |
|---|---|
| 6.1 Needs | Cost types; cash flow |
| 6.2 Reserves | EMV; two kinds |
| 6.3 and 6.4 Track, report | Committed, actual, forecast; EVM |
| 6.5 Anticipate | Inflation, currency, cycles |
| 6.6 Variations | Cause, forecast, thresholds |
| 6.7 Manage | Record every draw |

**Flashcards**

| Front | Back |
|---|---|
| Cost baseline? | Estimates plus contingency, time-phased |
| Budget? | Baseline plus management reserve |
| EMV? | Probability × impact |
| CPI? | EV / AC |
| Within budget yet unable to pay? | A cash-flow problem |

<!-- nav -->
Previous: [Task 5: Plan and manage procurement](05%20-%20Plan%20and%20manage%20procurement.md) | [Contents](../README.md) | Next: [Task 7: Plan and optimize quality of products and deliverables](07%20-%20Plan%20and%20optimize%20quality%20of%20products%20and%20deliverables.md)
<!-- /nav -->
