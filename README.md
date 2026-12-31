# Adarc skills for architects

Two skills for Claude that support the work of solution and integration architects. They help with documents, decisions and design, and leave the building to others. They come from [Adarc AB](https://adarc.se), an IT architecture company in Gothenburg, Sweden.

| Skill | What it does |
|---|---|
| [solution-architecture-document](skills/solution-architecture-document/SKILL.md) | Writes a solution architecture document (SAD) and keeps it up to date. Business, information, application, technology, security and non-functional requirements, each with current state and target state. Reviews existing ones, above all for contradictions between the sections. |
| [integration-cube](skills/integration-cube/SKILL.md) | Helps you choose a design for an integration, based on three questions: master or transaction data, internal or external party, primary or supporting process. Also gives an overview of many integrations. |

They work on their own and together: the SAD lists the integrations, and the cube helps you design each one.

## Examples

All are about the same fictional company.

- [A solution architecture document](examples/sad-order-flow.md)
- [A decision about an integration](examples/integration-decision-order.md)
- [An overview of nine integrations](examples/integration-overview.md), with what to do first and what to leave alone

## Install

In Claude Code:

```
/plugin marketplace add AdarcAB/adarc-skills
/plugin install adarc-architecture@adarc
```

In other tools that support skills, copy the folders under `skills/`.

## Use

Ask in your own words, in any language:

- "Start a SAD for replacing our HR system. My notes are in `notes/`."
- "Update the SAD with what we decided in this meeting."
- "Which open questions in the SAD must be answered before the steering group meets?"
- "Review this SAD before we send it to suppliers."
- "How should we send price changes to our 40 resellers?"
- "Here is a list of our integrations. Which ones are built in the wrong way?"

The SAD skill includes a script that checks the form of the document. It needs Python 3 and nothing else, reads only the file you give it, and sends nothing anywhere.

## Background

The three dimensions and the eight cases are Adarc's integration cube. The levels of detail in the SAD skill follow the [EA Wave Model](https://www.linkedin.com/pulse/copy-ea-sweep-model-modern-iterative-view-enterprise-andreas-crona-qjljf), which builds on Zachman, Capgemini IAF and TOGAF.

The skills give starting points, not answers. Facts about your own situation come first.

## Contribute

Issues and pull requests are welcome, especially examples of integrations that do not fit the cube.

## License

[MIT](LICENSE)
