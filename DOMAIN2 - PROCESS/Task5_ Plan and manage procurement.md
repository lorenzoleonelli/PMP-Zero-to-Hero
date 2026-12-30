![Task 5: Plan and manage procurement](../assets/d2t05.svg)

# Plan and Manage Procurement

**Domain II: Process, Task 5** | Reading time: about 35 minutes, plus 30 minutes of practice

When you buy instead of build, you do not hand over the responsibility. You exchange one kind of management for another, governed by a document that will be read most carefully on the worst day.

---

![STORY - FICTION](../assets/story.svg)

## The situation

> *The Crossing, episode 13: Twelve percent under*
>
> Three shipyards bid. Kallsen came in close to the estimate. A consortium came in above it. Brannoch Marine came in twelve percent under, with a delivery date two months early.
>
> Dele was visibly moved.
>
> Brannoch wanted a fixed price. Their tender ran to eighty pages, seventy of them excellent. Page seventy-four excluded "integration of client-supplied digital systems" and page seventy-six priced changes at a day rate that Leo, who read it because nobody else would, described as "like a lawyer, but for welding".
>
> The battery pack had its own problem. Only two suppliers could certify a marine system of that size, and one of them had just told Marek, informally, that its order book was closing in March.
>
> "Twelve percent," said Dele. "That's our contingency back."
>
> "It's their price for the thing they've described," said Nadia. "I'm not sure they've described our boat."

**Before you read on:** what would you examine before accepting the lowest bid?

---

![LESSON - EXAM CONTENT](../assets/lesson.svg)

## Lesson

### What the exam tests

| # | Enabler | The question behind it |
|---|---|---|
| 5.1 | Plan procurement | What do we buy, and how? |
| 5.2 | Execute a procurement management plan | Are we following it? |
| 5.3 | Select preferred contract types | Who carries which risk? |
| 5.4 | Evaluate vendor performance | Is the supplier delivering? |
| 5.5 | Verify objectives of the agreement are met | Did we get what we bought? |
| 5.6 | Participate in agreement negotiations | What can you contribute at the table? |
| 5.7 | Determine a negotiation strategy | What do we want, concede and refuse? |
| 5.8 | Manage suppliers and contracts | How do we run the relationship? |
| 5.9 | Plan and manage the procurement strategy | What is the overall approach? |
| 5.10 | Develop a delivery solution | How will bought parts become a working whole? |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Make or buy"] --> B["Strategy and<br/>documents"]
    B --> C["Invite and<br/>evaluate bids"]
    C --> D["Negotiate and<br/>award"]:::key
    D --> E["Manage performance<br/>and changes"]
    E --> F["Accept and close"]
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

---

### 5.1 and 5.9 Plan procurement and its strategy

#### Make or buy

| Consider | Favours making | Favours buying |
|---|---|---|
| Capability | We have it | We lack it |
| Capacity | People free | Overloaded |
| Strategic importance | Core to us | Commodity |
| Control and confidentiality | Essential | Less critical |
| Risk | We can manage it | Supplier manages it better |
| Cost over the life | Lower | Lower |

**Worked example.** Renting equipment costs 200 a day. Buying costs 12,000 plus 50 a day to run. Break-even: 200d = 12,000 + 50d, so d = **80 days**. Above 80 days, buy; below, rent.

#### Procurement documents

| Document | Use |
|---|---|
| Statement of work (SOW) | What is to be supplied |
| Terms of reference | Often used for services |
| Request for information (RFI) | Learn what the market offers |
| Request for quotation (RFQ) | Price for a well-defined item |
| Request for proposal (RFP) | Invite solutions to a need |
| Invitation for bid | Formal price competition |

The **procurement strategy** states the delivery method, the contract type and the phasing. The **procurement management plan** states how procurement will be run: roles, schedule, evaluation criteria, approval, risk and measures.

Involve your procurement and legal specialists. The project manager seldom has authority to sign contracts.

---

### 5.3 Select contract types

The central question: **who bears the risk of cost overrun?**

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["<b>Fixed price</b><br/>seller carries more risk"] --- B["<b>Time and materials</b><br/>shared, buyer must cap"] --- C["<b>Cost reimbursable</b><br/>buyer carries more risk"]
```

| Type | How it pays | Use when |
|---|---|---|
| Firm fixed price (FFP) | Set price | Scope is clear and stable |
| Fixed price incentive fee (FPIF) | Price adjusted by performance, with a ceiling | Clear scope, incentive wanted |
| Fixed price with economic price adjustment | Fixed, adjusted for defined indices | Long contracts exposed to inflation or currency |
| Cost plus fixed fee (CPFF) | Costs plus set fee | Scope uncertain, such as research |
| Cost plus incentive fee (CPIF) | Costs plus fee that varies with performance | Uncertain scope, shared incentive |
| Cost plus award fee (CPAF) | Costs plus fee judged by the buyer | Quality judged qualitatively |
| Time and materials (T&M) | Rates and materials | Small or urgent work; set a ceiling |

A **purchase order** buys standard items.

#### Incentive arithmetic

Target cost 100,000. Target fee 10,000. Sharing ratio 80/20 (buyer/seller). Actual cost 90,000.

- Saving = 10,000
- Seller's share = 20% = 2,000
- Fee = 10,000 + 2,000 = **12,000**
- Buyer pays 90,000 + 12,000 = **102,000**

If actual cost were 110,000: fee = 10,000 − 2,000 = 8,000; price 118,000.

#### Point of total assumption

In FPIF, above a certain cost the seller bears every further unit:

> **PTA = (Ceiling price − Target price) / Buyer's share ratio + Target cost**

Target cost 100,000, target price 110,000, ceiling 126,000, buyer's share 0.8: PTA = 16,000 / 0.8 + 100,000 = **120,000**.

#### Contracting in adaptive work

Options include time and materials with a cap, fixed price per increment, a master agreement with short statements of work, and early-termination clauses that let the buyer stop when enough value has been delivered.

---

### Selecting a supplier

Set criteria and weights **before** reading bids.

| Criterion | Weight | Supplier A | Supplier B |
|---|---|---|---|
| Technical approach | 0.35 | 4 | 3 |
| Experience | 0.20 | 4 | 2 |
| Life-cycle cost | 0.30 | 3 | 5 |
| Delivery capacity | 0.15 | 4 | 3 |
| **Score** | | **3.70** | **3.35** |

| Method | Basis |
|---|---|
| Lowest price | Standard items |
| Quality and cost based | Both weighted |
| Quality only | Specialist work |
| Sole source | One supplier chosen, with justification |
| Single source | Only one, or a preferred partner |

A **bidder conference** gives all bidders the same information. An **independent cost estimate** tests whether bids are reasonable. A bid far below it may mean the scope was misunderstood.

---

### 5.6 and 5.7 Negotiate

| Step | Content |
|---|---|
| Know your objectives | Must, would like, will concede |
| Know your BATNA | What you do if no agreement |
| Understand theirs | Pressures, capacity, interests |
| Choose a strategy | Usually collaborative for long relationships |
| Prepare the facts | Estimates, market data, performance |
| Agree and record | Clear terms; nothing left to memory |

The project manager contributes knowledge of scope, schedule, interfaces and acceptance, even when procurement leads. A good agreement is one both sides can perform. A supplier forced to lose money will recover it through changes or cut corners.

Key clauses to understand: scope and exclusions, acceptance, payment, change, warranties, liability and penalties, intellectual property, confidentiality, data protection, termination, and dispute resolution.

---

### 5.2 and 5.8 Execute and manage

- Hold a kick-off and confirm understanding
- Name one point of contact for formal instructions
- Meet on an agreed rhythm; keep records
- Pay against verified milestones
- Handle changes **in writing, through the contract's change process**
- Integrate supplier dates into your schedule
- Manage supplier risks in your register

An informal instruction can create a **constructive change** and a later claim. A **claim** is a disputed change or payment; settle by negotiation where possible, then as the contract provides, often mediation or arbitration.

---

### 5.4 and 5.5 Evaluate performance and verify objectives

| Measure | Example |
|---|---|
| Schedule | Milestones met |
| Quality | Defects at inspection, rework |
| Cost | Spend against price and changes |
| Responsiveness | Time to answer issues |
| Compliance | Safety, legal, data |

Methods include inspections, audits, performance reviews, test results and site visits. A **procurement audit** reviews the process to learn for next time.

Closure: verify deliverables are accepted, warranties and documents received, claims settled, final payment made, retention released when due and the contract formally closed. Capture supplier performance for future selection.

**Termination:** *for cause* when the other party fails materially; *for convenience* when the contract permits the buyer to end it, usually paying for work done. Seek legal advice.

---

### 5.10 Develop a delivery solution

Bought parts must work together.

| Question | Answer in the plan |
|---|---|
| Who integrates? | Named party |
| Where are the interfaces? | Specifications in each contract |
| When is it tested together? | Integration milestones |
| Who fixes faults between suppliers? | Responsibility clause |
| How is it supported? | Warranty and service terms |

A gap between two contracts belongs to the buyer unless a contract says otherwise.

---

### The procurement cycle in detail

| Step | Output |
|---|---|
| Identify need | Make-or-buy decision |
| Plan | Strategy, plan, statement of work, criteria |
| Solicit | Documents issued, questions answered |
| Evaluate | Scores, clarifications, due diligence |
| Negotiate | Agreed terms |
| Award | Signed contract |
| Administer | Performance, payments, changes |
| Close | Acceptance, settlement, records |

**Due diligence** checks that a supplier is what it claims: financial health, references, capacity, certifications, security and legal standing.

### A statement of work that works

| Include | Because |
|---|---|
| Objectives and context | Sellers can propose sensibly |
| Deliverables and quantities | Defines what is bought |
| Standards and acceptance tests | Defines when it is done |
| Interfaces and dependencies | Prevents gaps |
| Schedule and milestones | Links payment to progress |
| Buyer's obligations | Your lateness can cause their claim |
| Exclusions | Prevents assumptions |

The buyer's obligations are often forgotten. If you promise access, data or approvals by a date, put them on your own schedule.

### Fairness and ethics

Treat bidders equally: same information, same deadline, criteria applied as published. Declare conflicts of interest and step back where needed. Do not accept gifts that could influence a decision. Keep confidential information confidential. PMI's Code of Ethics and Professional Conduct expects responsibility, respect, fairness and honesty.

### Incentives that backfire

| Incentive | Possible side effect |
|---|---|
| Bonus for early delivery | Corners cut unless quality gates hold payment |
| Penalty per defect found | Arguments about what counts |
| Payment per hour | Little reason to be efficient |
| Payment only at the end | Cash pressure and higher price |

Balance speed, quality and cooperation. Pay on verified outcomes where you can.

### Managing the relationship

| Practice | Purpose |
|---|---|
| Joint risk register for shared risks | Early warning |
| Regular working meetings | Small problems surface |
| Clear escalation on both sides | Disputes do not fester |
| Fair and prompt payment | Trust and priority |
| Performance scorecard | Facts, not impressions |

A supplier is also a stakeholder. Engage them as one, while keeping formal matters formal.

### When a dispute arises

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Segoe UI, Arial','primaryColor':'#FFFFFF','primaryBorderColor':'#009688','primaryTextColor':'#212121','secondaryColor':'#EEEEEE','secondaryBorderColor':'#9E9E9E','tertiaryColor':'#FAFAFA','tertiaryBorderColor':'#BDBDBD','lineColor':'#757575','textColor':'#212121','edgeLabelBackground':'#FFFFFF','clusterBkg':'#FAFAFA','clusterBorder':'#BDBDBD','xyChart':{'plotColorPalette':'#616161,#009688'}}}}%%
flowchart LR
    A["Facts and contract"] --> B["Direct negotiation"] --> C["Escalation"] --> D["Mediation"] --> E["Arbitration or court"]:::key
    classDef key fill:#009688,stroke:#009688,color:#FFFFFF
```

Each step costs more and leaves less control to the parties. The contract may set the order.

### Procurement in a hurry

Emergencies may permit faster procedures, but not unrecorded ones. Use the organization's emergency route, document the justification, cap the value and duration and return to the normal process afterwards.

---

### Procurement in depth: reading a bid critically

A low price can be excellent value or a warning. Check in this order.

| Check | Question |
|---|---|
| Compliance | Did they answer everything asked? |
| Scope | What do the exclusions and assumptions remove? |
| Change pricing | What will extras cost? |
| Capacity | Can they do it when promised? |
| References | Have they delivered similar work? |
| Financial health | Will they survive the contract? |
| Life-cycle cost | What will running and maintaining cost? |

Where bids rest on different assumptions, issue clarification questions to all bidders and allow revised prices under the procurement rules. Never negotiate one bidder's price down using another's confidential offer.

### Weighted evaluation traps

Weights set after reading bids can be bent toward a favourite. Scores given without written reasons cannot be defended. A criterion that everyone passes adds nothing. Separate pass or fail requirements, such as a mandatory certificate, from scored ones, so that a high score elsewhere cannot compensate for a missing essential.

### Agile contracting more closely

| Arrangement | How it works | Watch for |
|---|---|---|
| Master agreement plus short orders | General terms once; small statements of work | Admin if orders are very small |
| Capped time and materials | Rates up to a limit | Buyer must actively steer |
| Fixed price per increment | Each increment priced | Defining "done" for each |
| Shared pain and gain | Over and under runs split | Needs trust and open books |
| Money for nothing, change for free | Buyer may stop early for a fee, or swap items of equal size | Requires clear sizing |

The last two names appear in agile literature, associated with Jeff Sutherland's writing on contracts.

### Managing several suppliers

Where suppliers depend on each other, hold a joint integration meeting, publish a shared schedule and make each contract require cooperation and timely information. Name the integrator. If it is your own team, budget the time for it.

### Warning signs of supplier trouble

| Sign | What to do |
|---|---|
| Key staff replaced without notice | Check contract terms; ask for a handover plan |
| Invoices ahead of progress | Verify against milestones before paying |
| Vague status reports | Ask for evidence; visit |
| Requests for early payment | Consider financial risk; involve finance |
| Rising number of change claims | Review clarity of scope together |

### The project manager's limits

You can steer, record, verify and recommend. You usually cannot amend a contract, waive a right or commit money unless that authority has been delegated to you. When a supplier asks "can you just approve it?", know the answer before you are asked.

---

### Judgement drills: procurement

**The friendly favour.** A supplier offers you event tickets during evaluation. Decline, and report it as your organization requires. Even the appearance of influence can undo the award.

**The extra question.** A bidder asks for clarification by telephone. Answer through the formal channel and share the answer with all bidders, without revealing what is confidential to the one who asked.

**The signature request.** A supplier sends a change order and asks you to sign today so work can continue. If you lack authority, say so and route it to who has it, stating the deadline and consequence.

**The perfect but late.** A supplier's quality is excellent and deliveries are always a week late. Review the pattern with them, look for the cause, including your own approvals, and agree a measurable recovery. Use contract remedies if it persists.

**The sole expert.** Only one firm can maintain an old system. Record the dependency as a risk, negotiate service terms and knowledge access, and plan the path away from it.

**The free start.** A supplier offers to begin before the contract is signed. It creates unclear rights and obligations. Wait, or use an authorized interim agreement with a stated limit.

**The missing documents.** Equipment arrives and works, but certificates and manuals do not. Delivery is not complete. Withhold acceptance or the related payment as the contract permits, and agree a date.

---

### Extended example: from need to closed contract

A school trust wants new heating controls in five buildings.

**Make or buy.** No in-house skill to design or install, so buy. Keep monitoring in-house, which shapes the requirement: the system must give the trust its own access to data.

**Strategy.** One supplier for design and installation, to avoid a gap between them. Fixed price, because the buildings are surveyed and the need is stable. A separate three-year support agreement.

**Documents.** A request for proposal, since suppliers may solve it in different ways. It states the outcomes, the data access requirement, working hours around lessons, safeguarding rules for people on site and the acceptance tests.

**Evaluate.** Criteria and weights are published. A mandatory requirement, pass or fail, is that staff on site hold the required safeguarding checks. The cheapest bid fails it.

**Negotiate.** The preferred bidder wants half on order. The trust offers 15% on order, payments per building on acceptance and 5% retained until the first heating season ends. Both can live with that.

**Manage.** In building three the installer finds asbestos. The contract states that unknown hazards are a change. The supplier gives written notice, the trust's specialist confirms, and a variation is approved by the person with authority.

**Verify and close.** Each building is tested against the acceptance tests in cold weather where possible. Documents, training and data access are checked. The retention is released after the season, the supplier's performance is recorded and the support agreement takes over.

---

### Case walkthrough: the website and the hosting

*A college buys a website design from one firm and hosting from another. The design is paid fixed price. Pages load slowly at enrolment, and each supplier blames the other.*

**Contracts.** Neither states a performance requirement for the two together. The gap is the college's.

**Manage.** Bring both suppliers to one technical session with measurements. Agree the cause.

**Negotiate.** Change the design firm's contract if optimization is needed, and the hosting tier if capacity is. Record both in writing.

**Learn.** Future statements of work carry measurable performance, interface responsibilities and a named integrator.

### Commonly confused

| Pair | The difference |
|---|---|
| RFP and RFQ | Asks for a solution, against a price |
| Sole source and single source | Only one capable supplier or a deliberate choice; terms are used variously, so read the scenario |
| Fixed price and cost reimbursable | Seller's risk, against buyer's risk |
| Termination for cause and for convenience | Breach, against buyer's choice |
| Acceptance and closure | Deliverable approved, against contract formally ended |

### Worked scenarios

**Scenario A.** *A supplier is late and your team member tells them to "skip testing to catch up".* Withdraw the instruction through the authorized channel and record it. Then agree a recovery plan.

**Scenario B.** *Scope is uncertain and the sponsor wants a firm fixed price.* Explain that sellers will add a premium or dispute changes. Suggest phasing: a paid discovery first, then a fixed price for what is defined.

**Scenario C.** *A supplier's delivery does not meet the contract.* Document it against the terms, notify formally and seek correction before stronger remedies.

---

### Predictive, agile and hybrid at a glance

| | Predictive | Agile | Hybrid |
|---|---|---|---|
| Common contracts | Fixed price | Capped T&M, per-increment | By part |
| Control | Milestones and acceptance | Frequent acceptance, ability to stop | Integration milestones |
| Relationship | Formal | Collaborative, shared backlog | Both |

### Exam traps and reliable instincts

| When the scenario shows... | Lean toward... | Be suspicious of... |
|---|---|---|
| Clear scope | Fixed price | Cost plus |
| Unclear scope | Cost reimbursable or capped T&M | Firm fixed price |
| A supplier problem | Checking the contract and talking | Legal action first |
| Changes agreed verbally | Written change through the process | Carrying on |
| A very low bid | Confirming understanding of scope | Immediate award |

---

![STORY CONTINUED - FICTION](../assets/after.svg)

## What happened next

> *The Crossing, episode 13: Page seventy-four*
>
> Nadia did not reject Brannoch. She asked all three yards the same nine written questions and gave them ten days.
>
> Kallsen's answers changed little. Brannoch's changed a great deal. "Integration" turned out to mean that the yard would install nothing that sent data, which included the passenger counters, the battery monitor and, arguably, the radar.
>
> Re-priced to the same boat, Brannoch was one percent above Kallsen and no longer two months early. The weighted scores, fixed before the envelopes were opened, put Kallsen first.
>
> "One percent," said Dele, mourning twelve.
>
> The hulls went fixed price, with payments on milestones and a named clause on who fixed faults between the yard's wiring and Ffion's feed. The currency clause took a week of argument. The batteries went first, ahead of the hulls, to the supplier with the closing order book: a reservation fee, refundable until month eight.
>
> Nadia asked Marek to sit in the negotiation for the specification and to say nothing about price.
>
> He lasted nearly an hour.

**Check your answer.** Check that each bid priced the same scope, the exclusions, change rates, capacity and life-cycle cost, against criteria set beforehand.

---

![PRACTICE QUESTIONS](../assets/practice.svg)

## Practice

Choose one answer unless the question says otherwise.

**Question 1.** Scope is well defined and stable, and the buyer wants to limit cost risk. Which contract fits?

- A. Cost plus fixed fee
- B. Time and materials with no ceiling
- C. Firm fixed price
- D. Cost plus award fee

**Question 2.** In which contract type does the buyer usually carry the **greatest** cost risk?

- A. Cost plus fixed fee
- B. Firm fixed price
- C. Fixed price incentive fee
- D. Purchase order

**Question 3.** Target cost 200,000, target fee 20,000, share 70/30 (buyer/seller), actual cost 180,000. What is the seller's fee?

- A. 14,000 in total
- B. 26,000
- C. 34,000
- D. 20,000

**Question 4.** Leasing costs 500 a week. Buying costs 8,000 plus 100 a week. After how many weeks do costs break even?

- A. 16 days
- B. 13
- C. 25
- D. 20

**Question 5.** A supplier says a team member asked for extra work and now wants payment. What should have happened?

- A. The team should have accepted all requests informally and settled the price afterwards.
- B. Changes should have gone in writing through the contract's change process by someone authorized.
- C. The supplier should never talk to the team.
- D. Payment should be refused without review.

**Question 6 (graphic-based).**

| Criterion | Weight | X | Y |
|---|---|---|---|
| Quality | 0.6 | 5 | 3 |
| Price | 0.4 | 2 | 5 |

Which supplier scores higher?

- A. Y, with 4.2
- B. They tie
- C. Y, with 4.0
- D. X, with 3.8

**Question 7.** A buyer wants to learn what solutions exist before writing requirements. Which document?

- A. Purchase order
- B. Request for information
- C. Invitation for bid document
- D. Contract amendment

**Question 8.** One bid is far below the independent estimate and the others. What should be done **first**?

- A. Award it immediately.
- B. Reject it without contact as not credible.
- C. Confirm that the bidder has understood the scope and can perform.
- D. Ask all others to match it.

### Case set (questions 9–11)

*A city is buying electric buses from one supplier and chargers from another. Neither contract mentions compatibility. Delivery is in stages over a year. The first bus will not charge on the first charger.*

**Question 9.** What does this reveal?

- A. The buses are certainly defective.
- B. The charger supplier is certainly at fault.
- C. The contract type must be cost plus.
- D. Interface responsibility was not defined.

**Question 10.** What should the project manager do **first**?

- A. Gather technical facts with both suppliers to find the cause.
- B. Withhold all payments to both.
- C. Terminate both contracts.
- D. Ask drivers to find a workaround until the next release.

**Question 11.** What should later orders include?

- A. Fewer acceptance tests because increments are tested
- B. A clear interface specification, integration testing and responsibility for faults
- C. Verbal agreements
- D. No delivery dates written into the agreement, so both stay flexible

**Question 12. (Choose two.)** Which are needed before closing a procurement?

- A. Deliverables verified and accepted
- B. A new request for proposal
- C. Claims and payments resolved
- D. The supplier's next bid
- E. Deletion of records

**Question 13.** A long contract is exposed to steel price swings. Which option helps manage that?

- A. Purchase order with no terms and agree them by email later
- B. Removing the price
- C. Fixed price with economic price adjustment tied to an index
- D. Paying entirely in advance

**Question 14.** A supplier repeatedly misses quality targets. What should the project manager do **first**?

- A. Terminate for convenience now and argue the price afterwards.
- B. Stop paying all invoices.
- C. Post complaints publicly about the supplier until performance improves.
- D. Review performance against the contract with the supplier and agree corrective action.

**Question 15 (matching).**

| Situation | Choice |
|---|---|
| 1. Standard laptops | P. Cost plus incentive fee |
| 2. Urgent short specialist help | Q. Purchase order |
| 3. Uncertain research with shared incentive | R. Request for proposal |
| 4. Need known, solution open | S. Time and materials with a ceiling |

---

![ANSWERS AND EXPLANATIONS](../assets/answers.svg)

## Answers

**1: C.** The seller carries overrun risk for clear scope.

**2: A.** The buyer reimburses actual costs.

**3: B.** Saving 20,000 × 30% = 6,000, added to 20,000.

**4: D.** 500w = 8,000 + 100w, so w = 20.

**5: B.** Authority and writing prevent disputes.

**6: B.** X = 3.0 + 0.8 = 3.8 and Y = 1.8 + 2.0 = 3.8. They tie, so the weights or another criterion need discussion.

**7: B.** An RFI explores the market.

**8: C.** Verify understanding and capability.

**9: D.** Neither contract owns compatibility.

**10: A.** Facts before blame.

**11: B.** Define the interface and test it.

**12: A and C.** Acceptance and settlement come before closure.

**13: C.** It shares index-driven risk transparently.

**14: D.** Use the contract and the relationship first.

**15: 1-Q, 2-S, 3-P, 4-R.**

---

![ONE-PAGE RECAP](../assets/recap.svg)

## Recap

**In one line:** decide what to buy, match the contract to the certainty, set criteria before bids, manage in writing and verify what you received.

| Enabler | Remember |
|---|---|
| Plan and strategy | Make or buy; documents; specialists |
| Contract types | Fixed, T&M, cost plus |
| Negotiate | Objectives, BATNA, performable terms |
| Manage | One channel, written changes |
| Verify | Accept, settle, close, record |
| Delivery solution | Own the interfaces |

**Flashcards**

| Front | Back |
|---|---|
| Least buyer cost risk? | Firm fixed price |
| PTA formula? | (Ceiling − target price) / buyer share + target cost |
| T&M protection? | A ceiling |
| Gap between contracts? | Usually the buyer's |
| Changes? | Written, authorized |

<!-- nav -->
Previous: [Task 4: Plan and manage resources](Task4_%20Plan%20and%20manage%20resources.md) | [Contents](../README.md) | Next: [Task 6: Plan and manage finance](Task6_%20Plan%20and%20manage%20finance.md)
<!-- /nav -->
