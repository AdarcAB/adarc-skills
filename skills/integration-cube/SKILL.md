---
name: integration-cube
description: Decision and design support for system integrations, based on the integration cube - master or transaction data, internal or external party, primary or supporting process. Use it whenever someone designs, chooses technology for, compares or reviews the design of an integration between systems, asks whether to use an API, queue, events, files, EDI, webhooks, ETL or an integration platform, or wants an overview or strategy for many integrations, even if they never mention the cube. Also for Swedish requests about integrationer, integrationskuben, integrationsplattform and val av integrationsteknik.
---

# The integration cube

Most integrations go wrong because they are treated alike. A nightly product catalogue and a customer order may travel between the same two systems and still need opposite designs. The cube separates them with three questions. The answers give eight cases with different needs, and each integration gets its own choice of technology.

No single platform suits all eight. When everything is built in the same tool, much of it ends up mediocre. A shared platform can still be right, since every extra technology must also be maintained, but it should be chosen for reasons and not by default.

The user is an architect, or someone doing an architect's work. The result is a design with reasons: how the integration should work, and why. Stop there. Do not write code, mappings or configuration unless the user asks for it separately. Discuss the design with the user along the way, since they know the organisation and you do not.

Write in the language the user writes in.

## The three questions

| Dimension | Options | Decides mostly |
|---|---|---|
| Data | **Master** (product, price, customer) or **transaction** (order, payment, stock movement) | Pattern, tooling, and how errors are handled |
| Party | **Internal** (we control both sides) or **external** (someone else controls one side) | Security, contract, and versioning |
| Process | **Primary** (stops the core business) or **supporting** (HR, finance, IT) | Operations, monitoring, and budget |

How to decide in doubtful cases:

- **Data:** does the message describe how something *is*, or something that *happened*? If a missed message is repaired by the next one, it behaves as master data. If it is lost for good, it behaves as transaction data. Stock can be either: "there are 14 left" repairs itself, "3 were sold" does not. Which of them to send is a design choice, and often the most important one.
- **Party:** who can change the other side, and how fast? A SaaS product that you configure is internal in terms of ownership, but its API is somebody else's and changes on their schedule. Note both.
- **Process:** what happens in the business within an hour if it stops? Payroll is a supporting process most of the month and critical on one day. Note such dates.

**When the answer varies, design for the hard moment and pay for the normal one.** Ask what the few critical days need, and whether people can cover them by hand, before giving the whole year the highest level.

**Split mixed flows.** An order message that also creates the customer is two integrations in one message. Classify them separately. They can still travel together, but then that is a decision and not an accident.

## How to work

### 1. Ask whether it is needed

The cheapest integration is the one that is never built. Before designing, check whether:

- the work could be done in the system that already has the information
- a person can do it, because it is rare and small
- the information already flows somewhere, and a second copy would only compete with it
- the real problem is that nobody owns the information, or that two systems do the same job. An integration then hides the problem and makes it permanent.

If one of these holds, say so first, even though the user asked for a design. If none does, go on without a comment.

### 2. Understand the flow

Find out what is sent, from where to where, what starts it, and which business event it serves. Read any material the user has given. Then ask only for what is missing and matters for the choice, a few questions at a time:

- How much and how often, on a normal day and at peak?
- How old may the information be when it is used?
- What happens if a message is lost, arrives twice, or arrives in the wrong order?
- What can each system actually do: API, events, files, database? What limits does it have?
- Who owns the integration afterwards, and who is called when it stops?
- What is already in place and known by the people who will maintain it?

If answers are missing, continue with stated assumptions. Do not invent volumes or system capabilities. Look them up in the documentation, or mark them as unknown.

### 3. Place it in the cube

State the three answers with one reason each. If one is uncertain, say what would change with the other answer. Often nothing does, and then the uncertainty does not matter.

### 4. Read the case

Read the matching case in `references/cases.md`: typical design, what needs extra thought, and common mistakes. For what separates the two sides of a dimension, see `references/dimensions.md`.

The case is a starting point. Facts about this integration outweigh it: a real-time need, a huge volume, a system that can only deliver files, or a legal requirement.

### 5. Choose the design

Choose in this order, since the later choices depend on the earlier ones:

1. **Pattern:** request and response, message, publish and subscribe, stream, batch, or file.
2. **Direction and responsibility:** who starts, who owns the format, and who retries.
3. **Error handling:** retries, duplicate protection, ordering, reconciliation, and what a person does when automation gives up.
4. **Security and contract:** identity, network, personal data, versioning, and agreement with the other party.
5. **Technology:** the simplest one that meets the above and that the organisation can maintain.

`references/patterns.md` compares patterns and lists what each one needs in order to be safe. Compare at least two realistic options, including the simplest one that could work. "Keep it as it is" is an option when something already exists.

Then walk through the chosen design with one real message: it is sent twice, it is lost, it arrives after the message that cancels it, and the receiver is down for four hours. Say what happens each time. Most weak designs fail here, on paper, where it is cheap.

If an AI agent will call the integration, or read what it carries, see the last section of `references/patterns.md`.

Be neutral about products. Name one when the user has it, asks for it, or needs a concrete example, and check current facts about limits and prices instead of relying on memory.

### 6. Write it down

Use `assets/integration-decision.md` for one integration. Aim for one page, since a decision that nobody reads through is not a decision. Leave out headings that add nothing, and write only what is specific to this integration: that failed runs are retried and traffic is encrypted goes without saying. Put at most five open questions, the ones that could change the design. Do not add a time plan or project steps unless the user asks for them; the design may state an order when the order is part of the design. End with what would make you change your mind, since that is what the next person needs to know.

If there is a solution architecture document, update its integration table too.

## Many integrations

For an overview or a strategy, classify all of them in one table before designing any:

| Integration | Data | Party | Process | Case | Today | Problem | Proposal |
|---|---|---|---|---|---|---|---|

Then look for what the table shows:

- **Shape.** Count the integrations in each of the eight cases. The count says more about which platform is needed than any product comparison does.
- **Clusters.** Cases with many integrations justify a shared solution. Cases with one or two rarely do.
- **Mismatches.** Transaction data in nightly files, master data through point-to-point calls, or supporting flows with expensive real-time operation.
- **Unclear ownership.** The same master data sent from several systems.
- **Platform fit.** Which cases does the current platform handle well, and which are forced into it? Suggest as few technologies as possible that cover the cases well enough, and name the ones that are deliberately compromised.

Prioritise by risk to primary processes first, then by cost of maintenance. End with the three that should be dealt with first and why, and name those that should be left alone. A list where everything needs attention helps nobody.

## Reviewing an existing integration

Classify it as if it were new, then compare. Report only differences that matter, with the consequence: "The order flow has no protection against duplicates. If the sender times out and retries, the customer gets two deliveries." Do not suggest replacing something that works only because the case suggests another design.
