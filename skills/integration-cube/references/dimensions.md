# The two sides of each dimension

## Master data and transaction data

**Master data** describes things that the business refers to again and again: products, prices, customers, employees.

- Often sent in bulk, often at night. If a run fails, it can usually be run again.
- Several receivers tend to want the same information, which suits publish and subscribe.
- One system should own each piece of information. Without that, no technology helps.
- There are dedicated tools for master data management (MDM). They are justified when ownership and quality are the problem, not when transport is.
- Borders on data integration and loading of data warehouses. A shared database is sometimes involved.

**Transaction data** describes something that happened: an order, a payment, a stock movement.

- Every message has a value of its own. The sender may want a receipt.
- Often needs to go at once, as a stream of messages. Sometimes it is a request and response through an API.
- Order may matter: a change may arrive before the thing it changes.
- The receiver should be idempotent, so that the same message twice does no harm.
- May require redundancy, protection and confidentiality.

## Internal and external party

**Internal:** the company controls both sides.

- Simpler, and faster to change.
- The risk is unclear responsibility. Decide who owns the integration in maintenance and operations.
- Decide which system calls which.
- Today it often means connecting several SaaS services, where neither side can be changed freely.

**External:** suppliers, carriers, banks, authorities, resellers.

- The contract is negotiated, and the stronger party often decides the format.
- With many parties, self-service onboarding pays off. A new party should be configuration, not a project.
- If information is typed by hand somewhere, cleaning it can become the most expensive part.
- Files over FTP are still surprisingly common.
- Weak security sneaks in, such as static keys or passwords in basic authentication.
- Agree on who calls whom when it stops, and on how long an old version is supported.

## Primary and supporting process

**Primary:** typically order, logistics and payment flows.

- The daily business depends on it.
- Needs monitoring that shows what the business notices, and clear instructions for what to do first when something has stopped.
- May need to change quickly, so that it does not hold back the business.

**Supporting:** typically HR, IT and finance.

- Also important for an efficient company, but a stop can usually wait until the next working day.
- Requirements on confidentiality and correctness can be higher than those on availability.
- Simpler and cheaper solutions are often enough.
