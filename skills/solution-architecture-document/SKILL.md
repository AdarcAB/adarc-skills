---
name: solution-architecture-document
description: Creates, updates and reviews a solution architecture document (SAD) structured as Business, Information, Application, Technology, Security and Non-functional requirements, each with current state and target state. Use it whenever someone wants to write, start, fill in, update or review a SAD, solution architecture, architecture description, target architecture or current-state/target-state description, and when meeting notes, decisions, new requirements or other changes should be reflected in an existing one, even if they only say "the architecture doc". Also for Swedish requests about SAD, lösningsarkitektur, arkitekturbeskrivning, nuläge and målläge.
---

# Solution architecture document

A SAD is useful when people trust it. It loses that trust when it is long, when it guesses, or when it is out of date. So: write little, say what is unknown, and change it in small steps as the solution changes.

The user is an architect, or someone doing an architect's work. The result is a document that others can decide on and build from. Stop there: do not write application code, infrastructure code or configuration unless the user asks for it separately.

Write in the language the user writes in, or in the language of the existing document. Keep established technical terms.

## Structure

Six sections, always in this order. Each has a current state and a target state.

| # | Section | What it answers |
|---|---|---|
| 1 | Business | Why is this done, for whom, and which processes are affected? |
| 2 | Information | What do the terms mean, which system owns what, and how does it flow? |
| 3 | Application | Which system does what, and how do they work together? |
| 4 | Technology | Where does it run, and what does it depend on? |
| 5 | Security | What must be protected, from what, and how? |
| 6 | Non-functional requirements | How well must it work, and what may it cost to own? |

A short part on the way from current to target state may follow, when getting there is a design problem in itself. Two other parts surround it all: a summary first, and decisions, open questions and a change log last. They are what most readers look for, and the last part is what makes the document possible to maintain.

Start from `assets/sad-template.md`. Keep the `<!-- sad:... -->` markers: they let `scripts/check_sad.py` find the sections whatever language the headings are in. If the user already has a template or a document with another structure, keep theirs and offer to map it. Do not restructure someone's document unasked.

## Levels of detail

Within a section, content can sit on different levels: contextual (why, scope), conceptual (what, in business terms), logical (how, independent of product) and physical (with what). Use them as a way of thinking, not as headings to fill in. A small change may need one level in one section. A new platform may need several.

Choose a model because it answers a question that a reader has. If two sentences answer it, write two sentences. `references/models.md` lists models per section and level; read it when choosing models, or when a section feels thin or vague.

Two habits keep the levels sound:

- Before detailing something, check that the level above it, and the same level in the section before it, have at least a first draft. An API contract written before anyone has agreed what "customer" means will be rewritten.
- When detail contradicts something further up, change what is further up. That is a finding, not a failure.

## Creating a SAD

1. **Read what exists** before asking: meeting notes, decisions, requirements, earlier documents, system lists, contracts. Note where each fact came from.
2. **Ask only what you cannot find** and what changes the design. A few questions at a time, most important first. Usually: what problem is being solved, what is out of scope, which systems are affected, and who decides.
3. **Go through the sections once, thinly**, from Business to Non-functional requirements. A complete thin draft shows more gaps than one finished section.
   Thin means about two pages: a few sentences or one small table per state. Leave out rows and columns that would only say `TBD`, and gather what is missing in a few open questions instead of one per detail.
4. **Deepen where the risk is**: where a mistake is expensive, where parties disagree, or where something is new to the organisation.
5. **Check** (see below) and tell the user which gaps matter most.

In the current state, describe what actually is, including the ugly parts. In the target state, describe what will be, and why it is better than today. If something does not change, write that in one line. If there is no current state because everything is new, write that too, and describe how the need is met today.

## The way there

Many designs are right at the end and impossible on the way. When systems must live side by side, information must move, or the switch cannot be undone, describe the states in between under `sad:transition`:

- What works at each step, and for whom. Every step must be a place where the business can stay for a while, since it often will.
- Which system owns each piece of information during the step. Two owners at once is the most common cause of trouble.
- How to get back, and the point after which there is no way back.
- What is removed at the end. Temporary integrations that nobody planned to remove become permanent.

This is architecture and not a project plan: no dates, hours or staffing unless the user asks. Leave the part out when the change is a single switch.

## What is known and what is not

An invented fact in a SAD is worse than a gap, because someone will build on it.

- Never fill in volumes, response times, owners, costs or legal requirements by guessing. Write `TBD` and add a row under open questions with who could answer.
- Mark an assumption as an assumption, with what happens if it is wrong.
- Give the source when a fact may be questioned: a person's role, a meeting, a document, a date.
- When sources disagree, show both and make it an open question. Do not pick one silently.

Do not copy passwords, keys, connection strings or personal data into the document, even if they appear in the source material. Refer to where they are kept. If you find a secret in the source, tell the user.

## Updating a SAD

This is the more common task, and the harder one to do well.

1. **Read the whole document first.** Then list what the new information changes, section by section, before editing.
2. **Follow the consequences.** A change in one section usually touches others. A new integration (Application) may mean new information flows (Information), a new exposure (Security) and a new availability dependency (Non-functional requirements).
3. **Edit only what changed.** Leave other text as it is, including its wording. A small diff can be reviewed; a rewritten document cannot.
4. **Move finished work.** When something in the target state is live, move it to the current state and remove what it replaced. Ask or check that it is live; a decision or a finished delivery is not the same as something in use.
5. **Record it.** Add a line to the change log. If a choice was made, add it to decisions with the alternatives and the reason. Close open questions that were answered, and keep the answer.
6. **Summarise for the user**: what changed, what it affects, and what is now contradictory or unclear.

If the new information contradicts an earlier decision, do not overwrite the decision. Add a new one that replaces it, and mark the old one as replaced. The reason why something was once chosen is often what people look for later.

If the user wants to know whether the SAD still matches reality, ask what can show it: people in operations, a system list, API descriptions, or the code if it is available. Report differences and let the user decide which side is wrong. It may be the solution that has drifted from the design.

## Reviewing a SAD

Say first whether the document is good enough for what it will be used for: a decision, a procurement, or a start of the build. Then give the findings, most serious first, each with where it is, what it leads to and what would solve it. Do not report wording or missing models. Do not edit the document unless asked.

Most serious faults are between the sections, where nobody looks, since each section is right on its own:

- A problem in the current state that nothing in the target state solves, and that is not said to remain.
- A goal in Business that no requirement measures, or a requirement that nothing in the design meets.
- Information without an owner, or with two.
- An integration that is missing in Security, or whose availability is lower than what the requirements promise.
- Requirements that cannot hold at once, such as 15 minutes for every order and a permitted stop of four hours.
- A decision without a rejected alternative. Either it was not a choice, or the reason has been lost.
- Something drawn in a diagram that no text or table mentions, or the same system under two names.
- A cost of owning the solution that nobody has stated, or that the business has not accepted.

If the document holds, say so. Do not invent findings.

## Integrations

List every integration that crosses a system boundary in the Application section, one row each. If the `integration-cube` skill is available, use it to classify them and choose a design for each one. Otherwise state at least: what is sent, from where to where, whether it is master or transaction data, who owns the other side, and what happens when it stops.

## Security and non-functional requirements

These are often postponed until they are expensive. Give them their own thinking, not leftovers.

- **AI in the solution:** state what it may see, what it may do on its own, what a person must approve, and what enforces those limits outside the model. If the information goes to an external AI service, that is an integration with an external party.
- **Security:** start from what is worth protecting and who might want it or break it by mistake. Cover identity and access, exposure, data protection, logging, and what the other party's security means for you.
- **Non-functional requirements:** ask everyone who has to live with the solution: users, operations, security, maintenance, finance, procurement. Give a measurable level and a reason. "High availability" cannot be tested; "may be down for one hour during office hours, because the stores can work on paper that long" can.
- **Right-size.** A solution is like a house: the purchase is one cost, and living in it for ten years is another. For each expensive requirement, tell the business what the next lower level would mean in practice and roughly what it would save, and let them choose. If nobody can say what a lower level would harm, lower it.
- In the current state, give measured values where there are any, and say when there are none.

## Diagrams

Use Mermaid in Markdown unless the user prefers something else, so that diagrams can be changed and compared like text. One diagram, one question. Use the same names for systems in diagrams, tables and text.

## Check

Run the check after creating or updating. The script is in this skill's folder and needs only Python 3:

```bash
python scripts/check_sad.py path/to/SAD.md
```

It reports missing sections, empty states, leftover template instructions, duplicate or unknown IDs and a forgotten date, and lists questions with their status. It checks form, not content. Then go through the faults under "Reviewing a SAD" on your own text, and read it once as each of these:

- **A decision-maker** who reads only the summary: is it clear what is proposed, what it costs in effort or risk, and what they must decide?
- **The team that will build it**, starting on Monday: which question will they have to ask first?
- **Operations** at two in the morning: does it say what this depends on, and who to call?

## Writing

Short sentences and concrete words. Name the system, the role and the flow. Leave out descriptions of the method, general statements about the importance of architecture, and praise of the chosen solution. Use tables for things that are compared and text for things that are explained.

Say each thing once, in the section where it belongs, and refer to it from the others. Before you finish, read it through and remove what no reader would miss.
