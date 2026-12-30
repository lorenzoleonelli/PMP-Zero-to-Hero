![Task 7: Help ensure knowledge transfer](../assets/d1t07.svg)

# Help Ensure Knowledge Transfer

**Domain I: People, Task 7** | Reading time: about 35 minutes, plus 30 minutes of practice

Every project depends on things that somebody knows. Some are written down. The most valuable often are not. Your job is to find what matters, get it out of single heads and into the team, and keep it moving after the project ends.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 7: Ask Bert*
>
> Bert Hollis had kept the three old ferries running for thirty-one years, and was retiring in ten weeks.
>
> Nadia learned how much this mattered from the number of sentences that ended with his name. Where does the berth flood first? Ask Bert. Why does the number two boat never tie up on the upstream side? Bert. What happens to the Northbank ramp in an easterly gale? Nobody could say exactly, but Bert did something.
>
> The new system's designers had been working for eight months from the drawings. The drawings were from 1987.
>
> Tom had a solution. "Get him to write it all down."
>
> Bert, asked to write it all down, produced by the following Friday a single sheet of lined paper. It said, among five other things, *Watch the ramp.*
>
> "Watch it for what?" said Leo.
>
> Bert considered the question for a long moment. "You'll know," he said, and went to look at a bilge pump.

**Before you read on:** why did asking Bert to write it down fail?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 7.1 | Identify knowledge critical to the project | What must not be lost? |
| 7.2 | Gather knowledge | How do we capture it? |
| 7.3 | Foster an environment for knowledge transfer | Why would people share it? |

---

### Two kinds of knowledge

| | Explicit | Tacit |
|---|---|---|
| What it is | Can be written, drawn or recorded | Skill, judgement and feel built through experience |
| Examples | Procedures, designs, test results | Knowing a supplier will be late; hearing a fault in a motor |
| Transferred by | Documents, repositories, training material | Observation, practice, conversation, stories |

The philosopher Michael Polanyi put it simply: we know more than we can tell. A document request alone will miss tacit knowledge.

#### The SECI model

Ikujiro Nonaka and Hirotaka Takeuchi described how knowledge moves between the two:

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart LR
    S["<b>Socialization</b><br/>tacit to tacit<br/>shadowing, pairing"] --> E["<b>Externalization</b><br/>tacit to explicit<br/>stories, models, checklists"]:::key
    E --> C["<b>Combination</b><br/>explicit to explicit<br/>organizing and linking documents"]
    C --> I["<b>Internalization</b><br/>explicit to tacit<br/>practice and learning by doing"]
    I --> S
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

A project that only performs combination is filing paper. Real transfer needs the whole circle.

---

### 7.1 Identify critical knowledge

You cannot capture everything. Choose by two questions: **how much does it matter**, and **how easily could we lose it?**

| | Easy to replace | Hard to replace |
|---|---|---|
| **High impact** | Document and keep current | **Act now**: pair, shadow, record |
| **Low impact** | Do nothing special | Record when convenient |

#### Warning signs

- One person is the answer to many questions
- A specialist is leaving, retiring or being reassigned
- A supplier or contractor holds knowledge you will need after the contract
- A system or asset has drawings that no longer match reality
- A skills matrix shows a single expert

The **bus factor** (sometimes "lottery factor") is the number of people who would have to be absent before work stops. A factor of one is a risk and belongs in the risk register.

#### Tools

- **Knowledge audit or knowledge map:** who knows what, and who needs it
- **Skills matrix**
- **Process walkthroughs:** gaps show when someone says "and then you just sort of..."

---

### 7.2 Gather knowledge

| Method | Best for |
|---|---|
| Shadowing | Judgement used during real work |
| Pairing | Building skill in two directions |
| Job rotation | Spreading capability over time |
| Structured interviews and storytelling | Past incidents and why decisions were made |
| Walkthroughs on site, recorded | Physical and spatial knowledge |
| Checklists and decision trees | Turning repeated judgement into prompts |
| After-action review | Fresh learning from an event |
| Lessons learned register | Learning across the project |
| Wiki or repository | Findable, linked, current content |

#### Ask about events, not rules

"What should we know?" gets a thin answer. "Tell me about the worst night you had on this equipment" gets the conditions, the signals and the response. Follow with: What did you notice first? What did you almost do? What would a newcomer get wrong?

#### After-action review

Four questions, without blame:

1. What did we expect to happen?
2. What actually happened?
3. Why was there a difference?
4. What will we keep or change?

#### Lessons learned are continuous

Capture lessons **throughout** the project, at phase ends, iterations and after notable events, not only at closure. By closure, people have left and memories have softened. A lesson is learned only when behaviour or a process changes.

#### Make it findable

For each item record context, owner, date and where it applies. A repository nobody can search is a cupboard.

---

### 7.3 Foster an environment for knowledge transfer

People share when it is safe, valued and possible.

| Barrier | Response |
|---|---|
| Fear that sharing makes me replaceable | Recognize teachers; offer a next role; be honest about plans |
| No time | Put transfer in the plan and estimate it |
| Fear of exposing mistakes | Blameless reviews; leaders share their own |
| Distance | Video, recorded walkthroughs, visits, shared channels |
| "Not invented here" | Involve receivers in creating the material |
| Low status of documentation | Make it part of the definition of done |

**Communities of practice**, a term associated with Jean Lave and Etienne Wenger, are groups who share a craft and learn from each other across teams.

Agile teams spread knowledge through pairing, collective ownership, short daily exchanges, reviews and retrospectives.

#### Transfer at handover

Plan it from the start, not in the last week:

- Name who will operate and support the result
- Involve them during design and testing
- Define what they must be able to do without the project team
- **Test it**: have them perform the task while the builders watch
- Agree a support period and its end

Signed receipt of documents does not prove that knowledge moved. Performance does.

---

### Who owns the knowledge

Some knowledge sits outside your organization. Check early:

- Does the contract require the supplier to hand over documentation, source files, training and data?
- Who holds the rights to what the project creates?
- Are credentials, keys and accounts transferred and then changed?
- What happens if the supplier stops trading?

Adding these after signature is harder and dearer.

### Using AI tools with care

Tools can transcribe interviews, summarize records and help people search a repository. Check outputs with the expert, because a fluent summary can be wrong. Do not place confidential or personal data into tools your organization has not approved.

### A transfer plan on one page

| Knowledge | Holder | Receiver | Method | Evidence of transfer | Due |
|---|---|---|---|---|---|
| Month-end corrections | Senior clerk | Two clerks | Pairing on two closes | Receivers complete a close unaided | End of March |
| Fault diagnosis | Contractor | Support team | Recorded walkthroughs, joint incidents | Team resolves three faults alone | Before handover |

The column that matters most is **evidence of transfer**.

### Data, information, knowledge

A common ladder helps separate what a repository holds from what people can do.

| Level | Meaning | Example |
|---|---|---|
| Data | Raw facts | 14 failed deployments |
| Information | Data in context | Most failures happen on Fridays |
| Knowledge | Understanding that guides action | Friday releases skip a check because the reviewer is away |
| Wisdom | Judgement about what to do | Change the review rota rather than ban Fridays |

Storing data is not managing knowledge. Ask of every record: who will act differently because of it?

### Running a knowledge audit

1. **List the critical activities** of the project and of the future operation.
2. **For each, name who knows** how to do it.
3. **Note where it is recorded**, if anywhere, and whether the record is current.
4. **Rate the impact** of losing it and the likelihood of losing it.
5. **Plan transfer** for the highest scores first.

**Worked example.**

| Activity | Holders | Recorded? | Impact | Chance of loss | Score |
|---|---|---|---|---|---|
| Year-end reconciliation | 1 | Partly | 5 | 4 | 20 |
| User account setup | 4 | Yes | 3 | 2 | 6 |
| Legacy report changes | 1 | No | 4 | 3 | 12 |

Scores are impact multiplied by likelihood, each from 1 to 5. Start with year-end reconciliation.

### Writing things people will use

| Weak record | Useful record |
|---|---|
| "Communicate better with suppliers" | "Confirm delivery dates in writing two weeks ahead; the buyer owns this" |
| "Testing was rushed" | "Test environment arrived three weeks late; order it at project start" |
| "System unstable" | "Service restarts after the nightly import exceeds 2 GB; split the file" |

A good lesson records the **situation, what happened, why, the recommendation and where it applies**. It has an owner who turns it into a change: a checklist item, a template line, a test or a training step.

### Lessons from earlier work

Knowledge transfer also flows **into** your project. Before planning, read relevant lessons, talk to people who did similar work and look at the organization's repository. These are **organizational process assets**: templates, procedures and historical information your organization makes available. At the end, you return the favour by updating them.

A **peer assist** invites experienced people from elsewhere to help a team *before* it starts a difficult piece of work. It is often the cheapest transfer of all.

### Onboarding

New joiners are a test of your knowledge environment.

| First days | First weeks | First months |
|---|---|---|
| Purpose, vision, people, access | A small real task with a partner | Ownership of a piece of work |
| Working agreements | How decisions are made | Feedback on the onboarding itself |

Ask the newest member what was confusing. They can still see the gaps that everyone else has stopped noticing.

### Knowledge across organizations

Partners and suppliers may hesitate to share, for commercial reasons. Settle what must be shared in the agreement, protect confidential material, and share only what is needed. When a supplier's work ends, check that knowledge has moved **before** the final payment, where the contract allows.

### Keeping knowledge alive

Records decay. Give each important document an owner and a review date, remove or mark outdated versions, and link records to where people work, such as inside the ticket or beside the code. One current source is better than five that disagree.

### Measuring transfer

| Measure | What it shows |
|---|---|
| Tasks with at least two capable people | Resilience |
| Faults resolved by operations without the project team | Real handover |
| Time for a newcomer to complete a first task | Quality of onboarding |
| Lessons turned into process changes | Learning, not filing |

### A short case

A software supplier delivers a system and offers a two-hour demonstration as "training". A better plan asks support staff to resolve seeded faults with the supplier watching, records the sessions, keeps a shared list of open questions and closes the support period only when the team solves three real incidents unaided. It costs more days and removes months of dependence.

---

### Case walkthrough: the closing support team

*A company is moving its customer support from an outsourced provider to an in-house team in four months. The provider's agents resolve many problems with workarounds that are not written anywhere. The new team has not been hired in full.*

**Identify.** Ticket history shows the most frequent and most costly problem types. Twenty types account for most contacts. For several, the recorded resolution is just "fixed". Those are the critical, fragile items.

**Check the contract.** What must the provider hand over, by when, and is there any incentive? Raise gaps with procurement now, while there is still time to negotiate.

**Gather.** Combine methods.

| Knowledge | Method |
|---|---|
| Frequent workarounds | Recorded sessions of provider agents solving live cases |
| Escalation judgement | Scenario interviews: "When do you stop trying and pass it on?" |
| Customer quirks | Short notes attached to the account record |
| System procedures | Updated articles, tested by a new hire |

**Foster.** The provider's staff are losing this work and have little reason to help. Treat them with respect, be honest about the timeline, include transfer time in the agreement and recognize individuals who teach well.

**Prove it.** Phase the handover. The new team takes simple cases first with the provider watching, then harder ones. Closure happens when the new team meets the agreed resolution rate on its own.

**Plan the risk.** If hiring runs late, what is the fallback? An extension option in the contract is cheaper to arrange before it is needed.

### Key terms

| Term | Meaning |
|---|---|
| Explicit knowledge | Knowledge that can be written or recorded |
| Tacit knowledge | Skill and judgement held through experience |
| Organizational process assets | Templates, procedures and historical information |
| Lessons learned register | Record of lessons and actions during a project |
| Peer assist | Experienced people help a team before it starts |
| Community of practice | People sharing a craft and learning together |
| Bus factor | How many absences would stop the work |

---

### Commonly confused

| Pair | The difference |
|---|---|
| Knowledge transfer and documentation | Receivers become able, against something is written |
| Lessons learned and retrospective | A record used across the project and beyond, against a team event that improves its own way of working |
| Shadowing and pairing | Watching the work, against doing it together |
| Training and coaching | Building a defined skill, against improving performance through guided reflection |
| Repository and community of practice | Where content is stored, against people who learn from each other |

### Explain it in your own words

**Why not capture everything?** Capture costs time and unread material hides the important items. Choose by impact and by how easily the knowledge could be lost.

**Why does fear block transfer?** If people believe that being the only one who knows protects their job, sharing looks like a threat. Recognition, honesty and a visible next role change that calculation.

**When is transfer complete?** When the receivers can perform the work, including the awkward cases, without the previous holder.

**What should happen to a lesson after it is recorded?** Someone turns it into a change in a process, template, checklist or training, and checks that it is used.

---

### Worked scenarios

**Scenario A.** *A contractor's contract ends next month and only they can configure the system.* Start paired work now, make documentation and demonstration deliverables, and record the risk.

**Scenario B.** *Lessons from the last project warned of exactly the problem you now face.* Make lesson review a step at initiation and before each major phase, and feed lessons into templates and checklists so they are used without being searched for.

**Scenario C.** *Team members say they have no time for knowledge sharing.* Put it in the plan or backlog as estimated work. What is not planned competes with everything and loses.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Main carriers | Documents, registers, formal training | Conversation, pairing, working product | Both |
| Lessons | Phase reviews and register | Retrospectives | Shared register fed by both |
| Risk to watch | Documents nobody reads | Knowledge nobody wrote | Knowledge stuck in one stream |

The Manifesto for Agile Software Development values working software **over** comprehensive documentation. It does not say documentation has no value. Write what will actually be needed.

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| A key expert is leaving soon | A transfer plan with pairing and capture, plus risk response | "Ask them to document everything" |
| Only one person can do a critical task | Cross-training now | Waiting for the absence |
| The same mistake recurs across teams | Making lessons visible and building them into process | Another email of lessons |
| Operations cannot run the delivered system | Joint practice and support before closure | Declaring done because documents were handed over |
| Lessons collected only at the end | Continuous capture | A longer closing meeting |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 7: The colour of the water*
>
> Nadia asked Leo to follow Bert for five weeks, with a camera and one instruction. "Don't ask him what he knows. Ask him why he just did that."
>
> For four days Bert was irritated. On the fifth there was an easterly, and he walked to the end of the Northbank ramp and looked down.
>
> "Why did you do that?"
>
> "Colour of the water. Brown means the silt's lifting off the sill. Silt lifting means there's a back eddy. Back eddy, the stern swings. So you bring her in late and hot, or she sits on the ramp hinge." He seemed surprised at the length of this. "I suppose that's watching the ramp."
>
> Marek watched the recording twice. The new berth design had the hinge in the same place.
>
> Changing it on paper cost four days. Changing it in concrete would have been a different conversation.
>
> By the time Bert left there were twenty-three short videos, a flooding checklist and two masters who had docked in an easterly with him beside them. At his leaving drinks Ruth announced a small retainer: six call-outs a year.
>
> Bert said he would think about it, and then asked what had been done about the bilge pump.

**Check your answer.** His knowledge was tacit. It surfaced when someone watched him act and asked why.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** The only engineer who understands a legacy interface resigns, with four weeks' notice. What should the project manager do **first**?

- A. Ask the engineer to write complete documentation alone before leaving so that nothing is lost.
- B. Identify the critical knowledge and arrange pairing and recorded walkthroughs with successors.
- C. Hire a consultant after the engineer has left.
- D. Postpone the project until someone learns the interface.

**Question 2.** Turning an expert's judgement into a checklist is an example of which SECI step?

- A. Externalization
- B. Socialization
- C. Combination
- D. Internalization of knowledge

**Question 3.** When should lessons learned be captured?

- A. Only during project closure so that delivery is not interrupted
- B. Only after a failure
- C. Only when the sponsor asks
- D. Throughout the project, including at iteration and phase ends

**Question 4.** A senior specialist avoids sharing knowledge, apparently fearing redundancy. What is the **best** response?

- A. Threaten a poor appraisal.
- B. Remove the specialist immediately from the work and reassign it.
- C. Discuss the concern honestly and recognize and value the specialist's role as a teacher.
- D. Take notes secretly while they work.

**Question 5.** Operations has signed for the manuals but calls the project team for every fault. What was most likely missing?

- A. A longer manual
- B. Practice by operations staff, verified before handover
- C. A second signature at approval
- D. A new risk register with a longer history

**Question 6 (graphic-based).**

| Knowledge area | Impact if lost | People who have it |
|---|---|---|
| Payroll rules | High | 1 |
| Report formatting | Low | 1 |
| Server backup | High | 4 |
| Meeting room booking | Low | 6 |

Which should be addressed first?

- A. Server backup
- B. Report formatting
- C. Meeting room booking
- D. Payroll rules

### Case set (questions 7–9)

*A manufacturer is moving production to a new line. Veteran operators adjust the old machines by feel. The project team has written procedures from the equipment manuals. The operators say the procedures "miss everything". Two of them retire in six months.*

**Question 7.** Why do the procedures fall short?

- A. The manuals are too long.
- B. The operators are resisting change.
- C. They capture explicit knowledge but not the operators' tacit knowledge.
- D. The new line needs no knowledge from the old one because it is new.

**Question 8. (Choose two.)** Which actions would capture what is missing?

- A. Observing operators during real adjustments and asking why.
- B. Sending a survey asking them to list all they know.
- C. Buying more manuals.
- D. Pairing newer operators with veterans on live work.
- E. Waiting until after retirement to see what breaks.

**Question 9.** How can the project manager encourage the veterans to take part?

- A. Make participation a condition of their retirement pay so that they have a reason to take part.
- B. Involve them as recognized experts in designing the training, with time set aside for it.
- C. Ask them to do it in unpaid evenings.
- D. Tell them the procedures are already final.

**Question 10 (matching).**

| Activity | SECI step |
|---|---|
| 1. A trainee shadows an expert | P. Combination |
| 2. An expert's stories become a decision tree | Q. Internalization |
| 3. Several documents are organized into one guide | R. Socialization |
| 4. A trainee practises with the guide until it is instinct | S. Externalization |

**Question 11.** A lessons register holds hundreds of entries such as "improve planning", and the same problems recur. What should change?

- A. Collect even more entries so that the repository becomes complete over time.
- B. Record causes and specific actions with owners, and build them into processes and templates.
- C. Delete the register.
- D. Review it only at closure.

**Question 12.** Before starting a difficult data migration, what is a **good** way to gain knowledge from others in the organization?

- A. Wait for problems and then ask.
- B. Ask the team to work it out alone.
- C. Arrange a peer assist with people who have done similar migrations and review their lessons.
- D. Copy an unrelated project plan and change the dates to match.

**Question 13.** A supplier's contract ends in two weeks and the support team has attended only a slide presentation. What is the **greatest** concern?

- A. There is no evidence that the team can operate and support the system.
- B. The slides may be too long.
- C. The supplier will send a final invoice next month.
- D. The team attended in person rather than joining the call.

**Question 14.** Which measure **best** shows that dependence on one person has reduced?

- A. The number of pages written and filed in the repository
- B. The number of meetings held
- C. The size of the repository
- D. The number of critical tasks that at least two people can perform

**Question 15.** A new team member says the onboarding material is confusing and partly wrong. What should the project manager do?

- A. Tell them to ask less.
- B. Treat it as useful feedback and assign an owner to correct the material.
- C. Wait for a second complaint about the same matter.
- D. Remove the onboarding material to shorten the course.

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Target what is critical and transfer it person to person while you can. A misses tacit knowledge, C is too late and D is disproportionate.

**2: A.** Tacit becomes explicit.

**3: D.** Continuous capture keeps detail and lets the project benefit.

**4: C.** Address the fear and give sharing value. Threats and secrecy destroy cooperation.

**5: B.** Receiving documents is not the same as being able to act.

**6: D.** High impact and a single holder.

**7: C.** Feel and judgement do not appear in manuals.

**8: A and D.** Observation and pairing move tacit knowledge.

**9: B.** Recognition, involvement and protected time.

**10: 1-R, 2-S, 3-P, 4-Q.**

**11: B.** A lesson is learned when behaviour or process changes.

**12: C.** Transfer before the work starts is the cheapest.

**13: A.** Attendance is not capability.

**14: D.** It measures resilience directly.

**15: B.** Newcomers see gaps that others no longer notice.

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** find what is critical and fragile, capture it by watching and working together, and prove the receivers can perform.

| Enabler | Remember |
|---|---|
| 7.1 Identify | Impact and fragility; single points of failure |
| 7.2 Gather | Shadow, pair, ask about events; capture continuously |
| 7.3 Foster | Safety, time, recognition; test the handover |

**Flashcards**

| Front | Back |
|---|---|
| SECI? | Socialization, externalization, combination, internalization |
| Tacit knowledge? | Skill and judgement that are hard to put into words |
| Bus factor of one? | One person's absence stops the work |
| Four after-action questions? | Expected, actual, why different, what changes |
| Proof of transfer? | Receivers perform the task themselves |

<!-- nav -->
Previous: [Task 6: Manage stakeholder expectations](06%20-%20Manage%20stakeholder%20expectations.md) | [Contents](../README.md) | Next: [Task 8: Plan and manage communication](08%20-%20Plan%20and%20manage%20communication.md)
<!-- /nav -->
