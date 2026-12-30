![Task 6: Manage stakeholder expectations](../assets/d1t06.svg)

# Manage Stakeholder Expectations

**Domain I: People, Task 6** | Reading time: about 25 minutes, plus 20 minutes of practice

Aligning expectations happens in a room. Keeping them aligned happens over months, while reality moves. This task is about customers, inside and outside your organization: what they expect, whether the outcomes still match, and what you do when they do not.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 6: Eight minutes*
>
> The published promise was a ferry every twenty minutes at peak. It was on the posters, in the grant application and, in large type, on the app's launch page.
>
> Marek's charging calculation arrived on a Tuesday. With the batteries as now sized and the winter current on the Northbank side, a safe turnaround needed charging time that the twenty-minute cycle did not have. The real figure at peak in January was closer to twenty-eight.
>
> "In summer it's fine," said Marek.
>
> "People commute in January," said Tom.
>
> There were options. Bigger batteries, at a price Dele described with a single syllable. A fourth vessel, which was not serious. Or a timetable that nobody had yet been told about.
>
> Ruth's instinct was immediate. "We say nothing until we've solved it."
>
> Nadia had agreed with sentences like that before, on software projects, and remembered how each one had ended. The first trial vessel was eleven months away. The night-shift bakery workers who used the first boat had just started planning childcare around the poster.

**Before you read on:** who are the customers here, and what have they actually been promised?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 6.1 | Identify internal and external customer expectations | What does each customer count on? |
| 6.2 | Align and maintain outcomes to those expectations | Does what we are building still match? |
| 6.3 | Monitor satisfaction and expectations and respond as needed | How do we know, and what do we do? |

---

### 6.1 Identify internal and external customer expectations

| | Internal customers | External customers |
|---|---|---|
| Who | Departments and people in your organization who receive or use the result | People or organizations outside it who buy, use or depend on it |
| Examples | Operations, support, finance, sales | Clients, passengers, patients, the public |
| Often expect | A supportable handover, no extra workload, accurate data | Reliability, the promised features, the promised date, fair price |

Internal customers are easy to forget because nobody invoices them. A support team that receives an undocumented system is an unhappy customer.

#### Sources of expectations

- Contracts, service level agreements and the business case
- Marketing material, public statements and sales conversations
- Past experience of similar products
- What competitors or predecessors do
- Informal remarks by leaders

The last four are not in your requirements. They still count.

#### Where gaps open

A. Parasuraman, Valarie Zeithaml and Leonard Berry described service quality as a set of gaps. Simplified for projects:

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart TB
    A["What the customer expects"] -. "gap 1: we misunderstood" .-> B["What we think they expect"]
    B -. "gap 2: wrong specification" .-> C["What we specify"]
    C -. "gap 3: delivery falls short" .-> D["What we deliver"]
    D -. "gap 4: we promised otherwise" .-> E["What we told them"]
    A --- F["What they experience<br/>compared with expectation"]:::key
    D --- F
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Each gap needs a different fix. Better engineering will not close a gap made by an optimistic poster.

---

### 6.2 Align and maintain outcomes to expectations

#### Make expectations testable

| Vague | Testable |
|---|---|
| "Fast" | "95% of searches return within two seconds" |
| "Easy to use" | "A new user completes a booking without help in under three minutes" |
| "Reliable" | "99.5% of scheduled departures operate" |

Use **acceptance criteria**, **definition of done**, **service levels** and **traceability**. A **requirements traceability matrix** links each requirement to its source, design, test and status, so you can see what is at risk when something changes.

#### Keep checking the match

- Demonstrate increments or prototypes early
- Invite customers to trials before final acceptance
- Review assumptions behind public promises
- Assess every approved change for its effect on what customers were told

#### When the outcome can no longer match

This is where leadership shows.

1. **Confirm the facts** and how certain they are.
2. **Analyze options**: scope, schedule, cost, quality, phasing.
3. **Tell the sponsor early**, with a recommendation.
4. **Decide** with the right authority.
5. **Tell customers** what changes, why, what stays and what you will do.
6. **Follow up** on each commitment.

Delay rarely improves bad news. It removes the customer's chance to adapt and costs you their trust when they find out.

#### Saying no well

- Acknowledge the need
- Give the real reason
- Offer an alternative or a later route
- Avoid "maybe" when you mean no

**Gold plating**, adding features nobody asked for in the hope of delighting, is not managing expectations. It consumes budget, adds risk and teaches customers to expect unfunded extras.

---

### 6.3 Monitor satisfaction and respond

Do not wait for complaints. Many dissatisfied people simply stop using the product.

| Measure | How it works | Good for |
|---|---|---|
| Customer satisfaction score (CSAT) | Rating of a specific experience | Feedback on a release or service |
| Net Promoter Score (NPS), from Fred Reichheld | "How likely are you to recommend us?" 0–10. Percentage of 9–10 minus percentage of 0–6 | Loyalty trend |
| Customer effort score | How hard it was to get something done | Friction in processes |
| Usage analytics | What people actually do | Adoption |
| Complaints and support tickets | Volume, themes, resolution time | Early warnings |
| Reviews, interviews, observation | Reasons behind numbers | Deciding what to change |

**NPS example:** of 200 responses, 90 score 9–10, 70 score 7–8 and 40 score 0–6. NPS = 45% − 20% = **25**.

#### Respond in a loop

| Step | Action |
|---|---|
| Listen | Collect at agreed points |
| Understand | Look for themes and causes |
| Decide | Prioritize through backlog or change control |
| Act | Fix, explain or schedule |
| Close the loop | Tell people what you did with their feedback |

A trend matters more than one reading. Compare groups: an average can hide one that is badly served.

---

### Service levels and support

When the result is a service, expectations continue after delivery. A **service level agreement** states what level is promised, how it is measured and what happens when it is missed.

| Item | Example |
|---|---|
| Availability | 99.5% of scheduled hours |
| Response time | Critical incidents acknowledged within 30 minutes |
| Resolution time | Critical incidents resolved within four hours |
| Measurement | Monthly, from the incident system |

Availability is easy to misread: 99.5% of a 720-hour month still allows 3.6 hours of downtime. Make sure customers understand what the number permits.

### Signs that expectations are drifting

- Questions that assume a feature you never planned
- Public statements that round a forecast into a promise
- Acceptance meetings that turn into design meetings
- Support requests during trials about "missing" functions

Act on these early. Drift is cheap to correct in month three and expensive at acceptance.

### Worked scenarios

**Scenario A.** *A client accepts each iteration politely but usage data shows little use.* Observe users and ask what blocks them. Polite acceptance is not evidence of value.

**Scenario B.** *A sales colleague keeps promising dates to win clients.* Speak with them, explain the difference between forecast and commitment, and agree how dates are approved before they are offered.

**Scenario C.** *A customer demands an extra report free of charge because "it is small".* Understand the need, check the contract and assess impact. Small unmanaged additions accumulate into scope creep.

**Scenario D.** *Feedback is collected every month and nobody responds to it.* Close the loop: publish what was heard, what will change and what will not, with reasons.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Main alignment tool | Requirements, acceptance criteria, traceability | Ordered backlog, reviews, forecasts | Shared roadmap |
| Customer sees results | At milestones and acceptance | Every iteration | Mixed rhythm |
| Communicating the future | Baseline schedule | Forecast ranges, updated often | State which dates are commitments and which are forecasts |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A promised result cannot be met | Analyzing impact and telling the sponsor and customer early with options | Hiding it until solved |
| Satisfaction falls after a release | Finding the cause with customers | Adding features at random |
| A customer asks for more | Understanding the need, then using the change process | Gold plating or instant agreement |
| "It meets the specification" yet users are unhappy | Revisiting needs and validating | Closing the matter |
| The team wants to add an impressive extra | Checking value with the product owner or change process | Adding it as a surprise |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 6: Say it first*
>
> "If we stay quiet," Nadia told Ruth, "the first person to announce the timetable will be someone with a stopwatch on trial day."
>
> "And if we announce a failure?"
>
> "Then announce a timetable."
>
> She brought three options on one page: larger batteries, fully priced; twenty-eight minutes all winter; or a second charging connector on the Northbank berth, which cut the winter peak to twenty-two minutes for a sum that hurt but did not break anything. She recommended the third, and said plainly that it still missed the poster by two minutes.
>
> The steering board approved it. Ruth then did something Nadia had not expected. She said she would tell Northbank herself.
>
> At the town hall a woman in a bakery fleece asked whether the 05:40 would still be the 05:40. It would. She sat down, visibly uninterested in the rest.
>
> That was the thing about customers, Leo said on the walk back. "She didn't care about the frequency at all. She cared about one boat."
>
> Priya added a question to the app's feedback form: *Which crossing can you not miss?* Four hundred people answered it in a week. The answers clustered around five departures, and Tom built the winter timetable outward from them.

**Check your answer.** The customers were passengers and Northbank, plus the operators who had to run the promise. The poster was a promise, whatever the project plan said.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Testing shows a promised performance level cannot be reached with the current design. Launch is four months away. What should the project manager do **first**?

- A. Wait until a fix is found before telling anyone.
- B. Confirm the facts, analyze options and inform the sponsor.
- C. Lower the requirement in the document without comment.
- D. Tell customers the launch is cancelled.

**Question 2.** From 100 responses, 50 score 9 or 10, 30 score 7 or 8 and 20 score 0 to 6. What is the Net Promoter Score?

- A. 50
- B. 80
- C. 20
- D. 30

**Question 3.** A system passes every acceptance test, but the support department says it cannot maintain it. Which statement is most accurate?

- A. Support is not a customer because it does not pay.
- B. The complaint should be rejected since tests passed.
- C. An internal customer's expectations were not identified or addressed.
- D. The product owner should be replaced.

**Question 4.** A developer proposes adding an unrequested dashboard "to surprise the client". What should the project manager do?

- A. Approve it if the developer has spare time.
- B. Redirect it to the product owner or change process to assess value.
- C. Add it and bill the client later.
- D. Ask the team never to suggest ideas.

**Question 5.** A project has both a fixed regulatory deadline and agile feature releases. A customer treats every forecast date as a promise. What should the project manager do?

- A. Stop sharing any dates.
- B. Convert every forecast into a fixed commitment.
- C. Clearly distinguish commitments from forecasts and update forecasts regularly.
- D. Give only optimistic dates.

**Question 6 (graphic-based).**

| Release | 1 | 2 | 3 |
|---|---|---|---|
| Satisfaction, office users | 4.2 | 4.3 | 4.4 |
| Satisfaction, field users | 4.0 | 3.1 | 2.4 |
| Overall average | 4.1 | 3.9 | 3.8 |

(Scale 1–5.) What should the project manager conclude?

- A. Field users are increasingly badly served and need investigation.
- B. Satisfaction is stable enough to ignore.
- C. Office users should receive fewer features.
- D. The survey should be discontinued.

### Case set (questions 7–9)

*A bank is launching a new mobile app. Marketing has advertised "open an account in three minutes". Trials show a typical time of nine minutes, mostly because of an identity check required by law. The branch staff, who will help customers who get stuck, have not been involved.*

**Question 7.** Which gap is most evident?

- A. The team delivered less than specified.
- B. What was communicated to customers does not match what can be delivered.
- C. The regulator misunderstood the bank.
- D. Branch staff specified the wrong product.

**Question 8.** What is the **best** course?

- A. Remove the identity check.
- B. Launch and handle complaints as they come.
- C. Delay indefinitely without explanation.
- D. Present facts and options to the sponsor and marketing, improve the flow where allowed and correct the claim before launch.

**Question 9. (Choose two.)** What should be done about branch staff?

- A. Identify their expectations as internal customers.
- B. Tell them after launch to avoid early concern.
- C. Involve them in trials and prepare them to support customers.
- D. Ask them to tell customers the app takes three minutes.
- E. Exclude them because they did not fund the app.

**Question 10 (matching).**

| Question | Measure |
|---|---|
| 1. Would you recommend us? | P. Customer effort score |
| 2. How hard was it to do that? | Q. Usage analytics |
| 3. How satisfied were you with this visit? | R. Net Promoter Score |
| 4. Which screens do people actually use? | S. Customer satisfaction score |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Facts, options and early escalation. A removes time to react, C is concealment and D is a decision nobody has analyzed.

**2: D.** 50% promoters minus 20% detractors is 30.

**3: C.** Support is an internal customer whose needs, such as maintainability, should have been captured.

**4: B.** Value and priority go through the proper route. Unrequested work is gold plating.

**5: C.** Honesty about certainty keeps expectations realistic.

**6: A.** The average hides a sharp fall in one group.

**7: B.** The advertised claim is the source of the gap.

**8: D.** The legal check stays. Improve what you can and correct the promise.

**9: A and C.** Identify their needs and prepare them.

**10: 1-R, 2-P, 3-S, 4-Q.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** know what every customer counts on, keep the outcome and the promise matched, measure how it feels to them, and give bad news early with options.

| Enabler | Remember |
|---|---|
| 6.1 Identify | Internal and external; promises made outside the plan |
| 6.2 Maintain | Testable criteria; traceability; early trials |
| 6.3 Monitor | Several measures; segments and trends; close the loop |

**Flashcards**

| Front | Back |
|---|---|
| NPS formula? | % scoring 9–10 minus % scoring 0–6 |
| Gold plating? | Adding unrequested features |
| Internal customer example? | Support or operations receiving the result |
| First move when a promise is at risk? | Confirm facts and options, inform the sponsor early |
| Why check segments? | Averages can hide a badly served group |

<!-- nav -->
Previous: [Task 5: Align stakeholder expectations](Task5_%20Align%20stakeholder%20expectations.md) | [Contents](../README.md) | Next: [Task 7: Help ensure knowledge transfer](Task7_%20Help%20ensure%20knowledge%20transfer.md)
<!-- /nav -->
