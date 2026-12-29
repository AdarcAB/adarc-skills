# INT-01 Order: web shop → warehouse system

*Fictional example. Written with the `integration-cube` skill from the request: "Our web shop calls the warehouse system directly when a customer places an order. When the warehouse is slow, the checkout hangs. We are on Azure. What should we do?"*

| | |
|---|---|
| Status | Proposed |
| Date | 2026-12-29 |
| Owner in operations | TBD, see open questions |

**Purpose:** a paid order in the web shop shall be picked in the warehouse the same day.

## Place in the cube

| Dimension | Answer | Reason |
|---|---|---|
| Data | Transaction | An order is an event. If it is lost, no later load repairs it. |
| Party | Internal | The company configures both systems. The warehouse system is a purchased product, so its API changes on the supplier's schedule. |
| Process | Primary | Without orders nothing is shipped. |

**Case:** Order. **What differs from the typical case:** nothing important. The message also carries the customer's address. It is needed for this delivery only, and is not used to update the customer register.

## Facts and assumptions

| | Value | Source, or assumption |
|---|---|---|
| Volume, normal and peak | 800 orders a day, 6,000 on the busiest day | E-commerce manager |
| How old the information may be | 15 minutes | Assumption. The warehouse starts picking every half hour. |
| What a stop costs | Today: customers cannot check out | Current behaviour |
| What the systems can do | Web shop: can run code when an order is paid. Warehouse: REST API, no queue support | Supplier documentation |

## Options

| Option | For | Against |
|---|---|---|
| Keep the direct call, add timeout and retry | Smallest change | The checkout still depends on the warehouse. Retries can create double orders. |
| Queue between the systems, with a small function that calls the warehouse | The checkout works when the warehouse is down. Orders wait and are sent later. | One more part to monitor. |
| File every 15 minutes | Simple, easy to rerun | The warehouse system has no file import. An order that fails is harder to single out. |

## Proposal

A queue. It removes the actual problem, that the checkout waits for the warehouse, and the volume is low enough for the simplest service level.

- **Pattern and direction:** the web shop puts the order on a queue once it is paid. A function reads the queue and calls the warehouse API.
- **Errors:** the order number is used to detect duplicates, since the same message can arrive twice. The web shop saves the order and the message to be sent in the same database transaction, so that neither exists without the other. After repeated failures the message moves to a separate queue, where customer service can see it and send it again.
- **Order of messages:** a cancellation can arrive before its order. The function then puts it back and tries later.
- **Security and contract:** managed identities instead of keys. The address is not written to logs. The message format has a version number and is owned by the web shop team.
- **Monitoring:** alert when an order has waited more than 15 minutes, and when no order has arrived for two hours in the daytime. Every night the number of orders is compared between the systems.
- **Technology:** Azure Service Bus and Azure Functions, since the company already runs on Azure. Check the current price and limits before the decision.

## Open questions

- Who is on call for the integration in the evenings, when most orders are placed?
- Does the warehouse API reject an order number that it has already received, or must the function check that?

## What would change the decision

- More systems need the order, for example finance or a customer app. Then publish and subscribe is a better choice, and Service Bus topics make that a small step.
- The web shop must show stock from the warehouse at checkout. That is a different integration, with its own place in the cube.
