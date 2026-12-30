![Task 4: Remove impediments and manage issues](../assets/d3t04.svg)

# Remove Impediments and Manage Issues

**Domain III: Business Environment, Task 4** | Reading time: about 35 minutes, plus 30 minutes of practice

A risk is something that might happen. An issue has happened. An impediment is whatever stops the team moving. Much of a project manager's real value is measured by how long things stay stuck.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 22: Fourteen months*
>
> The letter from the network operator used the word *unfortunately* twice.
>
> The substation that was to feed the second Northbank charging connector needed a new transformer. Delivery and installation: fourteen months. The connector itself would arrive in five.
>
> It had been on the risk register since the second month, scored medium, with the response *monitor*. Somebody, and Nadia had a sinking idea who, had monitored it by not receiving bad news.
>
> Without the second connector, three vessels could not run the promised winter timetable. Two could, just.
>
> Leo's impediment board, which he had started with pride, held eleven sticky notes. One was about a broken kettle. One said *test data*, and had been there for three weeks, and a developer had been writing it by hand. One now said *no electricity*.
>
> "Which do we do first?" said Leo.
>
> "Not alphabetically," said Priya.

**Before you read on:** what changes the moment a risk becomes an issue?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 4.1 | Evaluate the impact of impediments | What is it costing? |
| 4.2 | Prioritize and highlight impediments | Which first, and who needs to see it? |
| 4.3 | Determine and apply an intervention strategy | How do we remove or reduce it? |
| 4.4 | Reassess continually | Is it really gone? |
| 4.5 | Recognize when a risk becomes an issue | Has it happened? |
| 4.6 | Collaborate with stakeholders on resolution | Who can help solve it? |

---

### The vocabulary

| Term | Meaning | Where recorded |
|---|---|---|
| Risk | Uncertain event or condition that would affect objectives | Risk register |
| Issue | A current condition or event affecting the project | Issue log |
| Impediment or blocker | Anything preventing the team from progressing | Impediment board |
| Constraint | A known limit | Plan |
| Assumption | Believed true, unproven | Assumption log |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Risk<br/>may happen"] -->|trigger occurs| B["Issue<br/>has happened"]:::key
    B --> C["Resolve"]
    C --> D["Residual and<br/>new risks"]
    D --> A
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

---

### 4.5 Recognize when a risk becomes an issue

When a risk occurs: record it as an issue, carry out the **contingency plan** if one exists, use contingency reserve if set for it, tell those affected and look for **secondary risks**. A **trigger** or early warning sign, defined in advance, tells you it is time. A risk that is now certain to occur and needs action today should be managed as an issue.

---

### 4.1 Evaluate impact

| Question | Why |
|---|---|
| Who and what is blocked? | Size of effect |
| Is it on the critical path or sprint goal? | Urgency |
| What does each day cost? | Cost of delay |
| Will it get worse? | Time sensitivity |
| Who can remove it? | Route |
| Safety or compliance effect? | Priority override |

---

### 4.2 Prioritize and highlight

| | Low urgency | High urgency |
|---|---|---|
| **High impact** | Plan removal, assign owner | Act now; escalate if beyond you |
| **Low impact** | Fix when convenient | Quick fix or delegate |

Make impediments visible: an impediment board or issue log with owner, age and next action. **Age** matters: an old blocker is a sign of a missing owner.

| Issue log field | Example |
|---|---|
| Description | No test data for payment flows |
| Impact | Two stories cannot be tested |
| Priority | High |
| Owner | Named person |
| Action and due date | Request masked data by Tuesday |
| Status | Waiting on security approval |

---

### 4.3 Choose an intervention

| Strategy | When |
|---|---|
| Remove | The cause can be eliminated |
| Work around | Progress another way while removal continues |
| Reduce | Lessen the impact |
| Swarm | Several people attack it together |
| Negotiate | Another party controls it |
| Escalate | Beyond your authority or influence |
| Accept and replan | Cannot be changed |

**Root cause analysis** stops the same blocker returning.

In agile teams the **Scrum Master** helps remove impediments and the team removes what it can itself. In the exam, the project manager or Scrum Master **facilitates**: they do not wait to be told, and they do not take every technical problem from the team.

---

### 4.6 Collaborate with stakeholders

| Step | Action |
|---|---|
| Identify who is affected and who can help | They often differ |
| Share facts | Same picture for all |
| Generate options together | More ideas, more commitment |
| Agree owner and date | Accountability |
| Follow up | Until confirmed closed |

Problem-solving sequence: define, find causes, generate options, choose, act, verify.

---

### 4.4 Reassess continually

- Review open items at the daily meeting or weekly review
- Confirm with the affected person that the blocker is truly gone
- Watch for workarounds becoming permanent
- Look for patterns across items
- Retire entries with a note of the outcome

---

### Conflict and people impediments

Some impediments are human: unclear priorities, a slow approval, a dispute, fear. Treat them with the same care: find the interest behind the behaviour, talk privately where appropriate and remove the structural cause. **Psychological safety**, described by Amy Edmondson, lets people report blockers early without fear of looking weak.

---

### Impediments in depth: looking underneath

The stated blocker is often a symptom.

| Stated | Underneath |
|---|---|
| "Waiting for review" | Only one person can review |
| "Unclear requirement" | Product owner unavailable |
| "Environment down" | No owner for the environment |
| "Waiting for approval" | Threshold set too low |
| "Too many meetings" | Decisions have no forum |

Ask what would have to be true for this never to happen again, and decide whether that is worth the effort.

### Escalating an impediment

Before you escalate, try what is within your reach and record it. When you do escalate, ask for something specific: a decision, a resource, a phone call to a named person, by a date. "We need help" leaves the reader to design the solution. "Please ask the head of security to approve the masked extract by Thursday" can be done in five minutes.

### Measures of flow

| Measure | Use |
|---|---|
| Age of open blockers | Are things stuck? |
| Time to remove | Is help effective? |
| Blocked time as share of cycle time | Size of the problem |
| Repeat blockers | Are causes fixed? |

Use them to improve the system, never to shame the person who raised a blocker.

### When an issue cannot be solved

Sometimes a problem cannot be removed. Then the honest work is to replan: change sequence, scope or date, record the decision and its owner, and tell those affected what will now happen. Carrying an unsolvable issue as "open" for months, while the plan pretends it will close, is the worst option.

---

### Second example: a team that cannot finish anything

A team has twelve items in progress and has completed none in two weeks.

**Look before pushing.** The board shows eight items waiting in review. Two senior people may review, and both are on support duty.

**Name the impediment.** It is not "slow developers". It is a review bottleneck created by an approval rule and a support rota.

**Intervene now.** Stop starting new work. The team agrees a limit of four items in review and helps clear it first.

**Intervene structurally.** Ask the engineering manager to allow trained peers to review low-risk changes, and separate support duty from reviewers' days.

**Negotiate.** The manager worries about quality. Propose a four-week trial with escaped defects measured.

**Reassess.** Cycle time falls from nine days to four; defects unchanged. The rule is adopted.

### Problem solving together

A simple structure keeps a difficult session useful: agree the problem statement, gather facts, list causes without debating them, choose the likely ones, generate options, pick with stated criteria and name an owner and a check date. Keep the people who do the work in the room.

### Explain it in your own words

Explain how a risk, an issue and an impediment differ, what you do when an unidentified problem appears and how you know a blocker is truly gone.

---

### Reading exam questions on issues and impediments

**Has it happened?** If yes, it is an issue: registers of probability are behind you.

**Was it foreseen?** If yes, look for the planned response. If no, look for assessment and a workaround.

**Whose is it?** Within the team's reach, help them act. Outside it, contact the owner. Beyond their cooperation, escalate.

**Walk-through.** *A team member reports that a needed server will be unavailable for a week, starting today.* First understand the effect on current work, then act: an alternative environment, resequencing, a call to the owner. Waiting for the next steering meeting fails on urgency. Telling the member to solve it alone fails on support.

**Walk-through.** *The same integration fault has been patched four times.* Another patch is the tempting answer. The better one is to analyze the root cause with the people involved and give the fix an owner.

**Walk-through.** *A stakeholder is angry about an issue and demands daily calls.* Agree a communication rhythm that fits the severity, give facts and next actions and keep the team working. Refusing contact and promising what you cannot are both poor.

---

### Removing impediments as a leader

A team judges a leader partly by what happens after it reports a problem. If nothing happens, reports stop and the problems remain. So close the loop every time, even when the answer is "I could not move it": say what you tried, what you learned and what happens next.

It also helps to separate three kinds of blocker. **Ones the team can remove** need permission and a little time. **Ones you can remove** need your calls, your relationships and your patience. **Ones the organization must remove** need evidence gathered over weeks: how often, how long, at what cost. A single anecdote rarely changes a policy. Ten dated entries often do.

### Preventing the next one

Look ahead at the coming two or three iterations or phases and ask what each item needs before it can start: decisions, access, data, people, environments, approvals. Anything with a long lead time gets an action now. Teams that do this have fewer blockers to celebrate removing, which is the better outcome.

| Coming work | Needs | Lead time | Action now |
|---|---|---|---|
| Payment testing | Masked test data | 2 weeks | Request this week |
| Site installation | Access permit | 4 weeks | Apply today |
| Pilot | Trained users | 3 weeks | Book sessions |

### Protecting focus

Interruptions are impediments that do not announce themselves. If half the team's capacity goes to unplanned support, show it, and agree with stakeholders how support is to be handled: a rota, a triage owner or an explicit allowance in capacity. Planning as though the interruptions did not exist guarantees missed commitments.

---

### Case walkthrough: the delayed access

*A new developer cannot work for a week because access requests take days.*

**Impact.** A week lost, and every future joiner. **Priority.** High. **Now.** Ask the security lead for a temporary, limited account through the approved process. **Cause.** Requests are raised only on the first day. **Fix.** Raise them when the offer is accepted, with a standard access profile. **Verify.** The next joiner works on day one.

### Commonly confused

| Pair | The difference |
|---|---|
| Risk and issue | Future and uncertain, against present |
| Issue and change request | A problem, against a proposal to alter; an issue may lead to one |
| Workaround and contingency plan | Unplanned response, against planned response |
| Escalating and delegating | Sending up for authority, against assigning down |
| Removing and tracking | Acting, against listing |

### Worked scenarios

**Scenario A.** *An unidentified problem occurs.* There is no plan: respond with a **workaround**, log it as an issue and record any related risks.

**Scenario B.** *A blocker sits with another department that does not respond.* Contact its manager with facts and dates; escalate through governance if needed.

**Scenario C.** *The team complains about many interruptions.* Gather data, agree a support rota or protected time with stakeholders.

**Scenario D.** *A developer struggles alone for days.* Encourage early raising of blockers; pair or swarm.

---

### Judgement drills: impediments

**The quiet blocker.** Someone says at every daily meeting "still on it". Ask privately what is in the way.

**The hero fix.** A lead solves every blocker personally. Help the team learn, and keep your time for what only you can move.

**The meeting overload.** The team loses half its week to meetings. Treat it as an impediment: cancel, shorten or delegate with stakeholders.

**The slow approval.** Approvals take ten days. Show the cost, propose limits or a standing slot.

**The broken tool.** A shared environment fails repeatedly. Stop applying restarts alone; find the cause and owner.

**The permanent workaround.** A manual step introduced "for a week" is three months old. Put removal in the backlog with its cost.

**The disputed priority.** Two stakeholders each call theirs urgent. Get the product owner or sponsor to decide openly.

**The bad news.** An issue threatens the milestone. Tell the sponsor now, with options, not after you have failed to fix it.

---

### Extended example: an issue worked to the end

A clinic opening is eight weeks away. The medical gas inspector cancels: they are unavailable for six weeks.

**Record.** Issue: inspection cannot occur as planned. Impact: opening delayed about five weeks, as two weeks of fit-out follow inspection.

**Priority.** High: critical path, fixed patient bookings.

**Who is involved.** Inspection body, gas installer, clinic manager, booking team, sponsor.

**Options.** Another accredited inspector; ask to join a cancellation list; resequence fit-out so that work not dependent on the gas system proceeds; open without the affected room; move the date.

**Act.** The installer knows a second accredited inspector with a date in three weeks, at extra cost within tolerance. Fit-out of non-dependent areas moves forward. The booking team holds two weeks of appointments for the affected room.

**Communicate.** The sponsor receives the facts and actions the same day.

**Reassess.** The new inspector finds a defect. A secondary issue: rectification takes four days. The held appointments absorb it.

**Close and learn.** Book statutory inspections when the installation contract is signed, with a named backup.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Record | Issue log | Impediment board | Linked |
| Rhythm | Status meetings and as needed | Daily | Both |
| Who removes | Owner, PM, escalation | Team, Scrum Master, PM | As fits |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A risk has occurred | Executing the planned response | Re-analyzing from scratch |
| Unplanned problem | Workaround, log it | Ignoring until the meeting |
| Team blocked | Facilitating removal now | Waiting for the retrospective |
| Outside your authority | Escalating with options | Struggling silently |
| Recurring blocker | Root cause | Repeated patching |

### Key terms

Issue, impediment, trigger, contingency plan, workaround, secondary risk, escalation, swarm, root cause.

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 22: A very large battery on a small slip*
>
> It was Nadia who had written *monitor*. She said so at the board before anyone had to find out, and said what she should have written: a named person, a question to the operator every quarter and a date.
>
> Pryce knew the operator's regional director, and got them a meeting in a week that would have taken Nadia two months. The transformer could not be hurried. It could be preceded.
>
> Marek's proposal was a shore battery at Northbank, filled slowly from the existing supply, emptied quickly into a ferry. Dele priced it against running two boats for nine months and losing part of the grant. It went through change control in a fortnight. The mayor's office gave up a corner of its own car park.
>
> Leo's board got two new columns: *owner* and *how old*. The test data note went that afternoon, after a phone call that could have been made three weeks earlier. The kettle stayed broken until Sam brought one in.

**Check your answer.** It stops being a matter of probability. Someone must act now, with an owner, a date and the reserve or plan set aside for it.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A supplier's strike, listed as a risk, has started. What should the project manager do **first**?

- A. Recalculate the probability of failure.
- B. Record it as an issue and carry out the planned response.
- C. Delete it from all records once it has closed.
- D. Wait until the next phase.

**Question 2.** A problem that was never identified occurs. What is the immediate response called?

- A. Preventive action
- B. Risk acceptance
- C. Workaround
- D. Rebaselining

**Question 3.** In Scrum, who helps the team remove impediments beyond its own reach?

- A. Scrum Master
- B. The most junior developer
- C. The customer's auditor
- D. Nobody

**Question 4.** Where is a current problem tracked?

- A. Stakeholder register
- B. Scope statement
- C. Procurement plan
- D. Issue log

**Question 5.** A blocker is owned by another department that has not replied. What is **best**?

- A. Do their work secretly until they recover so that nobody notices the gap.
- B. Contact them with impact and dates, and escalate through the agreed path if needed.
- C. Drop the deliverable.
- D. Complain publicly.

**Question 6 (graphic-based).**

| Impediment | Blocks critical work? | Days open |
|---|---|---|
| Printer fault | No | 12 |
| Missing licence | Yes | 2 |
| Slow laptop | No | 5 |
| Room booking | No | 1 |

Which should be addressed first?

- A. Printer fault
- B. Slow laptop
- C. Missing licence
- D. Room booking

**Question 7.** A workaround has been in place for months and costs hours weekly. What should happen?

- A. Keep it as it solved the problem and leave the records unchanged.
- B. Hide its cost.
- C. Remove it from the log.
- D. Prioritize a permanent solution based on its cost.

**Question 8.** A team member raises blockers late. What helps **most**?

- A. A climate where raising problems early is safe and followed by help
- B. Penalizing late reports
- C. Ending daily coordination
- D. Assigning all blockers to the newest member so that they learn the organization

### Case set (questions 9–11)

*A data migration is blocked: the source system owner refuses extract access, citing security. The go-live date is five weeks away.*

**Question 9.** What should the project manager do **first**?

- A. Copy the data without permission.
- B. Cancel the migration.
- C. Meet the owner to understand the concern and needs on both sides.
- D. Report the owner to the board without speaking to them.

**Question 10.** Which solution is most likely to serve both interests?

- A. Sharing an administrator password across the team
- B. An agreed, secured extract with masked or limited data and security approval
- C. Ignoring security
- D. Typing the data by hand without checks to save time

**Question 11.** Agreement cannot be reached and the date is threatened. What next?

- A. Escalate with the facts, impact and options.
- B. Proceed regardless.
- C. Say nothing until go-live.
- D. Remove the risk from the register and note it at closure.

**Question 12. (Choose two.)** What should an issue log entry include?

- A. Owner
- B. The team's holiday photos
- C. Due date or next action
- D. The project logo
- E. Competitor salaries

**Question 13.** After an issue is resolved, what is important?

- A. Forget it.
- B. Delete the entry.
- C. Blame the cause publicly so that others are more careful.
- D. Confirm the effect is gone, record the outcome and capture the lesson.

**Question 14.** A response to one issue creates a new possible problem. This is a:

- A. Primary issue only
- B. Baseline
- C. Secondary risk
- D. Milestone

**Question 15 (matching).**

| Situation | Term |
|---|---|
| 1. Sign that a risk is about to occur | P. Swarm |
| 2. Several people attack one blocker | Q. Trigger |
| 3. Planned response when a risk occurs | R. Residual risk |
| 4. Risk remaining after a response | S. Contingency plan |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** The risk is now an issue.

**2: C.** An unplanned response.

**3: A.** It is part of the role.

**4: D.** Issues go in the issue log.

**5: B.** Direct contact first, then the agreed path.

**6: C.** Impact on critical work outweighs age.

**7: D.** Workarounds should not become invisible costs.

**8: A.** Safety and help bring early reports.

**9: C.** Understand the interest.

**10: B.** It meets need and protects data.

**11: A.** A decision is needed from authority.

**12: A and C.** Accountability and action.

**13: D.** Verify and learn.

**14: C.** A risk arising from a response.

**15: 1-Q, 2-P, 3-S, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** make blockers visible, weigh their cost, give each an owner, act or escalate quickly and confirm they are gone.

| Enabler | Remember |
|---|---|
| Impact and priority | Critical path, cost of delay, safety |
| Intervention | Remove, work around, negotiate, escalate |
| Reassess | Age, verification, patterns |
| Risk to issue | Trigger, planned response |
| Collaborate | Shared facts, agreed owner |

**Flashcards**

| Front | Back |
|---|---|
| Risk versus issue? | May happen versus has happened |
| Unplanned response? | Workaround |
| Planned response? | Contingency plan |
| Old blocker signals? | No real owner |
| First with another owner? | Talk, then escalate |

<!-- nav -->
Previous: [Task 3: Manage and control changes](Task3_%20Manage%20and%20control%20changes.md) | [Contents](../README.md) | Next: [Task 5: Plan and manage risk](Task5_%20Plan%20and%20manage%20risk.md)
<!-- /nav -->
