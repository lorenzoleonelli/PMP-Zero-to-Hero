![Task 7: Plan and optimize quality of products and deliverables](../assets/d2t07.svg)

# Plan and Optimize Quality of Products and Deliverables

**Domain II: Process, Task 7** | Reading time: about 35 minutes, plus 30 minutes of practice

Quality is not luxury. It is the degree to which the result meets its requirements and is fit for use. It is far cheaper to build in than to inspect in, and cheaper to inspect than to apologise for.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 15: Frame twenty-two*
>
> The photograph arrived from Leo, on a visit to the Kallsen yard, with the message *is this normal*.
>
> It was a weld, and to Nadia it looked like every weld she had ever seen. To Marek it looked like porosity, and he was on the night train.
>
> The yard's own inspector had passed frame twenty-two. So had frames nineteen to twenty-one. The contract required ultrasonic testing of one weld in ten, and the yard had tested exactly one in ten, choosing which.
>
> "Within specification," said the yard manager, politely.
>
> Marek's sample found four defects in thirty. The yard manager said that four in thirty was a bad night for one welder, and that stopping to retest hull one would cost five weeks. Kallsen was not wrong about the weeks. The keel of hull two was due to be laid on Monday, by the same team, with the same procedure.
>
> "Test everything on hull one," said Tom. "I'm putting people on it."
>
> "And hull two?" said Nadia. Nobody had an answer to that yet.

**Before you read on:** is the problem in hull one, or in the process that made it?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 7.1 | Gather quality requirements for deliverables | What must it be? |
| 7.2 | Plan quality processes and tools | How will we achieve and check it? |
| 7.3 | Execute a quality management plan | Are we doing it? |
| 7.4 | Help ensure regulatory compliance | Does it meet the law and standards? |
| 7.5 | Manage cost of quality and sustainability | Where is the money going? |
| 7.6 | Conduct ongoing quality reviews | What are we finding? |
| 7.7 | Implement continuous improvement | How do we stop it recurring? |

---

### Essential distinctions

| Pair | Meaning |
|---|---|
| Quality and grade | Meeting requirements, against category of features. A basic product can be high quality |
| Precision and accuracy | Results close to each other, against close to the true value |
| Prevention and inspection | Stopping defects, against finding them |
| Verification and validation | Built correctly, against the right thing for the user |

---

### 7.1 Gather quality requirements

| Source | Example |
|---|---|
| Customer | "Survives a one-metre drop" |
| Regulation | Electrical safety standard |
| Organization | Coding standard, test policy |
| Industry | Welding procedure qualification |
| Operations | Maintainable with standard tools |

Make them measurable: **measure, target, method, when, who**. "Robust" is not a requirement. "No failure after 10,000 cycles in the named test" is.

---

### 7.2 Plan quality processes and tools

The **quality management plan** states objectives, standards, roles, reviews, tools, records and how nonconformances are handled.

| Activity | Focus | Question |
|---|---|---|
| Plan quality | Standards and approach | What is good enough? |
| Manage quality (assurance) | Process | Are our methods producing it? |
| Control quality | Product | Does this item meet it? |

#### Cost of quality

| Cost of conformance | Cost of nonconformance |
|---|---|
| **Prevention:** training, good tools, design reviews, process definition | **Internal failure:** rework, scrap, retest |
| **Appraisal:** inspection, testing, audits | **External failure:** warranty, recalls, lost reputation, liability |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Prevention<br/>cheapest"]:::key --> B["Appraisal"] --> C["Internal failure"] --> D["External failure<br/>most expensive"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Philip Crosby argued that "quality is free" because prevention costs less than failure. W. Edwards Deming held that most problems come from the system, not the worker, and that management owns the system.

#### The basic tools

| Tool | Use |
|---|---|
| Cause-and-effect (Ishikawa) diagram | Explore possible causes |
| Flowchart | See the process |
| Check sheet | Collect counts consistently |
| Pareto chart | Find the few causes of most problems |
| Histogram | See the distribution |
| Scatter diagram | See relation between two variables |
| Control chart | See whether a process is stable over time |

#### Pareto

| Defect type | Count | Cumulative |
|---|---|---|
| Wrong label | 46 | 46% |
| Scratches | 31 | 77% |
| Missing part | 12 | 89% |
| Other | 11 | 100% |

Fix the first two first. Joseph Juran popularized the "vital few" idea.

#### Control charts

| Element | Meaning |
|---|---|
| Mean | Process centre |
| Upper and lower control limits | Expected natural variation, often ±3 standard deviations |
| Specification limits | What the customer accepts |

Signals that a process is **out of control**: a point outside control limits, or a run of seven consecutive points on one side of the mean, a common rule of thumb. A process can be in control yet fail specifications, meaning it is consistently not good enough.

In a normal distribution about 68% of values fall within ±1 standard deviation, 95% within ±2 and 99.7% within ±3.

#### Sampling

**Attribute sampling** records pass or fail. **Variable sampling** measures on a scale. Inspect everything where failure is critical; sample where the risk permits. A sample chosen by the party being inspected is weak evidence.

---

### 7.3 Execute the plan

- Follow procedures and record results
- Use trained and, where required, certified people
- Hold reviews at planned points
- Log **nonconformances** and decide: rework, repair, accept by authorized concession, or scrap
- Raise change requests for corrective or preventive action

| Action | Meaning |
|---|---|
| Corrective | Removes the cause of a problem that happened |
| Preventive | Stops a potential problem |
| Defect repair | Fixes the faulty item |

---

### 7.4 Regulatory compliance

Identify applicable laws and standards, build them into requirements, plan evidence, involve specialists and authorities early and keep records. Compliance is not negotiable for schedule. Domain III covers compliance management in depth.

---

### 7.5 Cost of quality and sustainability

Track rework as a cost, and show the sponsor what prevention would save. Sustainability adds requirements on energy, materials, repairability, durability and waste. A design that lasts longer and can be repaired often improves both quality and environmental performance.

---

### 7.6 Ongoing quality reviews

| Review | Purpose |
|---|---|
| Design review | Catch problems before building |
| Peer review, code review | Second pair of eyes |
| Inspection | Examine a product |
| Quality audit | Independent check that processes are followed and effective |
| Walkthrough | Author guides others |

An **audit** examines the process and may recommend improvements; it is not a search for someone to blame.

### Agile quality practices

| Practice | Effect |
|---|---|
| Definition of done | Same bar for every increment |
| Test-driven development | Write the test first |
| Continuous integration | Find integration faults quickly |
| Pair programming | Continuous review |
| Retrospective | Improve the process |
| Stop to fix | Do not build on known defects |

**Technical debt**, a term from Ward Cunningham, is future work created by taking shortcuts now.

---

### 7.7 Continuous improvement

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    P["Plan"] --> D["Do"]
    D --> C["Check"]
    C --> A["Act"]:::key
    A --> P
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

**PDCA**, associated with Shewhart and Deming. **Kaizen** means continual small improvements by those doing the work. **Lean** removes waste; **Six Sigma** reduces variation, often using DMAIC: define, measure, analyze, improve, control. **Total quality management** involves the whole organization.

---

### Writing a quality metric

| Element | Example |
|---|---|
| What | Orders delivered complete |
| Operational definition | All lines present and undamaged on first delivery |
| Target and tolerance | 98%, not below 97% |
| Data source | Delivery scans and customer reports |
| Frequency | Weekly |
| Owner | Warehouse lead |
| Action if missed | Pareto review within three days |

The **operational definition** matters most. Without it two honest people count differently.

### Design for quality

**Design of experiments** changes several factors in a planned way to find which affect the result, and how they interact. Testing one factor at a time can miss interactions.

**Design for X** means designing with a goal in view, such as manufacture, maintenance, assembly or accessibility.

**Mistake-proofing**, often called *poka-yoke* and associated with Shigeo Shingo, makes errors impossible or obvious: a connector that fits only one way, a form that will not submit without a date.

### Reading a scatter diagram and a histogram

| Pattern | Meaning |
|---|---|
| Points rise together | Positive correlation |
| One rises as the other falls | Negative correlation |
| Cloud with no shape | Little relation |
| Histogram with two peaks | Perhaps two processes mixed |
| Histogram cut off sharply | Perhaps items rejected or data adjusted |

Correlation does not prove cause.

### A control chart read

| Sample | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Fill weight (g) | 501 | 499 | 502 | 503 | 502 | 504 | 503 | 502 |

Target 500, control limits 494 and 506. All points are inside. Samples 3 to 8 are all above the mean: six in a row, one short of the common rule of seven. Watch the next sample and check the filler setting.

### Nonconformance handling

1. **Identify and isolate** the item so that it is not used by mistake.
2. **Record** what, where, when and against which requirement.
3. **Decide** disposition with someone authorized.
4. **Correct** and verify.
5. **Analyze** cause if the severity or frequency justifies it.
6. **Close** with evidence.

Accepting an item that does not meet requirements needs formal **concession** from the authority concerned, never a quiet decision by the team.

### Quality and suppliers

| Practice | Purpose |
|---|---|
| Qualify processes before production | Prevent defects |
| Buyer selects samples | Independent evidence |
| Hold points | Work stops until inspected |
| Witness tests | Buyer observes |
| Records as deliverables | Proof is received, not requested later |

### The quality mindset

Deming urged organizations to **stop depending on inspection** to achieve quality and to **drive out fear**, so that people report problems. A team that is punished for defects will hide them, and hidden defects are the most expensive kind.

---

### Quality in depth: where defects come from

Most defects are designed, not made: an unclear requirement, an interface nobody owned, a process that makes the error easy. That is why effort early in the life cycle pays. A widely used rule of thumb says a defect becomes more expensive to fix the later it is found, because more has been built on it. The exact multiple varies by field, so treat precise figures with caution.

### Root cause analysis

**Five Whys**, associated with Toyota, asks why repeatedly until reaching a cause the team can act on.

| Why? | Answer |
|---|---|
| Parcels arrived damaged | Boxes crushed |
| Why crushed? | Heavy items stacked on top |
| Why stacked so? | Loading order follows the route only |
| Why? | The system has no weight field |
| Why? | Weight was never a requirement |

The fix is in the requirement, not in asking loaders to be careful. Stop when the answer is actionable; five is not a law.

A **fishbone diagram** helps when there may be several causes. Common headings are people, method, machine, material, measurement and environment.

### Inspection plans

| Question | Choice |
|---|---|
| What is inspected? | Critical characteristics first |
| How many? | All, or a sample sized to risk |
| Who selects the sample? | Not the person whose work is judged |
| When? | Before further work hides it |
| What happens on failure? | Widen sampling, isolate, investigate |

The last row is often missing. A sample that finds defects should trigger more inspection, not just repair of the sampled items.

### Quality in services and knowledge work

Quality applies where nothing is welded. For a training course: clear outcomes, accurate content, accessible materials and evidence that learners can do the task afterwards. For a policy document: correct, reviewed by those affected and understandable. Define the measure before writing.

### Balancing speed and quality

A team under pressure can gain apparent speed by skipping tests and reviews. The cost returns as rework, support calls and fear of change. Present it that way: "We can ship two weeks earlier without the load test. If it fails in the busy period, the likely cost is this. Which risk do you choose?" Some requirements, such as safety and law, are not offered for choice at all.

### Customer satisfaction models

| Model | Idea |
|---|---|
| Kano | Basic needs cause anger if missing; delighters surprise |
| Fitness for use (Juran) | Quality is judged by the user's purpose |
| Conformance to requirements (Crosby) | Quality is meeting what was agreed |

The last two differ: something can meet the specification and still not serve. That gap is a requirements problem, to be fixed through change, not by arguing.

### Handover of quality evidence

Keep test results, certificates, concessions and known defects as deliverables. The people who operate the product need to know what was accepted with reservations.

---

### Judgement drills: quality

**The deadline pass.** A manager asks you to mark tests as passed to meet a gate. Decline and report the true state with options. A false record is worse than a late one.

**The gold standard.** An engineer wants tolerances far tighter than required. Extra precision costs money and time. Meet the requirement, and take any case for a higher standard to those who own scope.

**The rework habit.** A team quietly fixes the same error every week. Make it visible, count its cost and analyze the cause. Quiet heroics hide a broken process.

**The supplier's certificate.** A supplier holds a quality certification, so someone proposes skipping incoming checks. Certification shows a system exists, not that this batch is good. Set checks by risk.

**The customer's complaint.** A product meets every specification and the customer is unhappy. Investigate the use they intended. If the requirement was wrong, agree a change and learn for the next elicitation.

**The test environment.** Tests pass in a setup unlike live use. Treat the results as limited evidence, state the gap and close it or plan a controlled trial.

**The review nobody reads.** Code reviews are approved in seconds. Smaller changes, shared expectations and time set aside make reviews real. A ritual is not a control.

**The concession.** An item is slightly out of tolerance and replacement would delay a month. Only the authority for that requirement can accept it, in writing, with the implications recorded.

---

### Extended example: quality in a training programme

A company must train 400 staff in handling personal data before an audit.

**Requirements.** Legal content confirmed by the privacy specialist. Accessible to staff with visual or hearing impairments. Completion recorded per person. Understanding demonstrated, not merely attendance.

**Metrics.** Pass rate on a scenario test of at least 85% at first attempt; completion of 98% of staff by the date.

**Prevent.** Pilot with fifteen people from different roles before building the rest. Peer review each module.

**Appraise.** The pilot pass rate is 62%. Analysis by question shows that two questions cause most failures.

**Analyze.** Interviews show that the wording is clear but the examples are all from head office, and warehouse staff cannot map them to their work.

**Act.** Rewrite examples by role and retest with a new small group. Pass rate 88%.

**Control.** During rollout, plot pass rate weekly. A sudden drop in one site leads to the discovery that sessions there run during the busiest shift.

**Evidence.** Records of content approval, test results and completion are kept for the auditor.

The product here is learning, and it is treated like any other deliverable: defined, measured, tested and improved.

---

### Case walkthrough: the call centre script

*Customers are being given wrong delivery dates by a new system.*

**Requirement.** Date shown must match the carrier's date in 99% of cases.

**Measure.** Check sheet for a week: 8% wrong. Pareto: 70% of errors involve weekend orders.

**Cause.** Fishbone and Five Whys: the calendar table omits holidays and weekends for one carrier.

**Act.** Repair affected orders (defect repair), fix the calendar logic (corrective) and add an automated test for holidays (preventive).

**Check.** Control chart of daily error rate for a month.

### Commonly confused

| Pair | The difference |
|---|---|
| Manage quality and control quality | Process, against product |
| Control limits and specification limits | What the process does, against what is wanted |
| Prevention and appraisal | Avoiding, against checking |
| Audit and inspection | Process, against item |

### Worked scenarios

**Scenario A.** *Testing is squeezed to meet the date.* Explain the failure costs and risks, and let the sponsor decide on scope or date. Do not quietly skip tests.

**Scenario B.** *A measurement is outside control limits though within specification.* Investigate: the process has changed.

**Scenario C.** *The same defect returns after repair.* Repair fixed the item, not the cause. Do root cause analysis.

**Scenario D.** *A customer asks for a higher grade mid-project.* That is a scope change, not a quality fix.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Criteria | Specifications and acceptance | Definition of done and acceptance criteria | Both |
| Checks | Planned inspections and gates | Continuous testing | Continuous where possible, gates for physical parts |
| Improvement | Lessons and audits | Retrospectives | Shared actions |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Recurring defects | Root cause and process change | More inspection alone |
| Cost pressure on quality | Showing cost of failure | Cutting prevention |
| Low grade, meets requirements | Acceptable quality | Calling it poor quality |
| Run of points on one side | Investigating | Waiting for a breach |
| Audit findings | Improving the process | Blaming individuals |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 15: One in ten, chosen by us*
>
> Nadia asked Marek one question on the station platform. "If you fix every bad weld on hull one, what stops the next one?"
>
> Nothing did. So hull two's keel was not laid on Monday.
>
> It was laid the following Thursday. In between, the yard and Marek's inspector went through the night shift's procedure and found filler wire stored open beside a door that let in estuary air. The wire had taken up damp. A heated cabinet cost less than one day of the argument.
>
> Hull one was retested in full. Seven welds were cut out and redone. The five weeks became three, because Tom lent two people who could strip scaffolding.
>
> The sampling rule changed by written amendment: the yard still tested one in ten, and the Authority chose which ten.
>
> "You're saying you don't trust us," said the yard manager.
>
> "I'm saying neither of us should have to," said Nadia, and sent Leo a message saying that yes, he had been right to ask.

**Check your answer.** Both: the defects were in the hull, but their cause was in the process, which would have repeated them.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Which is a cost of conformance?

- A. Warranty claims
- B. Staff training
- C. Rework
- D. Product recall

**Question 2.** A product with few features meets all its requirements without defects. It is:

- A. Low quality
- B. High grade, low quality
- C. Low grade, high quality
- D. Neither grade nor quality

**Question 3.** Which tool helps identify the few causes that produce most defects?

- A. Pareto chart
- B. Control chart
- C. Scatter diagram
- D. Flowchart

**Question 4.** A control chart shows seven consecutive points above the mean, all within limits. What should the team do?

- A. Nothing, since all are within limits between the two control limits
- B. Widen the limits
- C. Delete the points
- D. Investigate a possible non-random cause

**Question 5.** An audit of whether the team follows its quality processes is mainly part of:

- A. Validate scope
- B. Manage quality
- C. Control schedule
- D. Collect requirements

**Question 6 (graphic-based).**

| Cause of returns | Count |
|---|---|
| Damaged in transit | 120 |
| Wrong size | 40 |
| Faulty stitching | 25 |
| Colour | 15 |

What should be addressed first?

- A. Colour
- B. Faulty stitching
- C. Damage in transit
- D. All equally

**Question 7.** Which is preventive action?

- A. Reworking a failed unit before delivery
- B. Refunding a customer
- C. Scrapping a batch
- D. Changing a process to stop a likely future defect

**Question 8.** Measurements cluster tightly but far from the target. They are:

- A. Precise but not accurate
- B. Accurate but not precise
- C. Both accurate and precise
- D. Neither

### Case set (questions 9–11)

*A food company is installing a packing line. A regulation limits weight error. The line is consistent but 3% of packs are underweight. The launch is in two weeks, and a manager suggests shipping and adjusting later.*

**Question 9.** What is the key concern?

- A. Packaging colour
- B. A legal requirement may be breached
- C. The line is too consistent
- D. The team lacks a logo and a chosen name

**Question 10.** What should the project manager do?

- A. Ship and monitor complaints.
- B. Hide the test results.
- C. Raise the noncompliance with the responsible people and resolve it before release.
- D. Remove the weight from the label without approval so that the increment can still be released.

**Question 11.** What kind of process problem is this?

- A. Stable but not capable of meeting the specification
- B. Unstable with random spikes and unpredictable
- C. No problem
- D. A scheduling problem only

**Question 12. (Choose two.)** Which are agile quality practices?

- A. Testing only at the end
- B. Continuous integration
- C. Skipping the definition of done under pressure
- D. Test-driven development
- E. Delaying all defect fixes

**Question 13.** PDCA's "Check" step means:

- A. Define standards for the first time used
- B. Fire those who made errors
- C. Compare results with what was expected
- D. Close the project

**Question 14.** A sponsor proposes cutting training to save money on quality. What should the project manager do?

- A. Agree immediately.
- B. Explain the likely effect on failure costs and risk, with evidence.
- C. Add inspections without telling anyone so that they are not prepared.
- D. Stop measuring defects.

**Question 15 (matching).**

| Item | Type |
|---|---|
| 1. Design review | P. Internal failure |
| 2. Final testing | Q. External failure |
| 3. Rework before shipping | R. Prevention |
| 4. Recall | S. Appraisal |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Training is prevention.

**2: C.** Grade is category; quality is conformance.

**3: A.** It ranks causes by frequency.

**4: D.** A run signals a shift.

**5: B.** It examines process.

**6: C.** It dominates the returns.

**7: D.** It acts before the defect.

**8: A.** Close together, off target.

**9: B.** Regulatory compliance is at stake.

**10: C.** Compliance cannot be traded for a date.

**11: A.** Consistency without capability.

**12: B and D.** Both build quality in.

**13: C.** Compare and learn.

**14: B.** Make the trade-off visible.

**15: 1-R, 2-S, 3-P, 4-Q.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** define measurable requirements, prevent before inspecting, watch the process and remove causes.

| Enabler | Remember |
|---|---|
| 7.1 and 7.2 | Measurable criteria; seven tools |
| 7.3 | Records, nonconformances |
| 7.4 | Compliance is not tradable |
| 7.5 | Conformance against failure |
| 7.6 | Reviews and audits |
| 7.7 | PDCA, Kaizen |

**Flashcards**

| Front | Back |
|---|---|
| Cost of conformance? | Prevention and appraisal |
| Manage versus control quality? | Process versus product |
| Run of seven? | Investigate |
| Grade versus quality? | Category versus conformance |
| Pareto? | Vital few causes |

<!-- nav -->
Previous: [Task 6: Plan and manage finance](06%20-%20Plan%20and%20manage%20finance.md) | [Contents](../README.md) | Next: [Task 8: Plan and manage schedule](08%20-%20Plan%20and%20manage%20schedule.md)
<!-- /nav -->
