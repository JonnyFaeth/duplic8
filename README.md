# Duplic8

**Portable digital identity and digital-self infrastructure.**

Duplic8 explores how a person can understand, manage, and choose what to share about their digital self across different contexts.

## Status

**Early interface prototype; consent research proposed.** A private interactive prototype exists. This public repository contains project documentation and a limited runnable research module, not the private application source or a production-ready release.

Prototype interactions and simulated outcomes do not establish production-ready identity verification, enforceable permissions, portability, or real integrations. A targeted source review informed this status update; a full runtime and security assessment remains outstanding.

## Product direction

1. Define a digital representation using information the user chooses to provide.
2. Review which information is appropriate for a particular recipient and purpose.
3. Make sharing choices explicit and understandable.
4. Explain corrections, permission changes, and the limits of withdrawing previously shared copies.

These are product goals, not claims that every capability is implemented.

## Design principles

- User control over information selection and sharing.
- Minimal disclosure for a defined purpose.
- Clear separation of supplied facts and generated inferences.
- Honest descriptions of limitations and uncertainty.

## Research direction

A proposed study will compare natural-language consent instructions, structured permissions, and restricted model inputs using fictional identities. It will examine unauthorized disclosure alongside useful task completion. The planned core study spans four weeks from receipt of research credits, subject to workload calibration. No funding award, completed evaluation, or validated result is claimed.

## Explore the repository

| Location | Purpose |
| --- | --- |
| [Project brief](docs/project-brief.md) | Problem, audience hypothesis, and proposed scope |
| [Roadmap](ROADMAP.md) | Next implementation and research milestones |
| [Publication boundaries](docs/publication-boundaries.md) | What stays public and what stays private |
| [Designs](designs/README.md) | Public design-material scope |
| [Research](research/README.md) | Proposed consent evaluation |
| [D8 Cognitive Replication Engine](research/cognitive-replication/README.md) | MIT-licensed behavioral modeling research starter and synthetic tests |
| [Prototypes](prototypes/README.md) | Prototype status and verification boundaries |

## Getting started

Read the project brief and roadmap. There is no public application package to install from this repository. The [D8 research module](research/cognitive-replication/README.md) runs locally with Python and uses only fictional example data.

## Feedback

Useful feedback includes concrete portability problems, confusing sharing decisions, and ways to evaluate consent understanding. Do not post credentials, identity records, confidential business information, or proprietary implementation details.

## Visibility and licensing

This repository is a public showcase. Implementation and sensitive project material remain private. A folder name or ignore rule does not make committed information private. The license for the new D8 Cognitive Replication Engine research module is [MIT](research/cognitive-replication/LICENSE); all other repository materials retain their existing licensing status.
