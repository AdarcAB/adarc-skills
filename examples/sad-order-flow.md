# SAD: Order flow from web shop to warehouse

*Fictional example, written with the `solution-architecture-document` skill. It is kept thin where little changes.*

| | |
|---|---|
| Status | Draft |
| Owner | Solution architect |
| Last updated | 2026-12-29 |

<!-- sad:summary -->
## Summary

Customers cannot check out when the warehouse system is slow, because the web shop waits for it. The proposal is to put a queue between the systems. The web shop then works on its own, and orders reach the warehouse within 15 minutes. The largest risk is that nobody has been given responsibility for the integration in the evenings. The steering group needs to decide who that is.

**In scope:** orders and cancellations from the web shop to the warehouse.
**Out of scope:** stock levels in the web shop, returns, and replacing the warehouse system.

<!-- sad:business -->
## 1. Business

<!-- sad:business.current -->
### Current state

A customer orders and pays in the web shop. The warehouse picks every half hour on weekdays. When the warehouse system does not answer, the checkout stops. Customer service then takes orders by phone and types them in by hand.

<!-- sad:business.target -->
### Target state

Customers can always check out, whatever the state of the warehouse system. Customer service handles only the orders that could not be delivered automatically. The change has succeeded when no checkout has failed because of the warehouse during a whole campaign.

<!-- sad:information -->
## 2. Information

<!-- sad:information.current -->
### Current state

"Order" means different things. In the web shop it is everything the customer has bought. In the warehouse it is one shipment, so one purchase can become several orders.

<!-- sad:information.target -->
### Target state

The web shop's meaning applies to **order**. The warehouse's meaning is called **shipment**.

| Information | Meaning | Master or transaction | Owned by (system) | Used by |
|---|---|---|---|---|
| Order | What the customer has bought and paid for | Transaction | Web shop | Warehouse |
| Shipment | What is packed and sent together | Transaction | Warehouse | Customer service |
| Delivery address | Address for this order only | Transaction | Web shop | Warehouse |

<!-- sad:application -->
## 3. Application

<!-- sad:application.current -->
### Current state

The web shop calls the warehouse API directly during checkout. There is no retry. Failed orders are found when the customer calls.

<!-- sad:application.target -->
### Target state

```mermaid
flowchart LR
  W[Web shop] -->|order, cancellation| Q[[Queue]]
  Q --> F[Order function]
  F -->|REST| L[Warehouse system]
  F -.->|failed messages| K[Customer service]
```

The order function translates the web shop's order to the warehouse API and detects duplicates by message ID.

**Integrations**

| ID | From | To | What is sent | Master or transaction | Internal or external | Primary or supporting | Design |
|---|---|---|---|---|---|---|---|
| INT-01 | Web shop | Warehouse system | Order and cancellation | Transaction | Internal | Primary | Queue, see D-01 and [the decision](integration-decision-order.md) |

<!-- sad:technology -->
## 4. Technology

<!-- sad:technology.current -->
### Current state

The web shop runs in Azure. The warehouse system is hosted by its supplier and is reached over the internet.

<!-- sad:technology.target -->
### Target state

Azure Service Bus, Azure Functions and Azure Key Vault are added to the existing subscription, in the same region as the web shop. Everything is described as code and deployed with the web shop's pipeline. The hosting of the warehouse system does not change.

<!-- sad:security -->
## 5. Security

<!-- sad:security.current -->
### Current state

The web shop uses a static API key to the warehouse system. It is not known when the key was last changed (Q-03). Whole orders, with name and address, are written to the log when something fails.

<!-- sad:security.target -->
### Target state

| What is protected | Threat or mistake | Protection | Remaining risk |
|---|---|---|---|
| Name and address | Is spread through logs | Only the order number is logged | Failed messages contain the address until they are handled |
| The queue | Someone sends false orders | Managed identity, only the web shop may send | Low |
| Access to the warehouse API | The key leaks | Kept in Key Vault and changed regularly | The supplier offers nothing better than a key |

<!-- sad:nfr -->
## 6. Non-functional requirements

<!-- sad:nfr.current -->
### Current state

800 orders on a normal day and 6,000 on the busiest day, according to the e-commerce manager. Neither the response time of the warehouse nor the number of failed checkouts is measured.

<!-- sad:nfr.target -->
### Target state

| ID | Requirement | Level | Why this level | Asked for by | How it is verified |
|---|---|---|---|---|---|
| NFR-01 | Time from paid order to warehouse | 15 minutes for 99% of orders per month, except during stops within NFR-03 | Picking starts every half hour (Q-02) | Warehouse | Time per order in monitoring |
| NFR-02 | Lost orders | None | Every order is paid | Finance | Count compared every night |
| NFR-03 | Longest stop in the integration | 4 hours in the daytime | Orders wait in the queue, and picking catches up the same day | Warehouse | Recovery exercise before launch |
| NFR-04 | Running cost | TBD | Must be lower than the cost of phone orders | Finance | Monthly follow-up |

NFR-03 could be one hour, but that takes someone on call every evening. The warehouse gains nothing from it, since picking stops at night.

<!-- sad:transition -->
## From current to target state

An order always goes one way, either directly or through the queue. If both were used for the same order, the warehouse could pick it twice.

| Step | What works, and for whom | Who owns the information | Way back |
|---|---|---|---|
| 1. The queue runs beside the direct call | A small share of the orders goes through the queue, chosen when the customer pays. The rest go directly. | Web shop, as today | Set the share to zero. Orders already in the queue are still delivered. |
| 2. All orders go through the queue | All customers can check out when the warehouse is down. | Web shop | As in step 1, as long as the direct call remains |
| 3. The direct call and its key are removed | As in step 2 | Web shop | None. Done only after a whole campaign without failed checkouts. |

<!-- sad:decisions -->
## Decisions, open questions and changes

### Decisions

| ID | Date | Decision | Alternatives | Why | Status |
|---|---|---|---|---|---|
| D-01 | 2026-12-29 | Queue between web shop and warehouse | Direct call with retries; file every 15 minutes | The checkout must not depend on the warehouse | Proposed |

### Open questions and assumptions

| ID | Question or assumption | Affects | Who can answer | Status |
|---|---|---|---|---|
| Q-01 | Who is responsible for the integration in the evenings? | Operations, NFR-03 | Steering group | Open |
| Q-02 | Assumption: 15 minutes is fast enough. If not, the design still holds but monitoring must be stricter. | NFR-01 | Warehouse manager | Open |
| Q-03 | When was the API key last changed, and who has it? | Security | Web shop team | Open |
| Q-04 | What does the solution cost per month at normal and peak volume? | NFR-04 | Solution architect | Open |
| Q-05 | Where does customer service see a failed order and send it again? The queue has no view made for them. | Application, D-01 | Customer service manager | Open |

### Change log

| Date | What changed | Source |
|---|---|---|
| 2026-12-29 | First draft | Interviews with e-commerce and warehouse |
