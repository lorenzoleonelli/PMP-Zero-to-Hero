![Task 6: Manage stakeholder expectations](../assets/d1t06.svg)

# Manage Stakeholder Expectations

**Domain I: People, Task 6** | Reading time: about 35 minutes, plus 30 minutes of practice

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

### Mapping what customers count on

A simple register keeps customer expectations visible.

| Customer | Expectation | Source | Testable form | Status | Owner |
|---|---|---|---|---|---|
| Clinic patients | Book without phoning | Project announcement | Online booking completed in under three minutes | On track | Product owner |
| Reception staff | No double entry | Workshop | Booking appears in the clinic system within one minute | At risk | Integration lead |
| Finance | Lower missed appointments | Business case | Missed rate below 6% within six months | Not yet measurable | Operations manager |
| Regulator | Records protected | Law | Passes privacy assessment before launch | On track | Security lead |

The "source" column matters. It shows which expectations arose outside the requirements, and therefore which ones are most likely to be forgotten.

### Outcomes and benefits continue after delivery

A project can meet every acceptance criterion and the customer still not gain the expected benefit. A **benefits realization** view states each benefit, how it is measured, the baseline, the target, when it should appear and who owns it after closure.

| Benefit | Baseline | Target | When | Owner |
|---|---|---|---|---|
| Fewer missed appointments | 11% | 6% | Six months after launch | Operations manager |
| Less telephone time | 30 hours a week | 12 hours | Three months after launch | Reception lead |

Measure the **baseline before you change anything**. Without it, no one can prove improvement, and expectations are judged by memory.

### Recovering a disappointed customer

1. **Listen without defending.** Let the customer finish.
2. **Acknowledge the effect** on them. Acknowledging is not admitting fault you have not established.
3. **Establish facts.** What was promised, by whom, and what happened.
4. **Offer a path**, with dates you can keep.
5. **Keep every commitment** in the recovery, however small.
6. **Fix the cause**, so that it does not recur.

**Worked example.** A client says, "You promised the report would include regional totals." The written requirement does not mention them. Saying so first will win the argument and lose the client. Acknowledge that they expected totals, check how the expectation arose, show what the current report does, estimate the addition and take it through change control with a clear view of cost and time.

### Influencing expectations honestly

| Practice | Effect |
|---|---|
| State limits early | Fewer surprises |
| Show work often | Corrections while cheap |
| Give ranges for forecasts | Realistic planning by the customer |
| Separate "now", "next" and "later" | A visible future without false dates |
| Confirm understanding in writing | A shared record |

The phrase "under-promise and over-deliver" is popular, but deliberately understating what you can do is another form of inaccuracy. Customers make plans from your statements. Aim to be right, and say how sure you are.

### Contracts and service expectations

With external customers, the contract sets the floor. Expectations usually sit above it. Know both: what you are obliged to deliver, and what the customer believes they are buying. When they differ, raise it. A project that is contractually correct and commercially disastrous has not succeeded.

Under agreements that fix price but not detailed scope, expectations need constant management through the backlog: what is in, what is out, and what trading one item for another means.

### Reading satisfaction data with care

| Trap | Why it misleads | Better |
|---|---|---|
| Few responses | Extremes answer most | Report the response rate |
| One score | Hides causes | Add an open question |
| Survey after success only | Flatters | Sample at difficult moments too |
| Averages | Hide groups | Segment |
| Chasing the number | Staff ask for high scores | Focus on the reasons |

### Saying "not yet" in agile delivery

The ordered backlog is a powerful expectation tool. A customer can see that their request is recorded, where it sits and what is ahead of it. Only the product owner orders the backlog, after listening to stakeholders. A visible item near the bottom is an honest answer: recorded, not promised.

---

### Case walkthrough: the parking permit service

*A council replaces paper parking permits with an online service. The published promise is "a permit in one day". The finance team expects fewer enquiries. The contact centre was not consulted. Four weeks after launch, permits take three days, enquiries are up and elderly residents report difficulty.*

**Identify the customers.** External: residents, including those with limited digital skills, and local businesses. Internal: the contact centre, enforcement officers and finance.

**Locate the gaps.**

| Observation | Gap |
|---|---|
| Three days against a promise of one | Delivery or process falls short of the promise |
| Proof of address is checked by hand | Specification missed a real step |
| Contact centre unprepared | Internal customer never identified |
| Residents struggling | Customer needs misunderstood |

**Gather facts before acting.** Measure where the three days go. Suppose two of them are waiting in a manual verification queue. Listen to calls and watch three residents attempt an application.

**Respond.** Tell the sponsor the facts and options: add temporary staff to verification, automate address checks, keep an assisted route by telephone or in person, and correct the published timing until performance supports it. Recommend the combination and state what each costs.

**Close the loop.** Publish the revised timing, call back residents whose permits are late and give the contact centre a weekly known-issues note. Track processing time, enquiry volume and effort score for eight weeks.

The wrong moves are to defend the system because it passed testing, or to add new features while the basic promise is broken.

### Key terms

| Term | Meaning |
|---|---|
| Internal customer | A recipient of the result inside the organization |
| Acceptance criteria | Conditions an item must meet to be accepted |
| Traceability matrix | Links requirements to source, delivery and test |
| Service level agreement | Agreed service standard and how it is measured |
| Baseline measure | Performance recorded before a change |
| Benefits realization | Checking that expected benefits actually appear |
| Gold plating | Adding what was not requested |

---

### Commonly confused

| Pair | The difference |
|---|---|
| Verification and validation | Built to specification, against meets the customer's need |
| Output and benefit | What is delivered, against the improvement it produces |
| Commitment and forecast | A promise, against a current estimate |
| Scope creep and gold plating | Uncontrolled additions usually driven by requests, against extras the team adds on its own |
| Satisfaction and adoption | What people say they feel, against what they actually use |

### Explain it in your own words

**Why can every test pass and the customer still be unhappy?** Tests check the specification. If the specification missed a need, or a promise went beyond it, passing proves the wrong thing.

**Why measure before the change?** Without a baseline there is no evidence of improvement, and each stakeholder judges from memory.

**Why tell customers early when the fix is not ready?** They have plans of their own. Early notice lets them adapt and shows that your statements can be trusted.

**Who decides whether an unmet expectation becomes new work?** The product owner for backlog items, or the change authority for baselined scope, informed by the sponsor where value or cost is significant.

---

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
- C. Lower the requirement in the document without comment so it passes.
- D. Tell customers the launch is cancelled.

**Question 2.** From 100 responses, 50 score 9 or 10, 30 score 7 or 8 and 20 score 0 to 6. What is the Net Promoter Score?

- A. 50 channels
- B. 80
- C. 20
- D. 30

**Question 3.** A system passes every acceptance test, but the support department says it cannot maintain it. Which statement is most accurate?

- A. Support is not a customer because it does not pay.
- B. The complaint should be rejected since tests passed immediately.
- C. An internal customer's expectations were not identified or addressed.
- D. The product owner should be replaced.

**Question 4.** A developer proposes adding an unrequested dashboard "to surprise the client". What should the project manager do?

- A. Approve it if the developer has spare time in the sprint.
- B. Redirect it to the product owner or change process to assess value.
- C. Add it and bill the client later.
- D. Ask the team never to suggest ideas.

**Question 5.** A project has both a fixed regulatory deadline and agile feature releases. A customer treats every forecast date as a promise. What should the project manager do?

- A. Stop sharing any dates.
- B. Convert every forecast into a fixed commitment.
- C. Clearly distinguish commitments from forecasts and update forecasts regularly.
- D. Give only optimistic dates so that nobody is later disappointed.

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
- D. Branch staff specified the wrong product, so they should pay.

**Question 8.** What is the **best** course?

- A. Remove the identity check.
- B. Launch and handle complaints as they come so that the date is kept and real issues show.
- C. Delay indefinitely without explanation so that the team is not blamed for any problems that appear.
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

**Question 11.** A team wants to show that a new process halved handling time, but nobody measured the old process. What was missing?

- A. A final survey
- B. A baseline measurement taken before the change
- C. A bigger sample after launch taken
- D. A new contract with the same terms

**Question 12.** A client is angry about a feature they believed was included. It is not in the written requirements. What should the project manager do **first**?

- A. Show them the signed document.
- B. Build the feature immediately at no charge to keep them satisfied.
- C. Refer the matter to the legal department.
- D. Listen, acknowledge the expectation and establish how it arose.

**Question 13.** A customer asks for a low-priority item to be promised for the next release. Which response is **most** appropriate?

- A. Show where it sits in the backlog and explain that the product owner orders work by value.
- B. Promise it to keep goodwill now and work out how to deliver it at a later date.
- C. Remove it from the backlog.
- D. Ask a developer to do it privately.

**Question 14.** A delivery satisfies the contract, but the customer's main business goal is not being met. What should the project manager do?

- A. Close the project, since obligations are met.
- B. Add features freely until the customer is happy so that nothing is refused.
- C. Raise the gap with the sponsor and customer and explore options.
- D. Blame the customer's requirements.

**Question 15. (Choose two.)** A satisfaction score of 4.6 out of 5 comes from 9 replies out of 600 users. What should the project manager do?

- A. Report it as proof of success.
- B. State the response rate and treat the result with caution.
- C. Stop collecting feedback.
- D. Gather other evidence, such as usage data and interviews.
- E. Remove the low scores.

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

**11: B.** Improvement needs a starting point.

**12: D.** Understand before defending or conceding.

**13: A.** It is honest and respects the product owner's accountability.

**14: C.** Success is value, and the gap needs a decision by the right people.

**15: B and D.** A tiny, self-selected sample proves little.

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
Previous: [Task 5: Align stakeholder expectations](05%20-%20Align%20stakeholder%20expectations.md) | [Contents](../README.md) | Next: [Task 7: Help ensure knowledge transfer](07%20-%20Help%20ensure%20knowledge%20transfer.md)
<!-- /nav -->
