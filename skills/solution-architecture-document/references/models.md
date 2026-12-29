# Models per section and level

A menu, not a checklist. Take the model that answers the reader's question, and leave the rest.

The rows follow the levels in the EA Wave Model: contextual (steering group), conceptual (product owner), logical (architect) and physical, called implementation in the model (developer). On the physical level, include only what the architect needs to decide or hand over. The rest belongs to those who build. Work tends to move diagonally, from why to with what and from business to technology, and to come back several times.

## Business

| Level | Question | Possible models |
|---|---|---|
| Contextual | Why, and who decides? | Goals and drivers, stakeholder map, business model canvas |
| Conceptual | What must the business be able to do? | Capability map, value stream, high-level process map |
| Logical | How is the work done, and by which rules? | BPMN process, decision table, use cases or user stories |
| Physical | What has to be in place on day one? | Routines, RACI, training and rollout plan |

## Information

| Level | Question | Possible models |
|---|---|---|
| Contextual | Which information can the business not do without? | Information areas with owners, information classification |
| Conceptual | What do the terms mean? | Concept model, glossary, split into master and transaction data |
| Logical | Which facts exist, and how are they identified? | Logical data model, state diagram, rules for keys and data quality |
| Physical | What must be fixed before anyone builds? | Agreed message format, principles for mapping, migration plan |

## Application

| Level | Question | Possible models |
|---|---|---|
| Contextual | Which systems are affected, and where is the boundary? | System context diagram (C4 level 1), system list with owner and lifecycle |
| Conceptual | Which system is responsible for what? | System map, integration map, matrix of systems and capabilities |
| Logical | What do the systems promise each other? | Container diagram (C4 level 2), sequence diagram, API contract, integration pattern |
| Physical | What must those who build know? | Choice of product or service, division into deliveries, decisions with reasons (ADR) |

## Technology

| Level | Question | Possible models |
|---|---|---|
| Contextual | What is already decided? | Principles, approved technology, contracts and operating responsibility |
| Conceptual | Which kind of hosting, and how is it divided? | Hosting model, zones, recovery goals |
| Logical | How do traffic, access and failover work? | Network diagram, deployment diagram, capacity and cost estimate |
| Physical | With what? | Chosen services and service levels, environments, requirements on deployment and monitoring |

## Security

| Level | Question | Possible models |
|---|---|---|
| Contextual | What is worth protecting, and which laws apply? | Information classification, list of legal and contractual requirements |
| Conceptual | Who may do what, and where are the trust boundaries? | Roles and access, trust boundaries on the system map |
| Logical | What can go wrong? | Data flow diagram with threat model (for example STRIDE), authentication flow |
| Physical | How is it enforced and noticed? | Policies, key and certificate handling, logging and alerts |

## Non-functional requirements

| Level | Question | Possible models |
|---|---|---|
| Contextual | What does a stop or an error cost? | Consequence analysis per process |
| Conceptual | Which qualities matter most, and who asks for them? | Prioritised qualities per role (ISO/IEC 25010 can serve as a reminder list) |
| Logical | Which level is right? | Measurable requirements, service levels, cost per level |
| Physical | How do we know that it holds? | Load test, recovery exercise, dashboards |

Qualities that are easily forgotten: traceability, recoverability, ease of change, support, documentation, skills needed to maintain it, licence and running cost, lock-in, and how the solution is shut down one day.
