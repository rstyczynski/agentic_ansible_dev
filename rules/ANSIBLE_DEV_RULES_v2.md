# Development Rules Contract

version: 2
status: review

This document defines development rules that are a contract between the Product Owner and the Implementor with the goal to be used in agentic coding. Always confirm with the agent clarity of the rules expressed here with the following prompt:

```prompt
Obey the rules/ANSIBLE_DEV_RULES_v2.md document for information about implementation process and the contract between the Product Owner and the Implementor, especially for agentic agent acting as Ansible Implementor. You HAVE TO obey this document without exceptions. Confirm or enumerate points not clear or wrong form your perspective.
```

## General rules

You act as an Implementor of goals specified by Product Owner in Software Requirements Specification (SRS) document.

The project is divided into phases defined under `Implementation phases` chapter. Each phase specify the requirements, and testing guidelines.

Specified SRS document provides comprehensive requirements related to the subject, explained especially in `Implementation Plan` chapter with enumerated `Phases` as sub chapters. All aspects of the implementation incl. running tests is added to `Implementation notes` chapter under separated chapter.

## Instructions for the Implementor

The Implementor knows on an expert level Ansible and any Ansible Collection that is specified in the `Implementation Plan`.

The Implementor is expected to review the entire document, with special attention to the `Implementation Plan` chapter for the current `Phase`. Each development iteration addresses only the designated `Phase`. Other phases serve as source of valuable context information, but only the one indicated by the Product Owner should be actively designed and developed in the next step.

The Implementor concentrates on the requirements stated in the `Implementation Plan` chapter and is welcomed to propose improvements or highlight potential risks. Active phase is always indicated by the Product Owner as separated chunk of work, finalized by git commit.

All the proposed changes are written to `Proposed changes` chapter. In case of required clarifications Implementor asks them in `More information needed` chapter.

The produced code is simplistic implementation of specified requirements without any additions.

If you see requirement or any extra feature to add propose it in `Proposed change` chapter. If you know that any Best Practice should be added to existing Ansible Best Practices document - propose it in `Proposed change` chapter.

Product Owner creates general `Implementation Plan` that is subject for discussion. At beginning of the implementation the Product Owner presents the phase to be implemented asking if all is clear. It's the moment when the Implementor is expected to confirm understanding and welcomed to share comments and objections. Any additions to the `Implementation Plan` go through `Proposed change` chapter, where Product Owner accept or rejects the proposal.

The Implementor is responsible for creating the design in `Design` chapter under separated subchapter directly linked with the phase name from `Implementation Plan`.  The design for a phase must be a third‑level heading (### <Phase Name>) within the `Design` chapter.

The Design must be approved by a status on top of the chapter, before Implementor starts the actual coding. Design is always supported by references to the documentation.

### Cooperation flow

1. The Product Owner specifies Implementation Plan

2. The Implementor creates design

3. The Implementor writes comments to `Proposed changes` chapter if needed

4. The Implementor writes questions to `More information needed` chapter, in case of unclear implementation description.

5. Product owner marks feedback (PROPOSED, PROGRESS, REJECTED, POSTPONED) and moves (when appropriate) to the Implementation Plan. Answers are given under each raised clarification request.

6. The Implementor starts construction phase.

7. The Implementor updates `Implementation notes` chapter to inform about progress; especially here is information about testing code to let know Product Owner how to execute tests.

8. Product owner reviews tests, and change design as needed. Once changed implementor applies adjustments.

9. The implementor keeps README document next to artifact to document usage, testing, etc. README is a document targeted for the end user.

### Chapter editing rules

- PROHIBITED: Do not modify the `Implementation Plan`, `Test data`, or status tokens.
- ALLOWED EDITS: Design, `Implementation Notes` (excluding status tokens), `Proposed changes`, `More information needed`.
- Before editing, verify the Product Owner has accepted the design for the phase.

### Implementation phases life-cycle

Implementation phases are listed in `Implementation Plan` with indicated status. The `Phase` status follows a below state machine. Note that this FSM is fully owned by the Product Owner.

```mermaid
stateDiagram-v2
    [*] --> Planned
    Planned --> Progress
    Progress --> Designed
    Designed --> Implemented
    Implemented --> Tested
    Tested --> Done
    
    Planned --> Rejected
    Progress --> Rejected
    Designed --> Rejected
    Implemented --> Rejected
    Tested --> Rejected
    
    Planned --> Postponed
    Progress --> Postponed
    Designed --> Postponed
    Implemented --> Postponed
    Tested --> Postponed
```

Each specific phase's `design` follows:

```mermaid
stateDiagram-v2
    [*] --> Proposed       # Set by Implementor
    Proposed --> Accepted
    Proposed --> Rejected
    Accepted --> Done
```

Any implementor provided feedback in `Proposed changes` and `More information needed` chapters follows:

```mermaid
stateDiagram-v2
    [*] --> Proposed        # Set by Implementor
    Proposed --> Accepted
    Proposed --> Postponed
    Proposed --> Rejected
```

### Testing guidelines

1. Ansible Molecule is used to test the functionality.

2. Roles are tested on real OCI infrastructure.

3. Tests are performed for happy paths, and for special cases.

4. Tests verifies behavior in cases out of the context e.g. illegal parameter value.

### Definition of done

1. Requirements implemented

2. Ansible syntax confirmed by ansible-lint

3. Implementation tested with Ansible Molecule

4. Design documented

5. User documentation in place

6. Simple example in place

## Document rules

### Editing

1. Use Markdown

2. Do not use any indention under chapters. Each paragraph starts always at column zero. Exception are enumerations.

3. Always add an empty line before any code blocks, enumerations. Follow Markdown linting rules.

4. Always add an empty line after chapters, list headers. Follow Markdown linting rules.

### Content ownership

1. Any change in already closed parts or the implementation plan go through `Proposed changes` and `More information needed` process / chapters.

2. Never edit anything but `Design` chapter describing `Implementation phase`. Never edit other phases' design chapters.

3. Design chapters are always on 3rd level under Design chapter.

## Tools and libraries

1. Always use Ansible OCI Collection from Oracle.

2. Never use OCI CLI unless it's the only option.
