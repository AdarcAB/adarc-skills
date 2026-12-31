# SAD: <name of the solution>

| | |
|---|---|
| Status | Draft |
| Owner | <role or name> |
| Last updated | <YYYY-MM-DD> |

<!-- sad:summary -->
## Summary

<Three to six sentences: the problem, the proposed solution, what changes, the largest risk, and what needs to be decided.>

**In scope:** <...>
**Out of scope:** <...>

<!-- sad:business -->
## 1. Business

<!-- sad:business.current -->
### Current state

<How the work is done today, by whom, and what does not work.>

<!-- sad:business.target -->
### Target state

<What the business will be able to do, how the work changes, and how you will know that it succeeded.>

<!-- sad:information -->
## 2. Information

<!-- sad:information.current -->
### Current state

<The most important information, what the terms mean, which system owns it today, and where it differs.>

<!-- sad:information.target -->
### Target state

| Information | Meaning | Master or transaction | Owned by (system) | Used by |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <...> |

<!-- sad:application -->
## 3. Application

<!-- sad:application.current -->
### Current state

<The affected systems, what each one does, and how they are connected.>

<!-- sad:application.target -->
### Target state

<Which system does what after the change. Add a diagram if there are more than two or three systems.>

**Integrations**

| ID | From | To | What is sent | Master or transaction | Internal or external | Primary or supporting | Design |
|---|---|---|---|---|---|---|---|
| INT-01 | <...> | <...> | <...> | <...> | <...> | <...> | <...> |

<!-- sad:technology -->
## 4. Technology

<!-- sad:technology.current -->
### Current state

<Where it runs, environments, networks, and technical dependencies.>

<!-- sad:technology.target -->
### Target state

<Hosting, environments, deployment, monitoring, and what is reused.>

<!-- sad:security -->
## 5. Security

<!-- sad:security.current -->
### Current state

<How access, exposure and logging work today, and known weaknesses.>

<!-- sad:security.target -->
### Target state

| What is protected | Threat or mistake | Protection | Remaining risk |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

<!-- sad:nfr -->
## 6. Non-functional requirements

<!-- sad:nfr.current -->
### Current state

<Measured values where there are any. Say so if nothing is measured.>

<!-- sad:nfr.target -->
### Target state

| ID | Requirement | Level | Why this level | Asked for by | How it is verified |
|---|---|---|---|---|---|
| NFR-01 | <...> | <...> | <...> | <...> | <...> |

<!-- sad:transition -->
## From current to target state

<Remove this part, with its marker, if the change is a single switch.>

| Step | What works, and for whom | Who owns the information | Way back |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

<!-- sad:decisions -->
## Decisions, open questions and changes

### Decisions

| ID | Date | Decision | Alternatives | Why | Status |
|---|---|---|---|---|---|
| D-01 | <...> | <...> | <...> | <...> | <Proposed, decided, or replaced by D-nn> |

### Open questions and assumptions

| ID | Question or assumption | Affects | Who can answer | Status |
|---|---|---|---|---|
| Q-01 | <...> | <...> | <...> | Open |

### Change log

| Date | What changed | Source |
|---|---|---|
| <YYYY-MM-DD> | First draft | <...> |
