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
