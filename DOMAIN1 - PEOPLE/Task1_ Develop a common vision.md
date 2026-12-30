![Task 1: Develop a common vision](../assets/d1t01.svg)

# Develop a Common Vision

**Domain I: People, Task 1** | Reading time: about 35 minutes, plus 30 minutes of practice

| Section | What it is | Needed for the exam? |
|---|---|---|
| Story | Fiction | No, but it makes the lesson stick |
| Lesson | Theory | **Yes** |
| Practice and answers | Exam-style questions | **Yes** |
| Recap | One-page summary | **Yes** |

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 1: Three words*
>
> Nadia Ferrante had been project manager of Tidewater for nine days when she heard the phrase "modern ferries" for the forty-first time. She knew the number because she had started counting on day four.
>
> The brief looked simple. Selby Harbour Authority would retire three diesel ferries that had been crossing the estuary since before she was born, replace them with battery-electric vessels, build two charging berths and give passengers a decent app. Thirty-eight million euros. Thirty months. Everyone she met was in favour.
>
> That was what worried her.
>
> Ruth Halloran, the chief executive and project sponsor, said "modern ferries" while looking out of her window, and seemed to see a photograph in a national newspaper.
>
> Tom Okafor, the operations director, had spent nineteen years as a ferry master. When he said it, he meant a boat that would leave at 07:10 in February fog, and he said it with his arms folded.
>
> Marek Wiśniewski, the lead marine engineer, meant a carbon-fibre hull and the lowest energy use per passenger-kilometre on the coast. He had already drawn it.
>
> Dele Adeyemi in finance meant "whatever lets us keep the nine-million grant".
>
> And Sam Reyes, who represented the deck crews, asked a question before using the phrase at all: "When you say modern, how many of us are on board?"
>
> On Friday, Nadia showed Ruth the draft project management plan. It ran to sixty-two pages. Ruth turned to page one, then to the last page, and closed it.
>
> "Very thorough," she said. "What are we doing?"
>
> "Replacing the fleet."
>
> "Yes. What *for*?"
>
> Nadia opened her mouth and found that she had five answers, each belonging to somebody else.

**Before you read on:** what would you do on Monday? Write one sentence. You will check it at the end.

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

The outline lists four examples of work (called *enablers*) under this task:

| # | Enabler | The question behind it |
|---|---|---|
| 1.1 | Help ensure a shared vision with key stakeholders | Do we see the same destination? |
| 1.2 | Promote the shared vision | Does everyone still remember it? |
| 1.3 | Keep the vision current | Is it still the right destination? |
| 1.4 | Break down situations to identify the root cause of a misunderstanding of the vision | When people diverge, why? |

Think of them as a loop, not four steps done once.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart LR
    A["1.1 Create it together"]:::key --> B["1.2 Promote it"]
    B --> C["1.3 Keep it current"]
    C --> D{"Are people<br/>interpreting it<br/>the same way?"}
    D -- Yes --> B
    D -- No --> E["1.4 Find the root cause"]:::key
    E --> A
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

### What a vision is, and what it is not

A **project vision** is a short, clear description of the better future that the project's outcomes will create. It answers four questions:

1. **Why** does this project exist?
2. **For whom** does it create value?
3. **What will be different** when it succeeds?
4. **How will we notice** that we are drifting away from it?

The fourth is the one people forget. A vision that cannot tell you when you are off course is a slogan.

Exam questions often blur the vision with its neighbours. Keep them apart:

| Item | What it says | Typical example | How often it changes |
|---|---|---|---|
| Organizational mission | Why the organization exists | "Connect our communities safely" | Rarely |
| Organizational strategy | How it will pursue the mission over some years | "Cut transport emissions by half" | Every planning cycle |
| Business case | Why this investment is worth it | Costs, benefits, options, risks | At phase gates or when conditions change |
| **Project or product vision** | The future the project creates | "Parents can rely on the bus to get children to school" | Seldom, but deliberately |
| Objectives | Measurable targets | "95% of departures within 3 minutes of timetable by June" | When replanned |
| Scope | The work and deliverables | "12 buses, 1 depot, 1 app" | Through change control or backlog refinement |
| Project charter | Formal authorization of the project and the project manager | Purpose, high-level scope, budget, sponsor, success criteria | Rarely |

Two points are worth memorizing:

- **The vision is about outcomes; scope is about outputs.** Buses are an output. Children arriving at school on time is an outcome. A project can deliver every output and still fail the vision.
- **Objectives should be SMART** (specific, measurable, achievable, relevant, time-bound). The vision does not have to be. It gives direction; objectives measure progress.

> **Exam trap:** The charter authorizes. The vision inspires and guides. If a question asks what gives the project manager the authority to use organizational resources, the answer is the charter, never the vision statement.

---

### 1.1 Help ensure a shared vision with key stakeholders

#### Shared does not mean announced

A vision written by one person and emailed to fifty is *published*, not *shared*. It is shared when people can explain it in their own words, use it to make decisions, and recognize their own concerns in it.

The idea that a shared vision is a discipline of its own was popularized by Peter Senge in *The Fifth Discipline*: people commit to a picture of the future that connects with what they personally care about. Compliance with someone else's picture is a much weaker thing.

#### Who takes part

Include the people who can fund it, build it, run it, use it, block it or be harmed by it. That usually means the sponsor, customers or end users, the product owner, the project team, operations, and groups affected by the change.

The last two are the ones most often left out. Operations inherits the result. Affected groups can stop it.

#### A five-move vision workshop

**Move 1: Collect private answers.** Before any discussion, ask each person to write what success looks like and what failure looks like. Doing this silently stops the most senior voice from setting everyone's answer.

**Move 2: Compare the answers openly.** Put them side by side. The differences are not a problem to hide; they are the reason for the meeting.

**Move 3: Map what each person gains and fears.** For each stakeholder, note how the vision supports or threatens their objectives:

| Stakeholder | Wants | The vision supports this when... | The vision threatens this when... |
|---|---|---|---|
| Marketing | Speed to market | Releases are frequent | Approval takes months |
| Security | Compliance | Controls are built in | "Fast" means "skip review" |
| Finance | Cost control | Value is staged and measured | Success has no price limit |

A shared vision reflects a balance among these, not the loudest voice.

**Move 4: Draft together.** Use a structure so the group argues about substance, not style. Three well-known ones:

| Technique | How it works | Best when |
|---|---|---|
| **Elevator statement** (popularized by Geoffrey Moore) | *For* [target user] *who* [need], *the* [product] *is a* [category] *that* [benefit]. *Unlike* [alternative], *ours* [difference]. | A product competes with alternatives |
| **Vision box** (associated with Jim Highsmith) | The group designs the retail box for the product: name, picture, three main benefits | The group is new or thinks visually |
| **Press release from the future** | Write the announcement you hope to publish on launch day, including a quote from a delighted user | Outcomes are fuzzy and need to become concrete |

**Move 5: Test for real understanding.** Never ask "Does everyone agree?" It invites a polite yes. Ask:

- "How would you explain this to your team?"
- "What would this vision make us say no to?"
- "Which part helps you, and which part worries you?"
- "If we saw this failing a year from now, what would we notice first?"

#### Where the vision lives

- **Predictive projects:** purpose and high-level success criteria are recorded in the charter, and detailed objectives in the project management plan.
- **Agile projects:** the product vision is owned by the product owner, shaped with stakeholders, and made visible next to the product roadmap. In Scrum, the **Product Goal** describes a future state of the product and sits in the Product Backlog; each **Sprint Goal** is a step toward it.
- **Hybrid projects:** one vision covers the whole. Different delivery approaches must not produce different destinations.

> **Exam trap:** In Scrum, the product owner is accountable for developing and communicating the Product Goal. The Scrum Master does not write it, and the developers do not receive it as a fixed order. Look for the answer where the product owner collaborates.

#### The team charter

The vision says where. The **team charter** (also called a social contract or working agreement) says how the team will travel: values, decision rules, communication norms, conflict handling and definitions of "ready" and "done". The team writes it. A charter written *for* a team by its manager misses the point, and on the exam it is usually a wrong answer.

#### Culture: why the same words land differently

Edgar Schein described culture in three layers:

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart TB
    A["<b>Artifacts</b><br/>what you can see: dress, layout, rituals, tools"]
    B["<b>Espoused values</b><br/>what people say matters"]
    C["<b>Basic underlying assumptions</b><br/>what people take for granted"]
    A --- B --- C
```

The deepest layer drives behaviour. An organization may display posters about innovation (artifact), say it welcomes experiments (espoused value) and still assume that anyone who fails once will not be promoted (assumption). A vision that depends on experimentation will quietly die there. When words and behaviour disagree, look one layer down.

---

### 1.2 Promote the shared vision

Saying it once does not make it stick. New people join, urgent work crowds out important work, and memory edits things.

#### Make it short enough to repeat

Turn the full statement into a phrase people can say without looking: three to seven words is a useful guide. A statement such as "Deliver a secure, always-available shop that customers enjoy using" might become "Safe, open, easy."

The test of a phrase is not whether it sounds good. It is whether someone can use it to settle an argument.

#### Put it where decisions happen

| Place | How the vision appears |
|---|---|
| Kickoff | The sponsor explains why; the team asks questions |
| Task board or information radiator | Printed above the work |
| Sprint planning and review | The Sprint Goal is linked to the Product Goal |
| Change requests | A required line: "How does this serve the vision?" |
| Status reports | One sentence on outcomes before any metrics |
| Onboarding | Explained by a person, not attached to an email |
| Recognition | "This fix matters because customers must be able to trust us" |

#### Lead by example

People believe what you trade away for the vision more than what you say about it. If the vision is reliability and you ship with known failures to hit a date, the team now knows the real vision is the date.

This is **accountable leadership**, one of the principles in the *PMBOK® Guide*, Eighth Edition. It connects to **transformational leadership**, which Bernard Bass and Bruce Avolio described with four behaviours:

| Behaviour | Applied to the vision |
|---|---|
| Idealized influence | Act in line with it, especially when it costs something |
| Inspirational motivation | Describe the future vividly and link daily work to it |
| Intellectual stimulation | Invite the team to find better ways to reach it |
| Individualized consideration | Show each person where they fit |

#### Early wins

A small, visible result that serves the vision turns belief into evidence. John Kotter's eight-step change model includes both communicating the vision and generating short-term wins for this reason. In adaptive delivery, each increment is a chance to show the future arriving.

A good early win is **real** (users or operators notice), **connected** (it clearly serves the vision) and **honest** (it does not borrow quality from later work).

#### Make sense of events

Karl Weick's work on **sensemaking** explains that people build meaning after things happen, and prefer a plausible story to a perfect one. If you do not explain what a setback or a change means for the vision, the corridor will explain it for you.

---

### 1.3 Keep the vision current

A current vision is stable enough to guide and honest enough to change.

#### When to revalidate

Not every week, and not only once. Revalidate at moments that can change the answer:

- A phase gate or the start of a new release
- A major change request
- A significant budget or funding change
- New regulation, competitors, technology or political priorities
- A change of sponsor or key stakeholders
- Feedback showing users need something different

#### The EAT check

A quick lens with three questions:

| Letter | Ask | Signals |
|---|---|---|
| **E**nvironment | Has the context changed? | Regulation, mergers, budget cuts, new competitors |
| **A**ssumptions | Are our starting beliefs still true? | Demand, capacity, supplier or technology assumptions failing |
| **T**rends | What is emerging that we ignored? | Shifts in customer behaviour or technology |

#### The vertical check

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart TB
    S["<b>Strategy</b><br/>why the organization invests"] --> V["<b>Vision</b><br/>what success looks like here"]
    V --> E["<b>Execution</b><br/>what teams deliver this month"]
    E -. "evidence and feedback" .-> V
    V -. "is the project still justified?" .-> S
```

If strategy moves, the vision may be aiming at something nobody wants any more. If execution drifts, the vision is fine but the work is not serving it. These need different responses, so find out which one you have.

#### How to change it properly

1. **Gather evidence** of what changed.
2. **Assess the impact** on benefits, scope, schedule, cost and people.
3. **Take it to those with authority**: the sponsor, the governance body or, for a product vision, the product owner with stakeholders.
4. **Follow change control** if baselines or the charter are affected.
5. **Communicate** what changed, why, what stays the same and what happens to priorities.

If the evidence shows that the project can no longer deliver worthwhile value, the right conversation may be about stopping it. That decision belongs to governance, and raising it is part of your job.

> **Exam trap:** The project manager rarely rewrites the vision alone, and never ignores a strategic change to "protect the plan". Prefer *assess, then discuss with the right people*.

---

### 1.4 Find the root cause of a misunderstanding

Misunderstanding is usually not laziness or resistance. More often, people received the same words and built different pictures.

#### Leading indicators

Notice these before the damage shows:

- Different groups describe success differently
- Decisions follow the plan but feel wrong
- Key stakeholders stop attending or stop responding
- Changes are approved that dilute the intended value
- "That's not what I meant" appears in reviews
- The team cannot say why a high-priority item is high priority

#### The ladder of inference

Chris Argyris described how people climb from facts to action, usually in seconds and without noticing:

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD'}}}%%
flowchart BT
    A["1. Observable data"] --> B["2. Data I select"]
    B --> C["3. Meaning I add"]
    C --> D["4. Assumptions I make"]
    D --> E["5. Conclusions I draw"]
    E --> F["6. Beliefs I adopt"]
    F --> G["7. Actions I take"]
    F -. "beliefs steer what I notice next" .-> B
```

One sentence, "We need consistent reporting across regions", can produce three ladders:

- "Head office is ending our independence."
- "They do not trust our numbers."
- "Finally, data I can compare."

To help someone down the ladder, ask what they actually saw or heard, then what it meant to them. Do not start by telling them they are wrong.

#### Where did the message break?

The classic Shannon–Weaver communication model reminds us that a message passes from sender to receiver through a channel affected by **noise**. For a vision, check three layers:

| Layer | Examine | Typical root cause | Fix |
|---|---|---|---|
| **Message** | How the vision was expressed | Vague, abstract or full of jargon | Rewrite it with the group |
| **Interpretation** | What each group understood | Different mental models or hidden assumptions | Facilitate a comparison |
| **Application** | How it is used in decisions | Local targets or incentives override it | Change the decision rules or incentives |

The third layer is easy to miss. People may understand the vision perfectly and still act against it because their bonus, contract or manager rewards something else.

#### Tools for digging

**Five Whys** (associated with Sakichi Toyoda and the Toyota Production System):

> The team built the wrong feature.
> 1. Why? They optimized for speed of entry.
> 2. Why? They understood staff efficiency to be the priority.
> 3. Why? The first workshop was attended by staff managers only.
> 4. Why? Customers were not identified as vision stakeholders.
>
> **Root cause:** a gap in who shaped the vision, not a coding error.

Stop when you reach a cause you can act on. Five is a habit, not a law.

A **cause-and-effect (Ishikawa or fishbone) diagram** is better when there are several causes at once: group them under headings such as people, process, communication, incentives and environment.

**Tracing a decision backward** is often the quickest test. Choose a recent decision and ask: what did we optimize, and which part of the vision justified it? If nobody can answer, the vision is not usable yet.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Vision form | Purpose and success criteria in the charter | Product vision and Product Goal | One overarching vision with approach-specific goals |
| Main shaper | Sponsor and project manager with stakeholders | Product owner with stakeholders and team | Sponsor, project manager and product owner together |
| Reinforced through | Kickoff, phase reviews, reports | Planning, reviews, information radiators | Joint reviews that connect both streams |
| Revisited | At phase gates and major changes | Continually, as feedback arrives | Both, on a shared calendar |

### Exam traps and reliable instincts

These are study heuristics, not official scoring rules. Read the scenario first.

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Stakeholders describe different outcomes | Bringing them together to build shared understanding | Sending the charter again |
| A new team member seems lost | A conversation that explains purpose and their part | "Read the plan" |
| The team delivers features nobody values | Checking the vision and priorities with the product owner | Working faster |
| A strategic shift occurs | Assessing impact and engaging the sponsor | Carrying on unchanged, or cancelling on your own |
| One stakeholder rejects the direction | Finding out why, privately if needed | Escalating immediately |
| Misalignment keeps returning | Root cause analysis | Repeating the same presentation |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 1: The thing we would say no to*
>
> On Monday Nadia did not rewrite the plan. She booked the old ticket hall, which smelled of diesel and wet rope, and invited eleven people, including Sam Reyes and Colin Pryce, the mayor of Northbank, whom nobody had thought to ask.
>
> Her mentor, a retired project manager named Yusuf Demir, gave one piece of advice on the phone. "Don't let them talk first. Let them write."
>
> She gave everyone a card. *It is three years from now and Tidewater has failed. What happened?*
>
> Tom wrote: *Boats too clever to run in fog.* Sam wrote: *Fewer crew, then an accident.* Pryce wrote: *Northbank got the old timetable with new paint.* Dele wrote: *Grant repaid.* Ruth looked at her card for a long time and wrote: *We opened it, and nobody noticed any difference.*
>
> Marek wrote: *We built an ordinary boat.*
>
> When the cards were on the wall, the room went quiet. Then Tom read Pryce's card aloud and said, "If the 07:10 doesn't go, his people lose a day's pay. That's the thing, isn't it? Whether it goes."
>
> It took two hours and one raised voice to reach four words: **Every crossing, dependable.**
>
> Marek objected. "That says nothing about emissions."
>
> "The boats are electric," said Nadia. "That part is decided. What happens when your hull design saves six percent of energy and takes longer to repair?"
>
> Marek was quiet. "Then I suppose it loses," he said, not happily.
>
> That was how she knew the words worked. They could make someone lose.
>
> Sam stayed behind. "Dependable for who?" they asked. "Passengers. Fine. And the people who make it dependable?"
>
> Nadia did not have an answer, and said so. She wrote the question on a fresh card and pinned it beside the other four words.
>
> She had a vision. She also had an engineer nursing a grievance and a crew waiting to see what the question card turned into. Both would be back.

**Check your Monday sentence.** Did it involve other people before it involved a document?

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise. Allow about 80 seconds per question.

**Question 1.** A project manager joins a predictive project after the charter has been signed. Interviews show that three department heads each believe the project's main goal is something different. What should the project manager do **first**?

- A. Send the signed charter to the department heads and ask them to reread it carefully once more.
- B. Bring the department heads together to compare their expectations against the project's purpose.
- C. Escalate to the sponsor and ask them to decide which department is right.
- D. Add all three goals to the scope so that no department is disappointed.

**Question 2.** During a sprint review, a developer says, "I have finished every item I was given, but I have no idea what this product is supposed to achieve." Who is **accountable** for communicating the Product Goal?

- A. The product owner
- B. The project sponsor
- C. The Scrum Master
- D. The developers as a group

**Question 3.** Halfway through a hybrid project, a new law makes one of the main intended benefits impossible to achieve. What should the project manager do?

- A. Continue delivery, because the baselines are already approved and remain binding.
- B. Rewrite the vision and tell the team at the next stand-up and record it in the log.
- C. Close the project and release the team.
- D. Assess the impact on the vision and benefits, and review options with the sponsor and key stakeholders.

**Question 4. (Choose two.)** A project manager wants to check whether stakeholders truly share the vision. Which two actions give the most reliable evidence?

- A. Ask each stakeholder to explain the vision in their own words.
- B. Ask at the end of the kickoff whether anyone disagrees.
- C. Ask stakeholders what the vision would lead them to reject.
- D. Confirm that everyone opened the email containing the vision statement.
- E. Collect signatures on the meeting attendance sheet.

**Question 5.** A team repeatedly builds features that are technically correct but do not help customers. The vision statement was agreed six months ago and is displayed on the wall. What is the **best** next step?

- A. Trace several recent priority decisions back to the vision to find where the link breaks.
- B. Replace the two developers who build most of the features.
- C. Print a larger copy of the vision and repeat it at every meeting team meeting.
- D. Add a second approval step before any feature is started.

**Question 6 (graphic-based).** A project manager asks four groups to rank what matters most about a new patient booking system (1 = most important).

| Outcome | Patients | Doctors | Finance | IT |
|---|---|---|---|---|
| Shorter waiting time | 1 | 2 | 4 | 4 |
| Fewer missed appointments | 3 | 1 | 1 | 3 |
| Lower operating cost | 4 | 4 | 2 | 2 |
| Stable, secure system | 2 | 3 | 3 | 1 |

What does the table indicate, and what should the project manager do?

- A. Patients are the end users, so adopt their ranking as the vision.
- B. Average the rankings and publish the result as the vision.
- C. Fewer missed appointments has two first places, so it is now approved.
- D. No outcome is ranked first by everyone; facilitate a discussion about the trade-offs and agree a shared priority.

### Case set (questions 7–9)

*A city library service is replacing its lending system and redesigning two branches. The system is delivered iteratively; the building work is predictive. The charter states the purpose as "a modern library". Eight months in, the architect is designing quiet study space, the product owner is prioritizing remote borrowing, and a community group, never consulted, has started a petition to keep the children's area. The sponsor has just been replaced.*

**Question 7.** What is the most likely root cause of the divergence?

- A. The building and system teams use different delivery approaches.
- B. The stated purpose is too vague to guide trade-offs and was not shaped with everyone affected.
- C. The product owner has too much authority.
- D. The new sponsor has not yet signed the charter of the replacement project.

**Question 8.** What should the project manager do about the community group?

- A. Treat the petition as a communication issue and publish a press release.
- B. Refer the group to the architect, since the concern is about the building alone.
- C. Wait until the petition is formally submitted.
- D. Engage the group to understand its needs and include it in revisiting the vision.

**Question 9.** With a new sponsor in place, which action best keeps the vision current?

- A. Let the sponsor write a new vision alone, as the role's authority allows.
- B. Ask the sponsor to endorse the existing statement to avoid reopening decisions.
- C. Present the vision, its assumptions and the open disagreements to the sponsor, and revalidate them together with key stakeholders.
- D. Freeze the building work and the backlog until the sponsor's first quarterly review so that nothing can diverge before the sponsor has seen it.

**Question 10 (matching).** Match each situation to the best tool.

| Situation | Tool |
|---|---|
| 1. A new group needs to picture a product together | P. Ladder of inference |
| 2. One defect seems to come from a chain of causes | Q. Vision box |
| 3. Two people read opposite intentions into the same announcement | R. Team charter |
| 4. The team needs agreed rules for how to work and decide | S. Five Whys |

**Question 11.** A vision statement reads, "Deliver 14 reports and a data warehouse by March." What is the main weakness?

- A. It describes outputs and says nothing about the better future they create.
- B. It contains a date.
- C. It is too short.
- D. It was written before the plan and was therefore never tested against it.

**Question 12.** A team is asked to choose between two features and cannot tell which the vision favours. What does this indicate?

- A. The team needs more members.
- B. The sponsor should choose every feature so that there is one clear voice on what gets built.
- C. The charter should be cancelled.
- D. The vision is not yet specific enough to guide trade-offs and should be revisited with stakeholders.

**Question 13.** In a hybrid project, the hardware team and the software team have each written their own vision. What should the project manager do?

- A. Keep both, since the approaches differ.
- B. Bring the teams and key stakeholders together to agree one overarching vision with stream-specific goals.
- C. Adopt the vision of the larger team.
- D. Remove both and rely on the schedule until the two people agree to work together again.

**Question 14.** A budget cut means one intended group of users can no longer be served in the first release. What should the project manager do **first**?

- A. Remove the group from all documents.
- B. Keep the plan unchanged and hope for more funding appears before the money actually runs out.
- C. Assess the effect on the vision and benefits and take options to the sponsor and product owner.
- D. Ask the team to work unpaid hours.

**Question 15.** Which early win **best** supports a vision of "parents can rely on the school bus"?

- A. A new logo on the buses
- B. A completed requirements document signed by every user before any work
- C. A kickoff celebration
- D. One route running with live arrival times that parents confirm are accurate

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** The divergence is about purpose, so build understanding among the people who disagree. A repeats a message that already failed to create alignment. C escalates before you have tried to resolve it. D turns a vision problem into a scope problem.

**2: A.** The product owner is accountable for developing and explicitly communicating the Product Goal. The Scrum Master helps the team and organization apply Scrum, the sponsor funds and supports, and the developers contribute but do not hold this accountability.

**3: D.** A changed environment calls for impact assessment and a decision by the right people. A ignores value. B changes direction without authority or collaboration. C may turn out to be right, but not without assessment and governance.

**4: A and C.** Both require people to *use* the vision. B invites silence. D and E measure exposure and attendance, not understanding.

**5: A.** The statement exists and is visible, so the question is why it does not affect decisions. Tracing decisions shows whether the problem is the message, the interpretation or the incentives. C adds volume, B blames people without evidence, and D adds process without finding a cause.

**6: D.** The groups disagree, which is useful information. A ignores the others, C treats a count as a decision, and B produces a compromise nobody has discussed or committed to.

**7: B.** "A modern library" lets every party build its own picture, and an affected group was left out. Different approaches can share one vision (A). Nothing shows excess authority (C) or an unsigned charter being the cause (D).

**8: D.** The group is a stakeholder with a real interest. A treats a design and value problem as public relations, B hands off your responsibility and C lets opposition harden.

**9: C.** A sponsor change is a natural moment to revalidate, openly and collaboratively. B protects the statement rather than testing it, A drops the other stakeholders and D stops value delivery without reason.

**10: 1-Q, 2-S, 3-P, 4-R.**

**11: A.** A vision describes the outcome. A date does not make it weak by itself.

**12: D.** A usable vision helps people choose.

**13: B.** One destination, with goals that suit each stream.

**14: C.** Assess, then decide with those who have authority.

**15: D.** It is real, noticed by users and clearly connected to the vision.

**Score yourself:** 9–10 of the first ten, or 13 or more of all fifteen, move on. Otherwise reread the sections you missed. Below two thirds, read the lesson again tomorrow and retake the questions from memory of the principles, not of the letters.

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** build the vision with people, use it in decisions, check that it is still true, and when people diverge, find out why.

| Enabler | Remember |
|---|---|
| 1.1 Ensure | Co-create; private answers first; test by asking what it would reject |
| 1.2 Promote | Short phrase; put it where decisions happen; act on it; show early wins |
| 1.3 Keep current | Revalidate at meaningful moments; EAT; sponsor and governance; explain changes |
| 1.4 Root cause | Listen first; message, interpretation, application; ladder of inference; Five Whys |

**Flashcards**

| Front | Back |
|---|---|
| What does the charter do that a vision does not? | Formally authorizes the project and the project manager |
| Output or outcome: "a new app"? | Output |
| Who is accountable for the Product Goal in Scrum? | The product owner |
| Who writes the team charter? | The team |
| Schein's three layers? | Artifacts, espoused values, basic underlying assumptions |
| First move when stakeholders see different goals? | Bring them together and surface the differences |
| Three places a vision can break? | Message, interpretation, application |

### Go further (free)

- The Scrum Guide: <https://scrumguides.org>
- Manifesto for Agile Software Development and its principles: <https://agilemanifesto.org>
- PMP Examination Content Outline, July 2026: available from PMI at <https://www.pmi.org>

---

<!-- nav -->
Previous: [Chapter 6: AI and sustainability](../PART1%20-%20FOUNDATIONS/Chapter6_%20AI%20and%20sustainability.md) | [Contents](../README.md) | Next: [Task 2: Manage conflicts](Task2_%20Manage%20conflicts.md)
<!-- /nav -->

*PMP and PMBOK are registered marks of the Project Management Institute, Inc. This book is independent and is not endorsed by PMI. The story, its characters and all practice questions are fictional and original.*
