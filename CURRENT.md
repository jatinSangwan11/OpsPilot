# CURRENT — OpsPilot execution tracker

Roadmap: `docs/AI_ENGINEERING_MASTER_ROADMAP.md` (v1.0.0)  
Updated: 2026-12-04  
Target: 2027-01-01, flexible; suggested buffer through 2027-01-10.  
Curriculum approval: 8/8 LOCKED. Execution: NOT STARTED.

## Active scope
Phase 1 — LLM Fundamentals & Application Engineering (16.5h core)  
Target release: OpsPilot V0  
Active module: 1.1 LLM architecture and training revision (45 min)  
Mode: PAIR (default). Theory status: PENDING (selective revision). Implementation: N/A for this theory-first module. Verification: PENDING. Learner approval: PENDING.

## Phase 1 module tracker
| Module | Status |
|---|---|
| 1.1 LLM architecture and training revision (45 min) | PENDING |
| 1.2 Tokenization, inference and generation (2 hrs) | PENDING |
| 1.3 LLM APIs and model selection (1.5 hrs) | PENDING |
| 1.4 Prompt engineering (1.5 hrs) | PENDING |
| 1.5 Structured outputs (1.5 hrs) | PENDING |
| 1.6 Function calling and tool engineering (2.5 hrs) | PENDING |
| 1.7 LLM orchestration and reliability (3 hrs) | PENDING |
| 1.8 Model evaluation, usage and observability fundamentals (3.25 hrs) | PENDING |

## Active module concept checklist (copied from approved roadmap)
- [x] Transformer architecture and causal self-attention — previously covered
- [x] Queries, keys, values and attention — previously covered
- [ ] Next-token prediction and autoregressive generation
- [ ] Dense models vs Mixture-of-Experts (MoE)
- [ ] Total parameters vs active parameters
- [ ] Pretraining and self-supervised learning
- [ ] Base models vs instruction-tuned models
- [ ] SFT, RLHF, RLAIF and DPO — conceptual overview
- [ ] Reasoning models and test-time compute

Prior checkmarks indicate previously covered concepts, not new execution verification.

## Scope boundaries
- Active: architecture/training revision, application implications and interview understanding. No repeated attention derivations or model training.
- Phase 1 later (not active): tokenization, direct SDK, prompting, structured outputs, tools, orchestration, evals and V0 release.
- Out of Phase 1: RAG, LangGraph, MCP/A2A, durable workers, advanced security/caching and other later modules.

## Implementation handoff
No theory handoff yet. Module 1.1 is primarily theoretical. User authorized the minimal learning folder structure: `docs/notes/module_1_1/` for notes/handoff and `experiments/module_1_2/` for upcoming exercises. Folder preparation does not advance the active module or complete any exercise. No application scaffolding required yet.

## Acceptance criteria for active module
- Cover or selectively revise each remaining concept above and explain application implications.
- Resolve outstanding doubts and complete learner-approved theory revision.
- No implementation criterion invented for a theory-only topic.
- Obtain explicit approval before advancing to 1.2.

## Decisions, evidence and blockers
- No repository implementation, tests, cloud resources or benchmarks verified.
- No outstanding blockers recorded; local environment and cloud access not yet checked.
- Phase-level Docker, CI/CD, AWS and release gates remain required as documented in the roadmap; cloud conditional on access/budget.
- Initial repository inspection (2026-12-04): read AGENTS.md, this tracker and the entire 2,767-line roadmap v1.0.0; also inspected README.md. Repository contains only these four documents, with no application code, tests, dependency manifest, Docker configuration or .gitignore.
- Git evidence: `git status --short --branch` reports `No commits yet on main` and all four documents untracked; `git ls-files` is empty. `git log -5 --oneline` cannot run because there are no commits. No commits or staging performed.
- Setup decision: Module 1.1 requires no Python environment, provider credentials, dependencies or cloud provisioning. Defer coding setup until the approved practical slice; retain PAIR mode and await the theory handoff. No tests run because no test suite exists.
- Roadmap discrepancy: the Phase 1 daily schedule note says module estimates total 16 hours, but the listed module durations sum to 16.5 hours. The phase total and daily plan both specify 16.5 hours. Preserve the locked roadmap; flag this arithmetic note for learner review without changing scope.

## Next action
Open ChatGPT theory session with roadmap and this file; begin first pending 1.1 concept (next-token prediction and autoregressive generation), selectively revise already covered architecture. Send a completion/handoff update to Codex afterward.

## Session log
| Date | Module | Work / evidence | Next action |
|---|---|---|---|
| 2026-12-04 | 1.1 | Tracker initialized; curriculum locked, execution not started | Begin theory revision |
| 2026-12-04 | 1.1 | Completed onboarding document/repository inspection; updated CURRENT.md only; theory and verification remain PENDING, implementation N/A | Begin next-token prediction/autoregressive generation in ChatGPT; return with theory handoff before approval to advance |
| 2026-12-04 | 1.1 | User delegated learning folder setup. Added docs/notes/module_1_1/README.md, experiments/README.md and experiments/module_1_2/README.md; linked from README.md. Documentation only; no dependencies, executable exercises or application scaffolding. Validated local Markdown links and Git whitespace check; no executable tests apply. Returned to PAIR; module statuses unchanged | Complete 1.1 theory handoff, then approve 1.2 before implementing its first exercise |
