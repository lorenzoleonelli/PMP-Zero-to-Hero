![Task 6: Continuous improvement](../assets/d3t06.svg)

# Continuous Improvement

**Domain III: Business Environment, Task 6** | Reading time: about 30 minutes, plus 30 minutes of practice

An organization does not learn because someone wrote "lesson learned" in a file. It learns when the next person does something differently without having to be told the story.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 24: Lesson 17*
>
> Vessel three's keel was laid in a week of sea fog. On the fourth day the yard's inspector, the same one, rejected a weld.
>
> Porosity.
>
> Nadia found the lessons log. Lesson 17 said: *Store filler wire in heated cabinet. Keep door closed.* It had been written well, filed correctly and dated. The yard had bought the cabinet. The cabinet was there, warm and full of somebody's boots. The night shift had changed contractor in the spring.
>
> "We learned it," said Leo.
>
> "Who learned it?"
>
> There were fifty-three lessons in the log. Leo had entered most of them. When Nadia asked how many had ever changed a checklist, a contract or a drawing, he went through them with a marker, and was quiet for some time, and came back with nine.

**Before you read on:** what has to happen for a lesson to be learned rather than recorded?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 6.1 | Utilize lessons learned | Are we using what we know? |
| 6.2 | Help ensure continuous improvement processes are updated | Is the way of improving itself working? |
| 6.3 | Update organizational process assets | Will the next project benefit? |

---

### The improvement cycle

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Observe"] --> B["Understand cause"]
    B --> C["Try a change"]
    C --> D["Check effect"]
    D --> E["Standardize and share"]:::key
    E --> A
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

**PDCA** (plan, do, check, act), linked with Walter Shewhart and W. Edwards Deming, is the best known form. **Kaizen** means continual small improvements made by the people who do the work. **Lean** targets waste; **Six Sigma** targets variation, using **DMAIC**: define, measure, analyze, improve, control.

| Lean waste (often listed) | Project example |
|---|---|
| Waiting | Approval queues |
| Overproduction | Reports nobody reads |
| Rework and defects | Repeated fixes |
| Excess inventory | Large unfinished work |
| Unnecessary motion and transport | Chasing files, handoffs |
| Over-processing | Extra approvals |
| Unused talent | Not asking the team |

---

### 6.1 Utilize lessons learned

Lessons should be **sought at the start** of work, not only written at the end.

| When | Action |
|---|---|
| Initiating and planning | Search the repository and ask people who did similar work |
| Before a risky activity | Review related lessons |
| During | Capture while memory is fresh |
| Phase end and closure | Consolidate and transfer |

A **lessons learned register** records:

| Field | Example |
|---|---|
| Situation | Night welding in damp weather |
| What happened | Porosity |
| Cause | Wire absorbed moisture |
| Recommendation | Heated storage, checked each shift |
| Action and owner | Add to procedure and contract; yard lead |
| Status | Embedded |

**Explicit knowledge** can be written down. **Tacit knowledge** lives in skill and judgement, and travels through conversation, pairing and practice. Nonaka and Takeuchi described how organizations convert between the two.

---

### Retrospectives

A **retrospective** is a regular team reflection that ends in action.

| Stage (Derby and Larsen) | Purpose |
|---|---|
| Set the stage | Safety and focus |
| Gather data | Shared facts |
| Generate insights | Causes and patterns |
| Decide what to do | Few actions, owners |
| Close | Appreciation and feedback |

| Format | Prompt |
|---|---|
| Start, stop, continue | Behaviour changes |
| Mad, sad, glad | Feelings |
| 4Ls | Liked, learned, lacked, longed for |
| Sailboat | Winds, anchors, rocks, island |
| Timeline | What happened when |

Norman Kerth's **Prime Directive** asks participants to assume that everyone did the best they could with what they knew at the time. This keeps the talk on causes.

---

### 6.2 Keep improvement processes alive

| Sign of decay | Remedy |
|---|---|
| Same complaints each time | Pick one and finish it |
| Actions never done | Put them in the backlog or plan with owners |
| Silence | Change format or facilitator; improve safety |
| Logs that only grow | Curate, merge and retire |
| Improvements not measured | Define the expected effect |

Review the process itself periodically: is it producing changes that last?

**Measure the effect.** For example, track cycle time, escaped defects, rework hours or the number of repeated issues.

---

### 6.3 Update organizational process assets

| Asset | Update |
|---|---|
| Templates and checklists | Add the check |
| Procedures and policies | Change the standard way |
| Estimating data | Record actuals |
| Risk lists | Add new risk types |
| Contract clauses | Carry the requirement to suppliers |
| Training and onboarding | Teach it |
| Knowledge repository | Make it findable |

Changes to organizational assets usually need their **owner's** approval, often the PMO or a functional lead. Propose them with evidence.

The strongest lessons are built into the work so that they do not depend on memory: mistake-proofing, automated checks, defaults.

---

### Learning culture

People report problems where it is safe to do so. A **blameless review** asks how the system allowed the event. This does not remove accountability for reckless or dishonest acts.

**Single-loop and double-loop learning** (Argyris and Schön): the first fixes the error within the existing rules; the second questions the rules.

---

### Improvement in depth: choosing what to improve

A team cannot fix everything. Choose with evidence.

| Question | Why |
|---|---|
| How often does it happen? | Frequency |
| What does it cost each time? | Size |
| Can we influence it? | Feasibility |
| How soon would we know? | Learning speed |

Theory of constraints, from Eliyahu Goldratt, adds a useful warning: improving a step that is not the bottleneck may not improve the whole. If testing limits delivery, faster coding only enlarges the queue.

### Writing a lesson others can use

| Weak | Useful |
|---|---|
| "Communication should be better" | "Tell the warehouse two weeks before any label change; name the contact" |
| "Vendor was slow" | "Allow ten weeks for this vendor's security review; request it at contract" |
| "Test earlier" | "Run a data import trial before design approval" |

A useful lesson names the situation, the action and the trigger for using it.

### Transferring knowledge across teams

Documents travel; understanding often does not. Pair people from the two teams, invite the earlier team to the later one's planning, hold short show-and-tell sessions and maintain a **community of practice**, a group that shares a craft and meets to improve it, a term associated with Etienne Wenger and Jean Lave.

### Improvement under pressure

When deadlines bite, improvement is dropped, and the problems that create the pressure remain. Protect a small, fixed share of capacity and choose improvements that pay back within the project. A change that saves an hour a day is worth a day's work in the second week.

---

### Second example: improvement across projects

A PMO notices that four recent projects all finished user training late.

**Look for the pattern.** Each had scheduled training after testing. Testing overran, and training was squeezed.

**Cause.** The standard schedule template links training to the end of testing.

**Change.** Training preparation starts from a stable design, with delivery linked to a readiness milestone.

**Owner.** The PMO lead owns the template.

**Trial.** Two new projects use it, with training completion at go-live as the measure.

**Result.** One meets the target; the other has material that needs rework after late design changes. The template gains a check: freeze the screens used in training, or budget rework.

A single project could not have seen this. Organizational assets are where scattered experience becomes a pattern.

### Asking for improvement ideas

Ask narrow questions. "What made you wait this week?" produces more than "How can we improve?" Act on something small and soon, then say that you did. People offer ideas when they have seen one used.

### Explain it in your own words

Explain why a recorded lesson may still be unlearned, what a retrospective should produce and who should approve a change to an organizational template.

---

### Reading exam questions on improvement

**Prefer action on causes over reminders.** "Tell the team to be more careful" is rarely the best answer.

**Prefer the team's own analysis over an imposed fix.** Those doing the work see what others miss.

**Look for timing.** Lessons are used at the start and captured throughout, not only at the end.

**Walk-through.** *A new project manager on a second phase finds the first phase's lessons log empty.* Do not give up. Interview people from the first phase, review its records and begin capturing now.

**Walk-through.** *A retrospective action was agreed three sprints ago and not done.* Ask what stopped it, then make room: put it in the backlog with an owner, or drop it honestly. Adding it again unchanged repeats the failure.

**Walk-through.** *One team's practice halves defects and another team is asked to copy it.* Share it, let the second team try it and check the effect. Conditions differ.

---

### Measuring whether improvement is real

One good month proves little. Look for a sustained shift over several periods, check whether anything else changed at the same time and watch a balancing measure so that the gain has not been bought elsewhere. Faster delivery with more defects is movement, not improvement.

| Improvement aim | Measure | Balancing measure |
|---|---|---|
| Faster approvals | Days to decision | Decisions reversed |
| Fewer defects | Escaped defects | Cycle time |
| Less meeting time | Hours per week | Missed information |

### Knowledge that leaves with people

Before someone moves on, ask what only they know. Ask for the unusual cases, the workarounds, the people to call and the mistakes not to repeat. A recorded walk-through or a week of pairing often captures more than a handover document written alone on the last day.

### Where improvement fits in a predictive project

Predictive work has fewer natural loops, so create them: a short review after each phase, each major pour, each rollout site. Repetition is what makes improvement pay. The second floor of a building, the fourth store of a rollout and the third vessel of a fleet can each be better than the one before, but only if someone asks what the last one taught while there is still time to act on it.

---

### Case walkthrough: the help desk rollout

*The second of five sites goes live and repeats the first site's password problem.*

**Use.** The first site's lesson existed but was not on the rollout checklist. **Fix now.** Reset flow for users. **Embed.** Add a pre-registration step to the checklist, with an owner and a go or no-go check. **Measure.** Password calls per 100 users at sites three to five. **Share.** Update the organization's rollout template.

### Commonly confused

| Pair | The difference |
|---|---|
| Retrospective and review | How we work, against what we built |
| Lesson recorded and lesson learned | Written down, against behaviour changed |
| Continuous improvement and change control | Improving ways of working, against controlling alterations to baselines |
| Corrective action and improvement | Fixing a deviation, against raising the standard |
| Kaizen and reengineering | Incremental, against radical redesign |

### Worked scenarios

**Scenario A.** *A team wants to skip retrospectives because of a deadline.* Keep a short one focused on what will help meet it.

**Scenario B.** *A retrospective raises a problem outside the team's control.* Record it, and take it to whoever can act; report back.

**Scenario C.** *A new project manager asks where to start.* With the lessons and data from similar projects, and the people who ran them.

**Scenario D.** *An improvement makes things worse.* Check the data, revert or adjust and learn from the experiment.

---

### Judgement drills: improvement

**The end-only lesson.** A plan schedules lessons only at closure. Add them at each iteration or phase.

**The blame session.** A review turns to who erred. Restate the purpose and return to causes.

**The long list.** Twenty actions agreed. Choose two or three.

**The invisible win.** A change helped, and nobody knows. Share it with other teams.

**The copied practice.** A method from another project is imposed. Test whether the context matches.

**The metric as weapon.** Cycle time is used to rank people. Stop; it will be gamed.

**The unwritten skill.** An expert cannot describe a judgement. Arrange pairing.

**The stale asset.** A template contradicts current practice. Propose an update to its owner.

---

### Extended example: from complaint to standard

A team releasing monthly complains that releases are stressful.

**Data.** The last six releases: average 9 defects found by users; release day takes 7 hours; two were rolled back.

**Cause.** Retrospective with a timeline shows manual deployment steps and testing squeezed into the last two days.

**Experiment.** For two releases, automate the three most error-prone steps and require tests with each story.

**Expected effect, stated in advance.** Deployment under 3 hours; user-found defects under 5.

**Check.** Deployment 2.5 hours; defects 6. Partly met.

**Adjust.** Add a test for the data import, the source of half the remaining defects.

**Standardize.** Update the definition of done and the release checklist.

**Share.** Offer the scripts to two other teams and record the estimate data.

**Review the process.** The team notes that stating the expected effect first made the check honest, and adopts that habit.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Rhythm | Phase ends, closure and as needed | Every iteration | Both |
| Capture | Register | Actions in backlog | Linked |
| Sharing | Repository | Communities of practice | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Starting a similar project | Reviewing past lessons | Starting blank |
| Recurring problem | Embedding the fix | Reminding people again |
| Team reluctant to speak | Safety and facilitation | Forcing names |
| Good practice found | Updating OPAs | Keeping it within the team |
| Retrospective output | Few owned actions | A long wish list |

### Key terms

PDCA, Kaizen, lean, DMAIC, retrospective, lessons learned register, tacit and explicit knowledge, organizational process assets, blameless review.

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 24: Nine of fifty-three*
>
> Nadia did not add lesson 54. She asked for lesson 17 to be turned into things that could fail an inspection.
>
> The wire check went into the shift handover sheet, signed by name. The cabinet requirement went into the yard's contract variation, so it survived a change of contractor. Marek added a humidity alarm that cost less than the boots.
>
> Then they did the same for the other forty-four, or deleted them. Deleting upset Leo until he saw what was left: sixteen changes, each with a home in a checklist, a clause, a drawing or a training plan.
>
> Bert came in for one of his six days and listened to the whole thing. "We had a board," he said, "by the engine room door. Anything that had caught someone out. You couldn't get to your locker without reading it."
>
> They put a board by the door.

**Check your answer.** It must change something people do or use: a step, a check, a clause, a design or a skill, with an owner.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** A project similar to past work is starting. What should the project manager do about lessons?

- A. Wait until closure.
- B. Review relevant lessons and speak with those who did the work.
- C. Ignore them, as every project is unique and start from a blank register.
- D. Write new ones first.

**Question 2.** Which is the correct order of PDCA?

- A. Do, plan, act, check again
- B. Check, plan, do, act
- C. Act, check, do, plan
- D. Plan, do, check, act

**Question 3.** What should a retrospective produce?

- A. A few actionable improvements with owners
- B. A performance rating for each person at the end
- C. A new charter
- D. A list of guilty people

**Question 4.** The same defect recurs despite being in the lessons log. What is **most** needed?

- A. Another log entry with more detail than before
- B. Removing the log
- C. Embedding the fix in the process with an owner and a check
- D. A longer meeting

**Question 5.** Which is tacit knowledge?

- A. A written procedure on the wiki
- B. A contract clause
- C. A spreadsheet of costs
- D. An experienced engineer's sense that a sound is wrong

**Question 6 (graphic-based).**

| Iteration | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Escaped defects | 12 | 11 | 6 | 4 |

A new test practice began at iteration 3. What is the reasonable reading?

- A. The practice surely caused all improvement.
- B. The data suggest improvement; keep measuring and check other causes.
- C. Defects are rising.
- D. Stop measuring.

**Question 7.** Who should usually approve a change to an organization-wide template?

- A. Any team member acting alone
- B. The newest supplier
- C. Its owner, such as the PMO
- D. No approval is ever needed

**Question 8.** Which is a form of lean waste?

- A. Waiting for approval
- B. Testing a critical safety feature
- C. Consulting users
- D. Training new staff

### Case set (questions 9–11)

*A team's retrospectives have become silent. The same two problems are listed each time. A manager attends and takes notes on individuals.*

**Question 9.** What is the **most** likely cause of silence?

- A. There are no problems.
- B. The team is too skilled.
- C. People do not feel safe to speak.
- D. Retrospectives are too short to matter.

**Question 10.** What should the facilitator do?

- A. Discuss with the manager how their presence affects candour and agree a different arrangement.
- B. Require everyone to speak or be rated on each topic before anyone may move to the next.
- C. Cancel retrospectives permanently.
- D. Publish individual comments.

**Question 11.** How should the two repeated problems be handled?

- A. List them again next time with higher priority.
- B. Delete them.
- C. Blame the newest member for raising it again.
- D. Choose one, analyze its cause, assign an owner and check the effect.

**Question 12. (Choose two.)** Which update organizational process assets?

- A. Adding a check to the standard checklist
- B. Keeping a note on a personal laptop
- C. Recording actual effort in the estimating database
- D. Mentioning it at lunch
- E. Deleting project records

**Question 13.** In DMAIC, what does the final step aim to do?

- A. Define the problem
- B. Hold the gain
- C. Measure for the first time
- D. Close the company

**Question 14.** Double-loop learning means:

- A. Doing the same fix twice time
- B. Running two teams
- C. Recording two lessons in the register
- D. Questioning the underlying rules and assumptions, not only the error

**Question 15 (matching).**

| Item | Meaning |
|---|---|
| 1. Kaizen | P. Written, transferable knowledge |
| 2. Blameless review | Q. Continual small improvement |
| 3. Explicit knowledge | R. Removing waste and improving flow |
| 4. Lean | S. Examining how the system allowed an event |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Use knowledge before acting.

**2: D.** Plan, do, check, act.

**3: A.** Action with ownership.

**4: C.** Recording was not enough.

**5: D.** It is held in experience.

**6: B.** Correlation suggests but does not prove.

**7: C.** Assets have owners.

**8: A.** Waiting adds no value.

**9: C.** Observation and rating suppress honesty.

**10: A.** Address the condition.

**11: D.** Finish one.

**12: A and C.** Both serve future projects.

**13: B.** Control sustains improvement.

**14: D.** It challenges assumptions.

**15: 1-Q, 2-S, 3-P, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** look for lessons before you need them, turn them into changes people cannot miss and check that they worked.

| Enabler | Remember |
|---|---|
| 6.1 Use | Search early; capture as you go |
| 6.2 Keep improving | Few actions, measured |
| 6.3 Update assets | Templates, data, clauses, training |

**Flashcards**

| Front | Back |
|---|---|
| PDCA? | Plan, do, check, act |
| Lesson learned when? | Behaviour or process changes |
| Retrospective versus review? | Process versus product |
| Kerth's directive? | Assume people did their best with what they knew |
| Tacit knowledge travels by? | Pairing, conversation, practice |

<!-- nav -->
Previous: [Task 5: Plan and manage risk](Task5_%20Plan%20and%20manage%20risk.md) | [Contents](../README.md) | Next: [Task 7: Support organizational change](Task7_%20Support%20organizational%20change.md)
<!-- /nav -->
