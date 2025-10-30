# Product owner cheat sheet

The Product Owner owns the design and implementation. Product Owner threats coding agent as real Implementor driving conversation trough inception, design, implementation, test, and documentation phases. Refer to ANSIBLE_DEV_RULES_v1 for detailed production rules for details.

You>> Look into document python_info_SRS.md - Phase 0, and 1. Summarize you understanding. 

You>> Document updated. Let me know if now all is clear.

Once the plan is ok:

1. Change Phase's plan status to Accepted

, and respond:

You>> commit

You>> Phase 0, 1 status is Accepted. Progress with python_info_SRS.md / Phase 0 and 1 design. 

Obey to rules/ANSIBLE_BP_v2.md document for information about Ansible Best Practices. You HAVE TO obey the document without exceptions. Confirm or enumerate points not clear or wrong from your perspective.

Obey the rules/ANSIBLE_DEV_RULES_v2.md document for information about implementation process and the contract between the Product Owner and the Implementor, especially for agentic agent acting as Ansible Implementor. You HAVE TO obey this document without exceptions. Confirm or enumerate points not clear or wrong form your perspective.

Document the design in `Design` chapter. Once completed wait for review and further instructions.

You>> Design section updated. Let me know if now all is clear.

Once the design is ok:

1. Change Phase's design status to Accepted
2. Change Phase's status to Designed

, and respond:

You>> commit

You>> Design accepted. Proceed with implementation for accepted phases. 

Obey to rules/ANSIBLE_BP_v2.md document for information about Ansible Best Practices. You HAVE TO obey the document without exceptions. Confirm or enumerate points not clear or wrong from your perspective.

Obey the rules/ANSIBLE_DEV_RULES_v2.md document for information about implementation process and the contract between the Product Owner and the Implementor, especially for agentic agent acting as Ansible Implementor. You HAVE TO obey this document without exceptions. Confirm or enumerate points not clear or wrong form your perspective.

===
When you see bad behavior inform implementor about this:

You>> You updated `Implementation Plan` status from `Designed` to `Planned`. NEVER update document in other places than `Design`, `Implementation notes`, `Proposed changes`, and `More information needed`. Moreover even here you can not update paragraphs which are marked with `status` e.g. like is done in `Implementation notes`.

When you see design errors:

You>> Update phase's `Design` to eliminate the problem.

When Product Owner discovers required change in late phase of the project.

You>> Add it to the implementation. 

When Product Owner discovers Ansible coding style errors drifting from Best Practices.

You>> I see in README.md `collections` keyword, that is forbidden according to rules/ANSIBLE_BP_v1.md. Review all the code and docs for errors related to ignoring rules/ANSIBLE_BP_v1.md.
