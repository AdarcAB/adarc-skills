# <ID and name>: <from> → <to>

| | |
|---|---|
| Status | Proposed |
| Date | <YYYY-MM-DD> |
| Owner in operations | <...> |

**Purpose:** <the business event it serves, in one or two sentences>

## Place in the cube

| Dimension | Answer | Reason |
|---|---|---|
| Data | <Master or transaction> | <...> |
| Party | <Internal or external> | <...> |
| Process | <Primary or supporting> | <...> |

**Case:** <...>. **What differs from the typical case:** <...>

## Facts and assumptions

| | Value | Source, or assumption |
|---|---|---|
| Volume, normal and peak | <...> | <...> |
| How old the information may be | <...> | <...> |
| What a stop costs | <...> | <...> |
| What the systems can do | <...> | <...> |

## Options

| Option | For | Against |
|---|---|---|
| <The simplest that could work> | <...> | <...> |
| <...> | <...> | <...> |

## Proposal

<The chosen option and the main reason.>

- **Pattern and direction:** <...>
- **Errors:** <retries, how duplicates are recognised, reconciliation, manual handling>
- **Security and contract:** <identity, personal data, versions, agreement>
- **Monitoring:** <what is alerted on, to whom, and how silence is noticed>
- **Technology:** <...>

**When it goes wrong**

| What happens | Result |
|---|---|
| The same message arrives twice | <...> |
| A message is lost | <...> |
| Messages arrive in the wrong order | <...> |
| The receiver is down for four hours | <...> |

## Open questions

<...>

## What would change the decision

<For example: volume above X, a second receiver, or that the supplier releases an API.>
