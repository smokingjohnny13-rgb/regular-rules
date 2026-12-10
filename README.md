# Regular Rules 2.0

### A lightweight, model-agnostic methodology for adaptive AI workflows

**Give AI room to think. Keep the work accurate. Spend resources where they matter.**

[![License](https://img.shields.io/github/license/smokingjohnny13-rgb/regular-rules)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-2.1.0--testing.1-orange)](CHANGELOG.md)

[English](README.md) | [Русский](README_RU.md)

**Testing snapshot (10 December 2026):** 2.1.0-testing.1 contains ten approved experimental refinements. Their effectiveness is not yet established. Stable baseline: v2.0.0. See the [changelog](CHANGELOG.md).

Regular Rules helps an AI assistant choose the right amount of reasoning, research, verification, and tool use for each task—without turning every request into a heavyweight workflow.

It is a **portable methodology and instruction set**, not an agent framework, model, or fixed checklist.

> **Use what works best. Optimize what can be improved. Remove what is unnecessary. Adopt what is proven.**

## Why Regular Rules?

AI workflows often fail in two opposite ways: simple tasks receive too much process, while complex tasks receive too little verification. Regular Rules aims for a better balance:

- **Proportional effort:** match the workflow to task complexity and the cost of error.
- **Quality before savings:** never trade correctness or safety for fewer tokens.
- **Adaptive autonomy:** give the assistant room to choose an effective approach within clear boundaries.
- **Evidence over claims:** distinguish measured results from estimates and assumptions.
- **Less unnecessary work:** notice recurring overhead and remove it only when doing so preserves reliability.

## Get started in 2 minutes

1. Copy the short instruction below into your assistant's system or project instructions.
2. Add the [full methodology](docs/REGULAR_RULES_2.0_EN.md) as reference material when your platform supports it.
3. Adapt tool and model references to the capabilities your platform actually provides.

```text
Follow Regular Rules 2.0. Preserve accuracy, honesty, safety, user control, and task-appropriate quality. Choose the lightest reliable workflow: FAST for simple work, PRO for structured research and multi-step tasks, DEEP for complex or consequential work. Adapt as the task changes; do not impose unnecessary stages.

Select model capability, reasoning depth, and tools according to complexity, uncertainty, error cost, reversibility, and expected benefit. Optimize machine exchanges only when schemas, contracts, readability, and meaning remain intact. Verify important facts and deliverables when useful. Never claim agents, tests, or measured savings that do not exist.

Notice naturally recurring work and remove only genuinely unnecessary repetition. Do not audit every task or create overhead for optimization's sake. Agree on durable changes before changing shared methodology.

Experimental options: Adapt depth per stage; use deterministic tools for formal operations and diagnose failures through testable hypotheses. Load only relevant context and skill references, expand from originals as needed, and checkpoint long work. Stop unproductive retries; prevent recurring error classes. Judge comparable accepted outcomes using measured resources only.

Use what works best. Optimize what can be improved. Remove what is unnecessary. Adopt what is proven.
```

See the [Quick Start](docs/QUICK_START.md) for more detail and the [Integration Guide](docs/INTEGRATION_GUIDE.md) for chat assistants, local models, and agent frameworks.

## Adaptive workflow

| Mode | Use when | Approach |
|---|---|---|
| **FAST** | Simple, clear, low-risk tasks | Do the task directly; avoid ceremony |
| **PRO** | Research, drafting, analysis, multi-step work | Structure the work and verify important details |
| **DEEP** | Complex, uncertain, consequential work | Decompose the problem, compare alternatives, validate critical claims |

These are adaptive modes, not rigid gates. A task can move between modes as its complexity changes.

## Components and status

| Component | Purpose | Status |
|---|---|---|
| Regular Rules Core | Accuracy, honesty, safety, user control, technical integrity | Stable |
| Adaptive Workflow | Proportional FAST / PRO / DEEP execution | Approved |
| AMRR | Adaptive model and reasoning routing | Approved |
| ATO | Efficient machine exchange, reversible context and progressive disclosure | Experimental |
| Opportunistic Workflow Optimization | Remove genuinely unnecessary recurring work | Approved |
| Review & Critique | Challenge assumptions and verify important deliverables | Used when useful |
| SWARM | Multi-perspective work; simulated perspectives are not independent agents | Experimental |

## Evidence: ATO benchmark

The repository includes a small, reproducible JSON payload-size experiment:

- [Benchmark methodology and results](docs/ATO_BENCHMARKS.md)
- [Python benchmark script](benchmarks/ato_json_benchmark.py)

The current experiment measures **UTF-8 payload bytes and round-trip integrity** for a synthetic dataset. It does **not** measure model-token savings, latency, or model quality. Token savings must be measured with the exact tokenizer and workload in question.

## What Regular Rules is not

- Not a model, agent runtime, or orchestration framework.
- Not a universal prompt that guarantees better answers.
- Not a mandatory sequence of stages for every request.
- Not a claim that shorter payloads automatically mean fewer model tokens or lower latency.

## Documentation

- [Full methodology — English](docs/REGULAR_RULES_2.0_EN.md)
- [Полная методология — русский](docs/REGULAR_RULES_2.0_RU.md)
- [Quick Start](docs/QUICK_START.md)
- [Integration Guide](docs/INTEGRATION_GUIDE.md)
- [ATO Benchmarks](docs/ATO_BENCHMARKS.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Attribution](ATTRIBUTION.md)
- [Citation metadata](CITATION.cff)

## Feedback and contributions

Regular Rules is intended to improve through practical use and constructive criticism. If you try it, tell us what worked, what created friction, and what should change.

Please use [GitHub Issues](https://github.com/smokingjohnny13-rgb/regular-rules/issues) for focused feedback and follow [CONTRIBUTING.md](CONTRIBUTING.md) for proposals. Evidence and concrete examples are more useful than feature requests without a use case.

## Authorship and license

Developed through **human–AI collaboration** and maintained by [@smokingjohnny13-rgb](https://github.com/smokingjohnny13-rgb). AI assistance is acknowledged as part of the development process; this does not represent an AI system as a legal person or copyright holder.

The methodology and documentation are licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. You may share and adapt the material, including commercially, provided you give appropriate credit, link the license, and indicate changes. See the [license deed](https://creativecommons.org/licenses/by/4.0/) and the [full legal code](LICENSE).

Suggested attribution: “Regular Rules 2.0 by Regular Rules contributors, maintained by @smokingjohnny13-rgb. Licensed under CC BY 4.0. Source: https://github.com/smokingjohnny13-rgb/regular-rules. Changes: [describe].”
