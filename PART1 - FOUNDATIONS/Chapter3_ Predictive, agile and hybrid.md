![Chapter 3: Predictive, agile and hybrid](../assets/pf03.svg)

# Predictive, Agile and Hybrid

**Foundations, Chapter 3** | Reading time: about 20 minutes

About four questions in ten assume predictive work and six in ten agile or hybrid. Before answering any scenario, notice which world you are in. The best action in one can be a mistake in another.

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### The spectrum

| Approach | Requirements | Delivery | Change |
|---|---|---|---|
| Predictive | Defined early | Usually once | Controlled |
| Iterative | Refined by repetition | One result, improved | Expected between rounds |
| Incremental | Delivered in parts | Several usable pieces | Planned by part |
| Adaptive (agile) | Emerge | Frequent increments | Welcomed and reprioritized |
| Hybrid | Differ by part | Mixed | Routed by part |

**The deciding question:** how well can we know what is wanted and how to build it, and how costly is it to change our minds?

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Low uncertainty,<br/>costly change"] --> P["Predictive"]
    B["High uncertainty,<br/>cheap change,<br/>fast feedback"] --> G["Agile"]
    C["Both, in<br/>different parts"] --> H["Hybrid"]:::key
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

### Predictive essentials

Plan, approve baselines, execute, compare actual with plan and control change.

| Strength | Cost |
|---|---|
| Clear commitments | Late feedback |
| Suits regulation and physical build | Change is expensive |
| Coordinates many parties | Early estimates carry hidden assumptions |

Key artifacts: charter, project management plan, work breakdown structure, schedule and cost baselines, registers and logs.

### The agile idea

In 2001 a group of software practitioners published the **Manifesto for Agile Software Development**. It values individuals and interactions, working software, customer collaboration and responding to change, while still seeing value in processes and tools, documentation, contracts and plans. Its twelve principles stress early and frequent delivery, welcoming change, daily work between business and developers, motivated and trusted teams, face-to-face conversation, working product as the measure of progress, sustainable pace, technical excellence, simplicity, self-organizing teams and regular reflection.

Agile is not "no plan". It plans **more often**, at several horizons.

### Scrum

Scrum rests on **transparency, inspection and adaptation**, and on the values of commitment, focus, openness, respect and courage.

| Element | Detail |
|---|---|
| Sprint | A fixed-length cycle of one month or less |
| Sprint Planning | Why this sprint matters, what can be done, how |
| Daily Scrum | 15 minutes for the Developers to adapt their plan |
| Sprint Review | Inspect the increment with stakeholders; adapt the backlog |
| Sprint Retrospective | Improve how the team works |

| Artifact | Its commitment |
|---|---|
| Product Backlog | Product Goal |
| Sprint Backlog | Sprint Goal |
| Increment | Definition of Done |

The Daily Scrum is not a status report to a manager. Only the Product Owner may cancel a Sprint, when its goal becomes obsolete.

### Kanban

| Practice | Effect |
|---|---|
| Visualize the work | Everyone sees it |
| Limit work in progress | Finishing beats starting |
| Manage flow | Watch cycle time and bottlenecks |
| Make policies explicit | Shared rules |
| Use feedback | Regular review |
| Improve by experiment | Small changes |

Kanban needs no fixed iterations and can start from the way work is done now. It suits support and continuous demand.

### Other names you will meet

| Name | In a line |
|---|---|
| Extreme Programming (XP), Kent Beck | Engineering practices: pairing, test-first, continuous integration |
| Lean | Remove waste, deliver value |
| SAFe (Scaled Agile Framework) | Coordinates many agile teams |
| LeSS, Scrum of Scrums | Other ways to coordinate several teams |
| Disciplined Agile | PMI's toolkit for choosing a way of working |
| Scrumban | Scrum rhythm with Kanban flow |

### Agile estimating and planning

| Tool | Use |
|---|---|
| User story | A need from a user's view |
| Story points | Relative size |
| Planning poker | Independent estimates, then discussion |
| Velocity | Points completed per iteration |
| Burndown and burnup | Progress |
| Release plan and roadmap | Longer horizon |

### Team traits

Effective agile teams are small, stable and **cross-functional**, with **T-shaped** people who have depth in one skill and useful breadth. **Self-organizing** or self-managing teams choose how to do the work, within goals and guardrails.

### Hybrid

A hybrid deliberately combines approaches.

| Pattern | Example |
|---|---|
| By component | Hardware predictive, software agile |
| By phase | Agile discovery, predictive construction |
| Wrapped | Agile teams inside stage gates and fixed funding |

A sound hybrid names **integration points**, decision rules and one view of status.

### Choosing and tailoring

| Ask about | Questions |
|---|---|
| Product | Can it be delivered in usable pieces? How safe must it be? |
| Uncertainty | Are needs and technology known? |
| Stakeholders | Can they give frequent feedback? |
| Organization | Do funding, contracts and culture support it? |
| Team | Experience, size, location |

**Tailoring** adapts approach, processes and artifacts. It is expected, and it is not the same as skipping what is required.

### The same event in three worlds

| Event: a new request | Likely response |
|---|---|
| Predictive | Assess impact; change control; update baselines |
| Agile | Add to the backlog; product owner prioritizes |
| Hybrid | Decide which part it touches, then use that route and check interfaces |

### Life cycle pictures

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    subgraph Predictive
    A["Requirements"] --> B["Design"] --> C["Build"] --> D["Test"] --> E["Deliver"]
    end
```

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    subgraph Agile
    I["Increment 1"] --> J["Feedback"] --> K["Increment 2"] --> L["Feedback"] --> M["Increment 3"]:::key
    end
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

### Contracts and funding shape the approach

An approach must fit how money and agreements work. A fixed price for a fixed specification leaves little room to learn. Capped time and materials, or a price per increment, allows adjustment. Annual budgets may force early estimates even in agile work. When the contract and the way of working disagree, the contract usually wins the argument late in the project, so settle it early.

### Common misunderstandings

| Claim | Better |
|---|---|
| Agile means no dates | Timeboxes are fixed; scope flexes; forecasts are given as ranges |
| Predictive means no change | Change is allowed and controlled |
| Hybrid means do a bit of everything | It means a designed combination with clear rules |
| Stand-ups make a team agile | Frequent delivery and real adaptation do |
| Agile suits every project | It suits some conditions better than others |

### Scaling

With several teams, the problem moves from the work inside a team to the work between teams: dependencies, a shared backlog or goals, integration and a common definition of done. Add as little coordination as will solve the problem.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Check yourself

**Question 1.** Requirements are unclear and users can review every two weeks. Which approach fits best?

- A. Predictive
- B. Adaptive
- C. No planning
- D. A single release after two years

**Question 2.** Which is the Scrum Master's concern?

- A. Ordering the backlog items
- B. Writing all the code
- C. Approving the budget for it
- D. The team's effectiveness and removal of impediments

**Question 3.** What is the commitment of the Increment?

- A. Definition of Done
- B. Sprint Goal
- C. Product Goal
- D. Project charter document

**Question 4.** A support team receives unpredictable requests daily. What may suit them?

- A. A five-year baseline set at the start
- B. A large phase gate
- C. Kanban with limits on work in progress
- D. One annual release

**Question 5.** Who may cancel a Sprint?

- A. Any developer
- B. The Product Owner
- C. The customer's accountant
- D. Nobody

**Question 6.** A bridge is built predictively and its toll app in iterations. This is:

- A. Purely agile
- B. A portfolio
- C. Operations
- D. Hybrid

**Question 7.** Which statement about agile is correct?

- A. It plans at several horizons and revises often.
- B. It has no planning.
- C. It forbids documentation.
- D. It fixes all scope at the start so that no change is needed.

**Question 8.** The main purpose of limiting work in progress is to:

- A. Keep people idle
- B. Hide bottlenecks
- C. Improve flow and finishing
- D. Increase the number of items started

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: B.** Uncertainty plus fast feedback favours adaptation.

**2: D.** That is the accountability.

**3: A.** The Definition of Done.

**4: C.** Flow suits continuous demand.

**5: B.** Only the Product Owner.

**6: D.** Approaches differ by component.

**7: A.** Planning is continual.

**8: C.** Less in progress means shorter cycle times.

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** match the approach to uncertainty and cost of change, and read which approach a question assumes before answering it.

| Front | Back |
|---|---|
| Scrum pillars? | Transparency, inspection, adaptation |
| Three artifacts and commitments? | Product Backlog and Product Goal; Sprint Backlog and Sprint Goal; Increment and Definition of Done |
| Kanban's key limit? | Work in progress |
| Hybrid needs? | Integration points and decision rules |

<!-- nav -->
Previous: [Chapter 2: Organizations and roles](Chapter2_%20Organizations%20and%20roles.md) | [Contents](../README.md) | Next: [Chapter 4: Principles and performance domains](Chapter4_%20Principles%20and%20performance%20domains.md)
<!-- /nav -->
