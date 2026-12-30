![Chapter 1: Formulas](../assets/pt01.svg)

# Formulas

**Toolkit, Chapter 1** | Reading time: about 20 minutes

The exam asks for interpretation more often than for calculation. Still, a formula you can use without effort frees your attention for the situation. For each one below, learn what it means before you learn its letters.

---

## Earned value

| Term | Meaning |
|---|---|
| PV, planned value | Budgeted value of the work scheduled by now |
| EV, earned value | Budgeted value of the work actually done |
| AC, actual cost | What the done work has cost |
| BAC, budget at completion | The total approved budget for the work |

| Measure | Formula | Reading |
|---|---|---|
| Cost variance | CV = EV − AC | Negative is over cost |
| Schedule variance | SV = EV − PV | Negative is behind |
| Cost performance index | CPI = EV / AC | Below 1 is over cost |
| Schedule performance index | SPI = EV / PV | Below 1 is behind |
| Estimate at completion | See below | Expected total cost |
| Estimate to complete | ETC = EAC − AC | Still to spend |
| Variance at completion | VAC = BAC − EAC | Negative is overrun |
| To-complete index | TCPI = (BAC − EV) / (BAC − AC) | Efficiency now needed |

**Memory aid:** EV comes first in every variance and index.

| Which EAC? | Formula |
|---|---|
| Current cost performance continues | BAC / CPI |
| Past variance was a one-off | AC + (BAC − EV) |
| Cost and schedule performance both matter | AC + (BAC − EV) / (CPI × SPI) |
| The original estimate is no longer valid | AC + new bottom-up ETC |

**Worked example.** BAC 200,000. Half the work was planned by now, 40% is done and 90,000 is spent. PV = 100,000. EV = 80,000. CV = −10,000. SV = −20,000. CPI = 0.89. SPI = 0.80. EAC, if cost performance continues, is 200,000 / (80/90) = 225,000. ETC = 135,000. VAC = −25,000. TCPI = 120,000 / 110,000 = 1.09.

## Estimating

| Method | Formula |
|---|---|
| Triangular | (O + M + P) / 3 |
| Beta (PERT) | (O + 4M + P) / 6 |
| Beta standard deviation | (P − O) / 6 |

O = 6, M = 9, P = 24: triangular 13, beta 11, standard deviation 3.

In a normal distribution about 68% of results fall within one standard deviation of the mean, 95% within two and 99.7% within three. Project estimates are only approximately normal.

## Schedule

| Measure | Formula |
|---|---|
| Early finish | ES + duration |
| Late start | LF − duration |
| Total float | LS − ES, or LF − EF |
| Free float | Earliest ES of successors − EF |
| Crash cost per day | (Crash cost − normal cost) / (normal days − crash days) |

Forward pass: take the **largest** early finish of the predecessors. Backward pass: take the **smallest** late start of the successors.

## Agile and flow

| Measure | Formula |
|---|---|
| Iterations remaining | Points remaining / average velocity |
| Little's Law | Cycle time = work in progress / throughput |
| Capacity | People × available days, less other duties |
| WSJF | Cost of delay / job size |

240 points at a velocity of 32 is 7.5, so plan for 8 iterations, better stated as a range.

## Value and finance

| Measure | Formula or rule |
|---|---|
| Present value | Future value / (1 + rate) to the power of years |
| Net present value | Sum of present values − investment; higher is better |
| Internal rate of return | The rate at which NPV is zero; higher is better |
| Benefit-cost ratio | Benefits / costs; above 1 |
| Payback | Time until cumulative cash returns the investment; shorter |
| Return on investment | (Gain − cost) / cost |

## Risk

| Measure | Formula |
|---|---|
| Expected monetary value | Probability × impact |
| Risk score | Probability rating × impact rating |

For a decision tree, weight each outcome by its probability, add them and subtract the cost of the choice.

## Procurement

| Measure | Formula |
|---|---|
| Incentive fee | Target fee + seller's share × (target cost − actual cost) |
| Price | Actual cost + fee |
| Point of total assumption | (Ceiling − target price) / buyer's share + target cost |
| Make-or-buy break-even | Fixed cost difference / variable cost difference |

Incentive contracts may set minimum and maximum fees. Apply them after the calculation.

## Cost types and reserves

| Total | Made of |
|---|---|
| Cost baseline | Estimates plus contingency reserve |
| Budget | Cost baseline plus management reserve |

## Communication channels

Channels = n(n − 1) / 2. Going from 8 people to 12 takes channels from 28 to 66: 38 more.

## Five checks before you answer a calculation

1. What is asked: a variance, an index, a total or a remainder?
2. Are the figures cumulative or for one period?
3. Which assumption about the future is stated?
4. Does the sign make sense with the story?
5. Is one of the options the number you get by using AC where PV belongs?

<!-- nav -->
Previous: [Task 8: Evaluate external business environment changes](../5%20-%20DOMAIN%203%20-%20BUSINESS%20ENVIRONMENT/08%20-%20Evaluate%20external%20business%20environment%20changes.md) | [Contents](../README.md) | Next: [Chapter 2: Artifacts and documents](02%20-%20Artifacts%20and%20documents.md)
<!-- /nav -->
