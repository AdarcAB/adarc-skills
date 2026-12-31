# Overview: nine integrations

*Fictional example. Written with the `integration-cube` skill from the request: "Here is a list of our integrations. Most of them go through our integration platform. Which ones are built in the wrong way?"*

**In short:** three need attention, and six should be left alone. The platform suits the scheduled transfers. The orders are the exception, both the ones that go through it as nightly files and the ones that go around it.

| Integration | Data | Party | Process | Case | Today | Problem | Proposal |
|---|---|---|---|---|---|---|---|
| Order to warehouse | Transaction | Internal | Primary | Order | Direct call | The checkout stops when the warehouse does | Queue, see [the decision](integration-decision-order.md) |
| Orders from resellers | Transaction | External | Primary | EDI order | Nightly file, one program per reseller | A lost file is noticed when the reseller calls. Each new reseller is a project. | One internal format, configuration per reseller, and a receipt for each file |
| Leavers from HR to access rights | Master | Internal | Supporting | Employee register | Weekly file | A person who has left can log in for up to a week | Send leavers the same day. Keep the weekly file for the rest. |
| Products to web shop | Master | Internal | Primary | Customer register | Nightly full load | None | Leave |
| Products to resellers | Master | External | Primary | Product catalogue | Nightly file in the industry's format | None | Leave |
| Customers to customer service | Master | Internal | Primary | Customer register | API lookup | None | Leave |
| Exchange rates | Master | External | Supporting | Exchange rate | Fetched every morning | None | Leave |
| Time reports to payroll | Transaction | Internal | Supporting | Time report | Monthly file with totals compared | None | Leave |
| Supplier invoices | Transaction | External | Supporting | Invoice | E-invoicing service | None | Leave |

## Shape

| | Internal, primary | External, primary | Internal, supporting | External, supporting |
|---|---|---|---|---|
| **Master** | 2 | 1 | 1 | 1 |
| **Transaction** | 1 | 1 | 1 | 1 |

The integrations are spread over all eight cases, with at most two in each. That does not justify a larger platform. The one in place handles files and scheduled transfers well. A queue is the only new technology needed, and both order flows can use it.

## Do first

1. **Order to warehouse.** It stops sales.
2. **Leavers.** It is a small change and an open door. The process is supporting, but the risk is not.
3. **Orders from resellers.** Start with the receipt, which is quick. Introduce the internal format with the next new reseller, and move the old ones when they change anyway.

## Leave alone

The nightly files look old-fashioned, but products change once a day and a failed run can be repeated in the morning. Replacing them with real-time messages would cost money and give nobody anything.

## Not known

- Does the reseller file contain corrections to earlier orders? If it does, the order of the files matters.
- Who owns the product information? It is assumed here that the web shop and the resellers get theirs from the same system.
