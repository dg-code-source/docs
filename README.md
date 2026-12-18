# Experiment folder — AI/LLM reference documents

Status as of 2026-12-18. All news content is cut off at 2026-12-17 unless noted.

## Files

| File | What it is | Size |
|---|---|---|
| `llm-2026-complete.md` | Single-file edition merging Parts I–VI: the news digest, Smol Models, LLM Agents plan/code/case studies, topic checklist, Technical Practicum, and Extended Handbook (items 5–63). | 19,172 lines, 193,844 words |
| `llm-extended-handbook.md` | Split timeless edition: Parts V–VI only (no dated news/checklists), with its own contents and the same `p5s*` / `p6s*` anchors. Companion to `llm-news-2026.md`. | 5,841 lines, 42,365 words |
| `llm-news-2026.md` | 2026 LLM news digest: 28 sections, front matter, linked TOC, glossary and 2027 outlook. All sections expanded to ≥5x the original draft. | 9,573 lines, 115,838 words |
| `smol-models.md` | Practical reference on small language models: 26 sections + appendices A–H. Appendices moved after the sections on 2026-12-18; added Evaluation, Ecosystem, Future directions. | 1,939 lines, 18,418 words |
| `llm-agents-topics.md` | Study/build plan, topic list, working reference code (Part 2A), seven case-study designs, top 25 agents, projects and sources. | 1,779 lines, 16,742 words |
| `llm-technical-practicum.md` | Part V: 15-chapter hands-on practicum (QLoRA, preference tuning, merging, CPT, synthetic data, distillation, evaluation, retrieval, constrained decoding, math, GPU performance, engines, quantization, interpretability, diagrams). Includes the Group A fixes and parenthetical hardware notes. | 2,849 lines, 18,065 words |
| `smol-models-topics.md` | Condensed 18-area topic checklist mapped to Parts II and V. | 22 lines |
| `verify_handbook.py` | Automated documentation check: compiles fenced Python, checks anchors/duplicate anchors/internal links, and validates Markdown table column counts. Compile-only; never executes snippets. | 169 lines |
| `smol-models-expansion-plan.md` | Original expansion roadmap; kept for history, checklist marked done. | 102 lines |
| `expansion-pending.md` | Progress record for the 5x expansion of `llm-news-2026.md` (complete). | 41 lines |

Related code lives one level up in `../`: `colab_demo.py` and `train_chah.py`
(both compile; not run as part of the documents).

## How to read the deliverables

- **Combined edition:** start with `llm-2026-complete.md`; Part I is the dated
  2026 news and evidence snapshot, Parts II–IV are the small-model/agent field
  guides and checklists, and Parts V–VI are the durable practical companion.
  Part I now has a "Practical companion to Part I" cross-reference block before
  Part II; Part VI §10.4 has the reverse topic map/glossary.
- **Split editions:** read `llm-news-2026.md` for the dated 2026 news and
  `llm-extended-handbook.md` for the timeless methods (Parts V–VI). Anchors are
  stable across the combined and split files; Part VI's news-to-practice map
  references Part I sections by number because the split handbook does not
  contain Part I.
- **News:** start with the **Start here** block in `llm-news-2026.md`
  (twelve-line summary, 2026 by the numbers, confidence labels, reading paths),
  use the linked TOC, then check Sec. 25.1 for methodology/biases and Sec. 26
  for known conflicts and the verification queue before citing a figure.
- **Part VI contents:** ten sections covering training extensions, model editing,
  data, retrieval/context/KG, evaluation/integrity, serving/systems,
  safety/privacy, domains/modalities, theory, and document-level work (status,
  key numbers, verifier, cross-links/glossary, dated/timeless split, curriculum,
  capstone projects, course comparison).

## Confidence and caveats

- Figures in the news digest come from public sources, vendor announcements,
  GitHub/HF snapshots and trackers; nothing was independently reproduced. Star/
  download counts are point-in-time (9–17 Dec 2026) and measure attention, not
  quality or real usage. "Vendor-reported", "reported", "estimate" and
  "speculative" labels are defined in the front matter and Sec. 25.1.
- The 2026-12-18 revision added Part V and the Phase 0–4 technical additions;
  later on 2026-12-18 it added Part VI (items 5–63), the split
  `llm-extended-handbook.md`, and `verify_handbook.py`, then corrected the
  key-numbers sheet, fixed the GRPO recipe to use LoRA and four-completion
  groups, and removed drifted item tags from Part VI §§7–8.
- No GPU benchmark numbers were measured for this edition. Part V §1.8 and §7
  and Part VI §10.1 provide protocols/status; treat all performance figures
  marked estimate/illustrative or "to measure" as unmeasured. See Part VI §10.1
  for what was syntax-checked/smoke-tested (combined doc checks; Part III mock
  agent/eval and MCP test) versus what requires real hardware/models.
- The news file's grouping/claims were preserved, not independently re-verified
  in this revision.

## Verification commands

```bash
python3 verify_handbook.py llm-2026-complete.md llm-extended-handbook.md
wc -l -w llm-2026-complete.md llm-extended-handbook.md
grep -n '^## [0-9]*\. ' llm-news-2026.md      # 28 sections
grep -c '^## [0-9]*\. ' smol-models.md        # 26 numbered sections
grep -c '<a id="s' llm-news-2026.md           # 28 anchors
grep -c '<a id="p5s' llm-technical-practicum.md  # 15 Part V anchors
grep -c '<a id="p6s' llm-2026-complete.md     # 10 Part VI anchors
grep -c '<a id="part' llm-2026-complete.md    # 6 part anchors
```

Last local verifier result on 2026-12-18:
`llm-2026-complete.md` — 59 Python blocks, 61 anchors, 61 internal link targets
(0 missing), 162 tables, 0 errors;
`llm-extended-handbook.md` — 49 Python blocks, 27 anchors, 25 internal link
targets (0 missing), 25 tables, 0 errors.

## Possible next work

- Run `python3 verify_handbook.py ...` in CI for every edit; keep anchors stable.
- Re-snapshot GitHub stars and HF download counts before publishing; add real
  URLs for sources only when verified (none invented here).
- Execute the 8 GB GPU QLoRA benchmark (Part V §1.8), the lm-eval/statistics
  examples, and the Part III/Part VI protocols on real hardware; fill the
  "to measure" tables with results and record hardware/library versions.
- Test the mature `agent_loop.py` / `mcp_calculator.py` / `eval_harness.py` with
  a real OpenAI-compatible server and add results to the case-study sheets.
- Run authorized red-team/privacy/domain pilots (Part VI §7–8) with human review
  and legal/privacy sign-off before making safety, leakage or quality claims.
- Consider updating the news source for events after 2026-12-17 and keeping
  dated corrections in Sec. 26.

## Later 2026-12-18 additive updates

- Added missing 2025–2026 engineering topics strictly additively to
  `llm-extended-handbook.md`, `llm-news-2026.md`, and `llm-2026-complete.md`
  (post-GRPO/RLVR variants, EAFT, Search-R1/ToolRL/GenRM, SimPO/CPO, RLMs,
  ColPali/ColQwen, HippoRAG/LightRAG, disaggregated P/D + Mooncake/NIXL/LMCache,
  DuoAttention/KVzip/KIVI/TurboQuant, llm-d/NVIDIA Dynamo/AIBrix, FlashAttention-4,
  TileLang/Helion/FlashInfer/ThunderKittens, XGrammar/LLGuidance, suffix
  decoding, AAIF/MCP Apps/A2A/AG-UI/OTel GenAI, CaMeL/Instruction Hierarchy/CC++,
  Emergent Misalignment/Subliminal Learning/Crosscoders, AgentDojo/InjecAgent/WebArena/OSWorld,
  SPIFFE/SLSA/C2PA, and the EU AI Act GPAI Code of Practice three-chapter breakdown).
- Added `--check-sync` to `verify_handbook.py`, executable smoke tests in
  `test_handbook_snippets.py`, and CI verification in `.github/workflows/verify.yml`.
- Added a follow-up AI-methods pass covering `FlexAttention`, `Marlin`,
  batch-invariant deterministic kernels, `Ultra Ethernet`, `Mamba-3` / `RWKV-7` /
  `xLSTM` / `RetNet`, `Muon` / `SOAP` / `AdEMAMix` / `Prodigy` / `AlphaEvolve`,
  `Late Chunking` / `BM25S`, `FineMath` / `MegaMath` / `The Stack v2` /
  `OpenThoughts` / `Tülu 3`, `BatchTopK` / `Matryoshka SAEs` / attribution
  graphs, `Deferred Tool Loading` / `PTC` / `Playwright MCP` / `Stagehand` /
  `Firecracker` / `gVisor` / `Kata Containers` / `E2B`, and `AI Control` /
  `Trusted Monitoring` / `GCG` / `AutoDAN` / `Crescendo`.

```bash
python3 verify_handbook.py --check-sync llm-2026-complete.md llm-extended-handbook.md llm-news-2026.md
python3 -m unittest -v test_handbook_snippets.py
```
