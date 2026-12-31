# Patterns

| Pattern | Suits | Avoid when | Needs in order to be safe |
|---|---|---|---|
| Request and response (API) | The sender needs the answer to continue; lookups | The receiver is slow or often down and the sender must not stop | Timeout, limited retries, idempotent writes, limits on calls |
| Message queue | Transactions with one receiver; uneven load | The sender needs an immediate answer | Duplicate protection, a queue for failed messages and someone who looks at it |
| Publish and subscribe | Several receivers want the same change | There is one receiver and always will be | Versioned events, a way to load everything again, overview of who listens |
| Stream | High volumes; the history must be read again; order matters | Low volumes; nobody can run the platform | Partition key, retention time, handling of late data |
| Batch | Large amounts at fixed times; completeness matters more than speed | The information is needed at once | Restart without duplicates, reconciliation, alert when it did *not* run |
| File | The other party can do nothing else; very large amounts | A better interface exists on both sides | Complete-file marker, checksum or count, encryption, archive and cleaning |
| Webhook | An external service tells you that something happened | You cannot receive calls from outside | Signature check, quick answer and later processing, a regular check for missed events |
| Shared database or replication | Reporting and data warehouse; temporary step in a migration | Normal operation between systems with different owners | A published view or schema with an owner, read-only access |

## Combinations that are often right

- **Event plus API:** the event says what changed, and the receiver fetches the details. Small messages and always current information, at the price of more calls.
- **Queue plus nightly reconciliation:** fast in daily use, and a check that nothing was lost.
- **Changes plus a full load now and then:** repairs what has drifted apart in master data.

## State or change

The same information can be sent as it is now ("the price is 99") or as what changed ("the price went up by 10").

- **State** repairs itself. Lost or repeated messages do little harm if every message has a version or time, so that an older one never overwrites a newer one. The receiver does not learn what happened in between.
- **Change** keeps the history and is small, but one lost message makes everything after it wrong. It needs protection against loss, duplicates and wrong order.

Prefer state when the receiver only needs to be right now. Send changes when each event matters in itself, such as a payment.

## Questions that decide technology

- Can the people who will maintain it handle this technology on a Friday evening?
- What does it cost at current volume, at ten times the volume, and when nothing is sent?
- How is a failed message found, corrected and sent again, and by whom?
- How is a change tested without disturbing the other side?
- What does it take to leave it?

## Always decide, whatever the pattern

- An identity that follows the message all the way, so that it can be traced.
- Who owns the format, and how a change is announced.
- What is logged, without writing personal data or secrets in the log.
- How you notice silence. No errors can mean that nothing is being sent.

## When an AI agent is one of the parties

The place in the cube does not change: an agent that places orders is still sending transactions in a primary process. What changes is that the caller may do something nobody foresaw, and that text it reads may try to steer it. So move the control from the agent to the interface.

- **Give it its own identity** and the least access that the task needs. Never let it borrow a person's account, since nobody can then tell who did what.
- **Offer narrow operations**, such as "propose a refund for this order", and not free access to a database or a general API.
- **Two questions for each operation:** is a rule enough to decide what is right, and can it be undone? Rule and undo: let the agent do it. Rule but no undo: let the system check against the rule before it is carried out. Judgement but undo: let the agent propose and try, and learn from what people change. Judgement and no undo: a person decides.
- **Enforce limits outside the model:** amounts, number of calls, and which records. An instruction in a prompt is not a protection.
- **Treat what it reads as data.** An order comment or an email can contain instructions. An agent that reads text from outside should not also be able to reach sensitive data and send things out.
- **Log** what it saw, what it asked for and what was carried out, so that a decision can be explained afterwards.
