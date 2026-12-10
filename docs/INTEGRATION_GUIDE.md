# Integration Guide

Regular Rules is platform-independent. It does not require a particular model, agent framework, programming language, or tool provider.

## General pattern
Use two layers:
1. **Compact operating instruction:** add section 11 of the full methodology to system prompts, project instructions, or persistent context where supported.
2. **Full reference:** make the complete methodology available as project knowledge or an attached reference.

This keeps limited instruction fields concise while preserving detailed guidance. In the 2.1.0-testing.1 experiment, keep Core active, retrieve references progressively, and retain original source access for any compact context. Load only what the task requires; do not claim a runtime capability unless available.

## Chat assistants
- Put the compact instruction in custom or project instructions.
- Attach the full methodology to the project or conversation.
- Keep platform-specific tool instructions separate.
- Do not assume all platforms support persistent memory or identical instruction hierarchies.

## Local models and self-hosted agents
- Add the compact instruction to the system prompt or agent configuration.
- Store the full document alongside configuration or in the knowledge base.
- Adapt tool and model-routing examples to the actual runtime.
- Do not assume model switching, tools, or memory exist unless supported.

## Agent frameworks
- Separate policy guidance from tool schemas and executable code.
- Preserve tool contracts, argument types, permission checks, and error handling.
- Keep consequential actions behind required user approval.
- Do not use the methodology to bypass safeguards.

## Teams
Agree on local conventions for approvals, source quality, review, output formats, escalation, and shared-rule changes. Keep team-specific practices in a separate supplement.

## Customization
Examples, model names, and tool references may be adapted. Preserve accuracy, honesty, safety, user control, proportional effort, and the prohibition on invented capabilities or verification. If publishing a modified version, follow CC BY 4.0 attribution requirements.
