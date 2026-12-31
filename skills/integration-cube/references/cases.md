# The eight cases

Each case has a name after a typical example. The examples are there to recognise the case, not to limit it.

| Case | In Swedish | Data | Party | Process |
|---|---|---|---|---|
| [Customer register](#customer-register) | Kundregistret | Master | Internal | Primary |
| [Product catalogue](#product-catalogue) | Produktkatalogen | Master | External | Primary |
| [Employee register](#employee-register) | Personalregistret | Master | Internal | Supporting |
| [Exchange rate](#exchange-rate) | Valutakursen | Master | External | Supporting |
| [Order](#order) | Ordern | Transaction | Internal | Primary |
| [EDI order](#edi-order) | EDI-ordern | Transaction | External | Primary |
| [Time report](#time-report) | Tidrapporten | Transaction | Internal | Supporting |
| [Invoice](#invoice) | Fakturan | Transaction | External | Supporting |

## Customer register

*Master, internal, primary.* Changes seldom, is read often, and several core systems need the same answer.

**Often suits:** one owning system with an API for lookups, and published changes to those who need their own copy.

**Think about**
- Which system owns the information? The others should read, not change.
- The same identity everywhere, and a routine for duplicates.
- How a receiver catches up after a stop. Published changes need a way to load everything again.
- Copies that live on after the customer has asked to be deleted.

**Common mistake:** every system may change the customer, and an integration is expected to sort it out.

## Product catalogue

*Master, external, primary.* The information leaves the company, and mistakes are seen by customers.

**Often suits:** a file or an API according to the receiver's or the industry's standard, with validation before sending.

**Think about**
- Use the industry standard where there is one.
- Check before sending. A wrong price is hard to take back.
- If something is typed by hand, cleaning may be the largest cost.
- Versions, so that receivers can move at their own pace.

**Common mistake:** one custom format per receiver, each with its own code.

## Employee register

*Master, internal, supporting.* Many systems read it and few change it. Some of it is sensitive personal data.

**Often suits:** a scheduled transfer or an API from the HR system, limited per receiver.

**Think about**
- Give each receiver only what it needs.
- Changes that take effect on a certain date, such as a new manager from the first of the month.
- When someone leaves, it must reach every system, including access rights. That part may be more urgent than the rest.

**Common mistake:** the whole register is sent to everyone, because it was easier.

## Exchange rate

*Master, external, supporting.* Someone else owns it, it is the same for everyone, volumes are small and it is seldom urgent.

**Often suits:** a simple scheduled fetch, shared internally.

**Think about**
- Fetch once and share, instead of one fetch per system.
- If it fails, run it again. Decide how old a value may be before someone must act.
- Keep the history, so that an old calculation can be repeated.

**Common mistake:** a heavy platform and an on-call rota for something that can wait until tomorrow.

## Order

*Transaction, internal, primary.* Every message is a business event, and a stop is noticed at once.

**Often suits:** a message queue with retries and duplicate protection. An API call when the sender needs the answer to continue.

**Think about**
- The receiver must withstand the same message twice. Recognise duplicates by an ID for the message, not for the order: an order and its cancellation share the order number.
- Order can be wrong. A change may arrive before the order itself.
- Saving in the own system and sending the message must not come apart. Consider a transactional outbox.
- Alert on what the business notices, such as orders that have not arrived, and not only on technical errors.
- It must be possible to change the flow when the business changes.

**Common mistake:** a chain of direct calls, where the slowest system decides whether customers can order.

## EDI order

*Transaction, external, primary.* The business depends on systems outside your control, and every party has its peculiarities.

**Often suits:** an EDI service or framework with one internal format and configuration per party.

**Think about**
- Receipts on business level, so that both sides know what has arrived and been accepted.
- A new party should be configuration, not a development project.
- Files over FTP and static keys are still common. Review the security.
- Agree on who calls whom when it stops.
- A way to handle orders by hand for a day.

**Common mistake:** the first party's format becomes the internal format.

## Time report

*Transaction, internal, supporting.* Large batches at fixed times. That everything is included matters more than speed.

**Often suits:** a scheduled batch with reconciliation.

**Think about**
- Often SaaS on both ends. Decide who owns the integration and which system calls which.
- Reconcile counts and totals on both sides.
- It must be possible to run it again without anything being doubled.
- Corrections that arrive after the period has been closed.
- The one day a month when it is critical.

**Common mistake:** real-time messages for something that is only used once a month.

## Invoice

*Transaction, external, supporting.* Standards and law decide more than your own wishes. Correct matters more than fast.

**Often suits:** an e-invoicing network or service with a standard format, such as Peppol.

**Think about**
- Traceability and archiving from the start.
- Check the sender and account number before payment. Changed account details are a known type of fraud.
- Someone must take care of the invoice that has no reference.
- Rules differ between countries and change. Check what applies now.

**Common mistake:** automating the invoices that are already correct and forgetting the exceptions, which is where the work is.
