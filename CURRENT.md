# CURRENT — OpsPilot execution tracker

Roadmap: `docs/AI_ENGINEERING_MASTER_ROADMAP.md` (v1.0.0)  
Updated: 2026-12-07\
Target: 2027-01-01, flexible; suggested buffer through 2027-01-10.  
Curriculum approval: 8/8 LOCKED. Execution: Module 1.1 DONE (learner-confirmed theory); Module 1.2 PENDING.

## Active scope
Phase 1 — LLM Fundamentals & Application Engineering (16.5h core)  
Target release: OpsPilot V0  
Active module: 1.2 Tokenization, inference and generation (2 hrs)\
Mode: PAIR (default). Theory status: tokenizer and sampling concepts THEORY DONE per learner handoffs; remaining 1.2 theory PENDING. Experiment 1: DONE. Experiment 2 Tasks 1–2: IMPLEMENTED and VERIFIED with 34 saved pytest cases; Tasks 3–8 PENDING. Module 1.2 completion PENDING.

## Phase 1 module tracker
| Module | Status |
|---|---|
| 1.1 LLM architecture and training revision (45 min) | DONE — THEORY DONE; learner approval CONFIRMED; implementation/tests/evals N/A |
| 1.2 Tokenization, inference and generation (2 hrs) | PENDING |
| 1.3 LLM APIs and model selection (1.5 hrs) | PENDING |
| 1.4 Prompt engineering (1.5 hrs) | PENDING |
| 1.5 Structured outputs (1.5 hrs) | PENDING |
| 1.6 Function calling and tool engineering (2.5 hrs) | PENDING |
| 1.7 LLM orchestration and reliability (3 hrs) | PENDING |
| 1.8 Model evaluation, usage and observability fundamentals (3.25 hrs) | PENDING |

## Active module concept checklist (copied from approved roadmap)
- [x] Token IDs, vocabulary and BPE tokenization
- [x] Tokenization of text, code, numbers and multilingual inputs
- [x] Logits and softmax — theory covered per 2026-12-07 handoff; Experiment 2 verification pending
- [x] Greedy decoding, temperature, top-k and top-p — theory covered per 2026-12-07 handoff; Experiment 2 verification pending
- [ ] Prefill vs autoregressive decoding
- [ ] KV cache — computation vs memory tradeoff (previously studied; revision)
- [ ] Context window and maximum output tokens
- [ ] TTFT, time per output token, throughput and total latency
- [ ] Reasoning tokens and inference budgets
- [ ] Input/output token pricing and cached input tokens

Module 1.1 exposure to logits, softmax and token selection is recorded below; it does not automatically complete Module 1.2's deeper coverage or experiments.

## Completed module 1.1 — learner-confirmed theory handoff (2026-12-06)
- [x] Transformer architecture and causal self-attention — previously covered
- [x] Queries, keys, values and attention — previously covered
- [x] Next-token prediction and autoregressive generation
- [x] Dense models vs Mixture-of-Experts (MoE)
- [x] Total parameters vs active parameters
- [x] Pretraining and self-supervised learning
- [x] Base models vs instruction-tuned models
- [x] SFT, RLHF, RLAIF and DPO — conceptual overview
- [x] Reasoning models and test-time compute

Evidence: learner's explicit completion update and approval in this chat. Theory: THEORY DONE; module: DONE; implementation, tests and evaluations: N/A. No independent assessment or executable verification claimed.

Additional doubts reported resolved: LM Head/logits/softmax, contextualized hidden representations, sampling/token selection, MoE router logits/weighted expert aggregation, model weight storage vs active computation, preference pairs/optimization, training vs test time and test-time compute vs scaling. No outstanding doubts reported.

Confirmed principles: direct provider SDK first; use existing post-trained models; select models using task-specific quality, latency and cost evaluations; no model training or self-hosted inference implementation in current scope.

## Scope boundaries
- Active: Module 1.2 Experiment 2, synthetic sampling algorithm using standard-library math/random. Learner writes one function at a time after contract discussion; review before advancing. Experiment 1 remains DONE. No model inference/API calls or future-module scaffolding.
- Required 1.2 experiments: tokenization DONE; small Python sampling algorithm and short vs long generation latency PENDING. Preserve the full inference lifecycle and all checklist requirements.
- Phase 1 later (not active): direct SDK integration, prompting, structured outputs, tools, orchestration, evals and V0 release. Provider setup dependencies for live latency measurement must be explicitly tracked.
- Out of Phase 1: RAG, LangGraph, MCP/A2A, durable workers, advanced security/caching and other later modules.

## Implementation handoff
Experiment 2 handoff received 2026-12-07. Learner reports LM Head/vocabulary logits, stable softmax, greedy decoding, temperature, top-k, top-p, renormalization, cumulative categorical sampling and entropy theory covered. Proposed file: experiments/sampling.py; synthetic logits [4.0,3.5,2.0,1.0,-2.0] correspond to IDs 0–4 (has,is,was,failed,banana), not actual model output. Scope: stable softmax → greedy → temperature → top-k → top-p → manually weighted sampling with injected seeded RNG → combined pipeline → measured repeated trials. Save automated pytest tests for stated invariants and invalid inputs. No completion or test results claimed yet. Next theory after this experiment: prefill vs autoregressive decoding.

Task 1 proposed contract: `softmax(logits: list[float]) -> list[float]`; non-empty finite logits only, ValueError for empty/non-finite values, preserve order and input, subtract maximum, exponentiate, sum using math.fsum, normalize. O(n) time and O(n) output/intermediate space. No masked infinities in this initial contract; later filters must preserve retained token IDs explicitly. Validation and arithmetic behavior to be reviewed with learner code.

Module 1.2 Experiment 1 handoff received on 2026-12-06. Learner reports theory coverage of token IDs/vocabulary, character/word/subword tokenization, BPE training/inference, byte-level BPE, Unicode/UTF-8, byte concatenation and multilingual/code/number tokenization. Practical verification completed below; learner explicitly requested marking the exercise finished and preparing the handoff.

Scope: standalone tiktoken experiment (handoff prefers `experiments/tokenization.py`), named encoding, byte/token inspection, all specified categories including whitespace/case variants, empty input and six stated invariants. Record actual results and installed versions; require explicit learner completion approval. No BPE implementation, sampling, API calls, application scaffolding or deployment. Work stays in PAIR; learner writes files unless explicitly delegated. Next theory after this experiment: logits/softmax revision.

Task 1 setup verified: Python 3.13.3 with isolated `.venv`, uv 0.13.9, pyproject.toml (`requires-python = ">=3.13"`), .gitignore and uv.lock. Learner installed exact runtime dependency tiktoken==0.14.0 and development dependency pytest==9.2.0; manifest, lockfile and installed metadata agree. Experiment code: experiments/tokenization.py. The preparation-time statements in experiments/module_1_2/README.md are stale; this tracker is authoritative.

## Experiment 1 completion evidence (2026-12-06)

Status: DONE; implementation IMPLEMENTED; bounded local checks VERIFIED; learner completion instruction CONFIRMED. Module 1.2 remains PENDING overall.

Executed `.venv/bin/python experiments/tokenization.py`: eight saved examples, all strict complete-sequence round trips True. Executed supplemental one-off Python assertion harness via `.venv/bin/python -`: imported script with runpy, exercised inspect_text for all 13 inputs, verified reported token count, exact strict decoding, joined token bytes equal original UTF-8, repeated encoding yields identical IDs, empty IDs/bytes, Hindi/emoji preservation. All checks passed. No pytest suite was created or run; supplemental inputs/checks are not persisted in the experiment script. This is a reproducibility limitation, not an unrun test claim.

| Input | Code points | UTF-8 bytes | Tokens |
|---|---:|---:|---:|
| English | 35 | 35 | 6 |
| Emoji | 18 | 24 | 7 |
| Hindi | 31 | 83 | 32 |
| Python code | 43 | 43 | 8 |
| Number | 20 | 20 | 7 |
| Error identifier | 17 | 17 | 7 |
| Trace identifier | 19 | 19 | 9 |
| JSON | 34 | 34 | 9 |
| database | 8 | 8 | 1 |
| leading-space database | 9 | 9 | 1 |
| Database | 8 | 8 | 1 |
| DATABASE | 8 | 8 | 1 |
| Empty | 0 | 0 | 0 |

Case/whitespace token IDs: `database` [12494], ` database` [4729], `Database` [6116], `DATABASE` [47599]. These variants change IDs but not token count in this measurement.

Observations: code points, bytes and tokens measure different things; character count cannot substitute for token measurement. English sentence is longer in code points yet uses fewer tokens than the Hindi/emoji examples. Leading spaces/case affect vocabulary identity. Identifiers and numbers fragment; punctuation can group with neighboring bytes. 🚨 is four UTF-8 bytes split across three tokens (9468,248,101); independent pieces may fail strict UTF-8 decoding while the joined sequence reconstructs exactly. Results are encoding/input-specific, not universal language-efficiency claims. Same input/encoding produces deterministic IDs.

Files created/modified during the exercise: .gitignore, pyproject.toml, uv.lock, experiments/tokenization.py and CURRENT.md; .venv is local and ignored. No API credentials, LLM requests, cloud resources or deployment used. No code changed during final handoff verification; only tracker updated. No runtime blockers found. Future sampling/latency experiments and all phase release gates remain required.

## Acceptance criteria for active module
- Cover all Module 1.2 concepts and explain the inference flow: prompt → tokenization → prefill → KV cache → iterative decoding/sampling → termination.
- Complete the approved tokenization, sampling and generation-latency experiments after the bounded handoff; record actual configuration, commands, results and limitations.
- Verify relevant code behavior and measurements when implemented; do not equate theory completion with experiment verification.
- Resolve doubts and obtain learner approval before marking 1.2 DONE or advancing to 1.3.

## Decisions, evidence and blockers
- Tokenizer experiment implemented and locally verified as recorded above. No cloud resources, deployment or performance benchmark verified.
- Local Python/tokenizer environment verified; cloud access remains unverified. No experiment runtime blockers recorded.
- Phase-level Docker, CI/CD, AWS and release gates remain required as documented in the roadmap; cloud conditional on access/budget.
- Initial repository inspection (2026-12-04): read AGENTS.md, this tracker and the entire 2,767-line roadmap v1.0.0; also inspected README.md. Repository contains only these four documents, with no application code, tests, dependency manifest, Docker configuration or .gitignore.
- Git evidence: `git status --short --branch` reports `No commits yet on main` and all four documents untracked; `git ls-files` is empty. `git log -5 --oneline` cannot run because there are no commits. No commits or staging performed.
- Setup decision: Module 1.1 requires no Python environment, provider credentials, dependencies or cloud provisioning. Defer coding setup until the approved practical slice; retain PAIR mode and await the theory handoff. No tests run because no test suite exists.
- Roadmap discrepancy: the Phase 1 daily schedule note says module estimates total 16 hours, but the listed module durations sum to 16.5 hours. The phase total and daily plan both specify 16.5 hours. Preserve the locked roadmap; flag this arithmetic note for learner review without changing scope.
- Repository recheck (2026-12-05): working tree clean on `main`, tracking `origin/main`; project documents and learning guides are now committed. Earlier no-commit/untracked observations describe the initial inspection only. No executable application or tests present; no tests run this session.
- Proposed agenda recorded on 2026-12-05 followed approved Phase 1 Day 1 (5.5 hours): 1.1 revision (45 min), then conditionally 1.2 (2h), 1.3 (1.5h), initial 1.4 prompt experiments (45 min) and interview revision (30 min). This was a plan, not evidence of completion.
- 2026-12-06 inspection: `git status --short --branch` shows `main...origin/main` with existing CURRENT.md modifications; preserved those changes while updating this tracker. Repository still contains only project documentation and learning guides. No tests run; environment and cloud access remain unverified. No theory blockers reported.

## Next action
Return to PAIR and explain greedy implementation/shared validator and tests. Next: discuss Task 3 temperature scaling contract, finite non-negative temperature validation and temperature-zero greedy path in the eventual combined pipeline before learner implementation. No temperature/filtering/sampling code implemented. Experiment 2 and Module 1.2 remain pending completion.

## Session log
| Date | Module | Work / evidence | Next action |
|---|---|---|---|
| 2026-12-07 | 1.2 / Experiment 2 / Task 2 | User delegated greedy implementation. Added greedy_decode with explicit index scan and strict > comparison for lowest-index ties; O(n) time/O(1) extra space. Extracted existing validation to _validate_logits shared with softmax; no duplicate contract logic. Extended tests for middle/last/negative/singleton/tied maxima, no mutation/stdout and shared invalid-input cases. `.venv/bin/python -m pytest tests/test_sampling.py -q`: 34 passed in 0.03s; direct synthetic example selects ID 0, [1,4,4] selects ID 1; git diff --check passed. Updated tracker and returned to PAIR | Discuss temperature contract next; Tasks 3–8 pending |
| 2026-12-07 | 1.2 / Experiment 2 / Task 1 saved tests | User delegated corrections and saved tests. Return was already dedented on inspection; preserved fix. Cleaned formatting, typed probability list, accurate fsum comment and display naming. Added tests/test_sampling.py covering normalization/cardinality/order, no input mutation or stdout, large logits, shifts, singleton/ties/extreme gap, mixed int/float, empty/non-finite/unsupported inputs. `.venv/bin/python -m pytest tests/test_sampling.py -q`: 17 passed in 0.02s. Script prints all three expected probabilities; git diff --check passed. Task 1 IMPLEMENTED/VERIFIED, remaining sampling tasks pending. Returned to PAIR | Explain tests/capsys, then discuss greedy contract |
| 2026-12-07 | 1.2 / Experiment 2 / Task 1 correction review | Reviewed learner changes and ran script plus runpy inspection. Prior contract/purity changes are present, but return is inside normalization loop: [1000,1001,1002] returns [0.09003057317038046], length 1 instead of 3 and sum 0.09003057317038046. Task 1 remains REVISION. No tests directory or saved suite; source unchanged | Learner dedents return, reruns, then adds saved pytest coverage |
| 2026-12-07 | 1.2 / Experiment 2 / Task 1 recheck | Current script returns probabilities. Ran script and one-off assertion harness: large-logit output [0.09003057317038046,0.24472847105479764,0.6652409557748218]; normalization, probability bounds, shift invariance, input preservation, singleton, ties, extreme gap and invalid empty/non-finite/bool/string inputs passed. Mixed Decimal/float still raises TypeError during subtraction despite acceptance. Confirmed module-load demo output and printing inside softmax; sum/math.fsum, naming and NaN message corrections pending. No saved pytest suite run; source unchanged | Learner fixes remaining contract/purity issues; then saved tests |
| 2026-12-07 | 1.2 / Experiment 2 / Task 1 review | Inspected learner softmax and ran `.venv/bin/python experiments/sampling.py`: printed stable probabilities [0.09003057317038046,0.24472847105479764,0.6652409557748218] for [1000,1001,1002]. One-off runpy harness checked ordinary/large inputs, empty, NaN, infinity, bool, string and mixed Decimal/float. Valid calls return None (missing return); empty/non-finite/type guards reject supplied cases; accepted Decimal mixed with float fails subtraction. Input preserved in exercised valid cases. Import executes demo; uses sum instead of math.fsum. Task 1 REVISION; no pytest suite exists/run; no source edits made | Learner applies focused return/purity/type/numeric/demo fixes, then review and saved tests |
| 2026-12-07 | 1.2 / Experiment 2 / Starter | User delegated file creation only. Added experiments/sampling.py with math import, typed softmax signature, contract docstring and explicit NotImplementedError. No algorithm implemented. Python syntax check passed; no functional tests run. Updated tracker; returned to PAIR | Learner reads approach, then implements stable softmax |
| 2026-12-07 | 1.2 / Experiment 2 / Task 1 | Read sampling handoff, AGENTS.md, tracker and relevant roadmap; inspected files and manifest. Git clean on main, ahead of origin/main by one commit (53df55c tokenization experiment); no push performed. Python 3.13.3, pytest 9.2.0, isolated environment verified. No sampling.py or tests exist. Recorded theory handoff and proposed softmax contract; tracker-only edit, no tests run | Learner implements stable softmax, then review and saved invariant tests |
| 2026-12-06 | 1.2 / Experiment 1 / Final verification | Learner requested finished status and handoff. Re-ran eight saved examples and supplemental comparisons/invariants for 13 total inputs; all assertions passed. Recorded measured counts, case/space IDs, observations and reproducibility limitation (no persisted harness/pytest suite). Experiment 1 DONE; Module 1.2 remains PENDING. Updated tracker only | ChatGPT logits/softmax revision; next bounded handoff |
| 2026-12-06 | 1.2 / Experiment 1 / Documentation | User delegated a top-of-file explanation of the exercise. Added module docstring to experiments/tokenization.py covering text length vs token usage, content/encoding dependence, determinism, byte boundaries, round trips and context/cost implications. Clarified that counts vary rather than being arbitrary. Documentation-only edit; Python syntax parsed successfully; no new runtime verification claimed | Continue pending JSON, whitespace/case comparisons and invariant checks |
| 2026-12-04 | 1.1 | Tracker initialized; curriculum locked, execution not started | Begin theory revision |
| 2026-12-04 | 1.1 | Completed onboarding document/repository inspection; updated CURRENT.md only; theory and verification remain PENDING, implementation N/A | Begin next-token prediction/autoregressive generation in ChatGPT; return with theory handoff before approval to advance |
| 2026-12-04 | 1.1 | User delegated learning folder setup. Added docs/notes/module_1_1/README.md, experiments/README.md and experiments/module_1_2/README.md; linked from README.md. Documentation only; no dependencies, executable exercises or application scaffolding. Validated local Markdown links and Git whitespace check; no executable tests apply. Returned to PAIR; module statuses unchanged | Complete 1.1 theory handoff, then approve 1.2 before implementing its first exercise |
| 2026-12-05 | 1.1 | Rechecked tracker, relevant roadmap sections, notes guide and Git state; recorded conditional Day 1 agenda. Updated CURRENT.md only; no theory completion or implementation claimed | Begin 45-minute 1.1 revision in ChatGPT and return with handoff |
| 2026-12-06 | 1.1 → 1.2 | Recorded learner-confirmed 1.1 DONE / THEORY DONE, all nine concepts and resolved doubts; implementation/tests/evals N/A. Explicit approval received to activate 1.2. Updated CURRENT.md only; roadmap unchanged; no executable tests applicable | Begin token IDs, vocabulary and BPE theory; await bounded experiment handoff; 1.2 implementation PENDING |
| 2026-12-06 | 1.2 / Experiment 1 / Task 1 | Read bounded handoff and inspected repository/environment. Python 3.13.3; pip 25.0.1; uv 0.13.9 available; interpreter is outside a venv; tiktoken/pytest absent for that interpreter. No manifest, lockfile, ignore rules or tests exist. Checked official tiktoken and uv documentation. Updated tracker only; no packages installed or code generated | Learner prepares isolated environment and dependency configuration; review before Task 2 |
| 2026-12-06 | 1.2 / Experiment 1 / Task 1 | User delegated environment preparation. Added .gitignore and generated pyproject.toml with `uv init --bare --python 3.13 --no-workspace --no-python-downloads --no-cache`; created .venv using `uv venv --python 3.13 --no-python-downloads --no-cache`. Verified Python 3.13.3, local interpreter, isolation True, valid TOML and empty dependencies; `git check-ignore` confirms .venv/.env/.env.local exclusions. No packages, lockfile or experiment code created; no application tests run. Returned to PAIR | Explain dependency management; add and verify tokenizer/test dependencies next |
| 2026-12-06 | 1.2 / Experiment 1 / Task 1 | Learner reported successful uv installation. Inspected pyproject.toml/uv.lock and independently read installed metadata with .venv/bin/python: tiktoken 0.14.0, pytest 9.2.0, Python 3.13.3, isolation True. Task 1 setup VERIFIED; no test suite run or experiment completion claimed. Checked official version-tagged tiktoken core API | Learner implements Task 2 basic tokenization; review code and actual output |
| 2026-12-06 | 1.2 / Experiment 1 / Task 2 | Inspected learner-created experiments/tokenization.py: imports tiktoken, sets English input and selects cl100k_base. Encoding/output/round-trip code not yet present; script not run this turn. Updated tracker only | Learner adds UTF-8 encoding, token IDs, strict decoding and labeled output; run and review |
| 2026-12-06 | 1.2 / Experiment 1 / Task 2 | Reviewed completed learner script and reproduced output using `.venv/bin/python experiments/tokenization.py`: cl100k_base, 35 code points, 35 UTF-8 bytes, token IDs [791, 4729, 3717, 706, 4745, 13], 6 tokens, exact complete-sequence round trip True. Task 2 VERIFIED; full invariant tests not yet implemented/run. Learner reiterated explain-then-code PAIR preference. Updated tracker only | Explain individual-token byte API; learner implements Task 3 incrementally |
| 2026-12-06 | 1.2 / Experiment 1 / Completion review | Learner suggested completion. Inspected current script: single English example only; individual-token inspection, comparison inputs, byte reconstruction, determinism and empty-input checks are absent; no test files exist. Task 2 remains VERIFIED; full experiment remains PENDING against the approved handoff. Discussed UTF-8 bytes vs token IDs; learner reported understanding. No code edits or new execution | Complete Task 3, then required input comparisons and invariant checks before completion approval |
| 2026-12-06 | 1.2 / Experiment 1 / Task 3 | Reviewed learner's per-token loop and reproduced output with `.venv/bin/python experiments/tokenization.py`: 791→b'The', 4729→b' database', 3717→b' connection', 706→b' has', 4745→b' failed', 13→b'.'. Raw-byte inspection VERIFIED for English only. Prior summary prints are commented out; restore for final report. Readable display/partial-UTF-8 handling and comparisons/invariants remain pending | Learner adds strict byte decoding with UnicodeDecodeError handling; retain raw bytes and restore summary output |
| 2026-12-06 | 1.2 / Experiment 1 / Task 3 | User delegated readable token display. Edited experiments/tokenization.py: typed raw bytes, strict UTF-8 decode, UnicodeDecodeError fallback label, repr output preserving visible spaces. Ran `.venv/bin/python experiments/tokenization.py` successfully: all six English tokens decode; fallback branch not exercised. Updated CURRENT.md; no invariant suite or multilingual comparisons run. Returned to PAIR | Explain aim, then extend to required comparison inputs and verify partial UTF-8 behavior |
| 2026-12-06 | 1.2 / Experiment 1 / Task 4 | User delegated additive emoji comparison. Refactored shared reporting into typed inspect_text function, retained English and learner notes, restored summary output and added emoji example with main guard. Ran `.venv/bin/python experiments/tokenization.py`: English 35 code points/35 bytes/6 tokens; emoji input 18 code points/24 bytes/7 tokens; both round trips True. 🚨 splits across IDs 9468,248,101 with bytes f0 9f / 9a / a8; partial-UTF-8 handler exercised. No full invariant suite yet. Updated tracker; returned to PAIR | Explain multi-byte characters can span tokens, then learner adds remaining required inputs |
| 2026-12-06 | 1.2 / Experiment 1 / Task 4 | Learner added Hindi input. Reviewed script and reproduced run: 31 code points, 83 UTF-8 bytes, 32 tokens, round trip True. Bytes derive from 26 Devanagari code points × 3 plus 5 spaces × 1. Found global cnt/early-return logic suppressing first two inspections; English/emoji headings print without data in current run. Recommended removing global filtering from inspect_text; no source edits made. Remaining categories and invariant suite pending | Learner removes stateful skip logic and adds remaining comparison examples |
| 2026-12-06 | 1.2 / Experiment 1 / Task 4 | User delegated four comparison additions and skip-logic removal. Edited experiments/tokenization.py: removed cnt/global/early return; added Python code, number, error ID and trace ID examples. Ran `.venv/bin/python experiments/tokenization.py`: all seven examples report full output and exact round trips. New code point/byte/token counts: Python 43/43/8, number 20/20/7, error ID 17/17/7, trace ID 19/19/9. Number fragments: 123,456,789,012,345,678,90; error fragments: E,CONN,REF,USED,:,543,2. JSON, whitespace/case and invariant suite pending. Returned to PAIR | Review observed boundaries, then remaining comparisons |
