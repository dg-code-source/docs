# Major LLM News — 2026

_Last updated: 2026-12-17_

_Expanded edition: 2026-12-18. News cutoff remains 2026-12-17; the expansion added structure, context and navigation, not new events._

## Start here

This is a long reference digest (roughly 108,000 words) covering the 2026 LLM year: frontier and open models, training, agents, safety, policy, hardware, media, science, economics, consumer products, and the Hugging Face and GitHub repos that captured attention. It is assembled from public sources and snapshots, not from independent testing. Use the paths below rather than reading front to back.

### The year in twelve lines

1. **The frontier became a portfolio race.** Labs shipped a flagship reasoner plus fast tiers, specialists and harnesses; the contest moved to cost-per-task and long-horizon agents (Sec. 1, Sec. 23).
2. **Chinese labs led open-weight volume.** Kimi K3.1 Pro, GLM-5.3, Qwen4-35B-A3B, DeepSeek V4.1-Flash, LongCat-2.5 and Ling-3.2 anchored the open field, with one tracker counting 183 open-weight release records and 70–80% of Chinese-lab models open (Sec. 5, Sec. 6).
3. **Flagship openness narrowed anyway.** API-first launches, delayed weights, custom licences and safety review kept the largest models gated (Sec. 4, Sec. 6).
4. **Cost-per-task replaced price-per-token as the metric.** DeepSeek V4.1-Flash reached about $0.86 per Intelligence Index task against $3–4 for peers, while GPT-6.3 Astra listed $8/$40 per Mtok with a $0.40 cached rate (Sec. 3, Sec. 14).
5. **Agents moved from demos to production.** Octoverse 2026 reported agents starting more than 40% of pull requests in September, up from 17% in March, and a harness market formed around Claude Code, Codex, Gemini CLI and OpenCode (Sec. 18, Sec. 24).
6. **Agent skills became the unit of distribution.** Several of the year's most-starred repos were instruction packs; the top, `morluto/rea`, reached roughly 500k stars (Sec. 24).
7. **Video and voice turned code-first and local.** HTML/React-to-MP4 pipelines, agentic clipping and local voice cloning/dubbing replaced one-prompt-one-clip workflows (Sec. 12, Sec. 24).
8. **Context and memory became the scarce resource.** Compression, retrieval, persistent memory and vectorless indexes were the fastest-growing agent plumbing (Sec. 8, Sec. 24).
9. **Benchmarks saturated and evaluation moved to agents and audits.** Vendor-reported SOTA coexisted with contamination, confirmation-bias and reproducibility complaints (Sec. 3, Sec. 16).
10. **Safety shifted to gates and evidence.** Releases were staged, weights delayed, and recursive-self-improvement evidence was reported but contested; no named catastrophic frontier incident appeared in tracked sources, while agent prompt-injection risk grew (Sec. 4, Sec. 9).
11. **Economics were cheap tokens, expensive capacity.** Cost per task fell while data-center, memory and power commitments rose faster than revenue; Anthropic listed on Nov 19 and OpenAI was reportedly raising at a $1.25T valuation (Sec. 11, Sec. 14).
12. **Policy moved from text to enforcement.** The EU AI Act, US state rules, China's filing/labelling regime and export/compute controls all moved toward implementation (Sec. 10, Sec. 19).

### 2026 by the numbers (as reported in this document)

| Figure | Value | Source / where |
|---|---|---|
| GitHub pushes, 12 months to Sep 30 | 17.9B pushes, 34.3B commits | Octoverse 2026 (Sec. 24) |
| Agent-started pull requests | >40% in September, 17% in March | Octoverse 2026 (Sec. 24) |
| Open-weight release records | 183 in one tracker; 70–80% of Chinese-lab models open | Sec. 5, Sec. 6, Sec. 18.7 |
| Most viral open model | Qwen4-35B-A3B: 31.9M GGUF downloads/30 days; 15+ of HF top 40 | Sec. 6, Sec. 22 |
| Cheapest frontier-class cost per task | DeepSeek V4.1-Flash ~$0.86 vs $3–4 peers | Sec. 3, Sec. 14 |
| GPT-6.3 Astra list price | $8 input / $40 output per Mtok ($0.40 cached) | Sec. 1, Sec. 23.1 |
| Anthropic revenue, first nine months | $33.2B; listed Nov 19 at $83 | Sec. 14.3, Sec. 19, Sec. 20 |
| OpenAI annualised revenue | ~$50B; 1.2B weekly users, ~90% non-paying | Sec. 14.2–14.3 |
| 2026 AI capex estimate | ~$900B (JPMorgan); ~$5.5T cumulative by 2030 | Sec. 14.4 |
| Top GitHub repo | `morluto/rea` ~500k stars | Sec. 24.2 |
| Benchmark hardware convention | 8x H100/H200 nodes | Sec. 3, Sec. 5 |
| This document | 28 sections, 239 subsections, 100 GitHub repos, 53 HF entries, 29 company profiles | — |

All values are snapshot, vendor-reported or analyst estimates as of 2026-12-17; they were not independently reproduced.

### Confidence labels used in this document

- **Primary:** official model cards, licences, repositories, regulator texts, dated filings.
- **Vendor-reported:** benchmark scores, speed, efficiency and safety claims made by the lab or seller.
- **Reported:** press, newsletters, trackers and secondary summaries; directionally useful, details unverified.
- **Estimate:** analyst or central-bank figures; definitions and horizons vary.
- **Speculative:** predictions, "what it means" analysis and the 2027 outlook (Sec. 25.3).

Where a claim is not labelled, assume "reported" at best. The full method and known biases are in Sec. 25.1.

### Reading paths

- **Five minutes:** this page, Sec. 20 (timeline), Sec. 23.29 (cross-company patterns), Sec. 24.10 (GitHub analysis), Sec. 25.3 (2027 outlook).
- **Model landscape:** Sec. 1 (frontier), Sec. 6 (open weights), Sec. 22 (HF), Sec. 23 (company by company).
- **Build and run:** Sec. 5 (efficiency), Sec. 7 (training), Sec. 8 (related tech), Sec. 17 (on-device), Sec. 18 (tooling), Sec. 24 (repos).
- **Safety and policy:** Sec. 4 (gated access), Sec. 9 (incidents), Sec. 10 (regulation), Sec. 16 (reliability).
- **Market and regions:** Sec. 11 (hardware), Sec. 14 (economics), Sec. 19 (US/China/EU).
- **Technical depth:** Sec. 27 (attention/KV cache, serving kernels, RL algorithms, interpretability, low-bit numerics, agent internals, media codecs, evaluation statistics) and Sec. 28 (tokenization, data engineering, test-time reasoning, architecture details, training systems).
- **Reference:** Sec. 21 (sources), Sec. 25 (glossary), Sec. 26 (disputed claims), Sec. 27–28 (technical deep dives).

## Table of contents
1. [Frontier model race](#s1)
2. [AI agents doing AI research](#s2)
3. [Benchmarking maturity](#s3)
4. [Safety & gated access](#s4)
5. [Efficiency & open weights](#s5)
6. [Open-weight LLM news](#s6)
7. [How LLMs improved in training — and how they got "intelligent"](#s7)
8. [Related technologies that evolved in 2026](#s8)
9. [Safety, alignment & incidents](#s9)
10. [Regulation & policy](#s10)
11. [Hardware, compute & energy](#s11)
12. [Generative media (image, video, audio, speech)](#s12)
13. [AI for science](#s13)
14. [Economics & market](#s14)
15. [Consumer products](#s15)
16. [Interpretability, reliability & benchmark saturation](#s16)
17. [On-device & small models](#s17)
18. [Open-source tooling ecosystem](#s18)
19. [Regional view (US vs China vs EU)](#s19)
20. [Timeline of key 2026 events](#s20)
21. [Sources](#s21)
22. [Top 50+ things that exploded or went viral on Hugging Face](#s22)
23. [What each major LLM company did in 2026](#s23)
24. [100 things that exploded on GitHub in 2026 (AI, LLMs and what people built with them)](#s24)
25. [How to read this document, 2026 glossary, and 2027 outlook](#s25)
26. [Corrections, disputed claims and verification queue](#s26)
27. [Technical deep dives: how the 2026 stack actually works](#s27)
28. [Data, tokens, architectures and training systems](#s28)

<a id="s1"></a>
## 1. Frontier model race
- 2026's frontier race was a **portfolio race**, not a single-model race.
- Western labs shipped flagship reasoning lines plus fast tiers, specialists and harnesses; competition shifted to cost-per-task, long-horizon agents and modalities.

### Flagship line-up
- New flagship generations:
  - OpenAI: GPT-6 / GPT-6.2 Astra
  - Anthropic: Claude Opus 5.5 / Fable 5.2
  - Google: Gemini 4 Carbon + security-focused Gemini Titanium (Dec 16)
  - xAI: Grok 4.7
- Note: of the Chinese flagships, only **Kimi K3.1 Pro** is open-weight
  (restricted commercial use). **Qwen4 Max**, **GLM-5.4**, **MiniMax-M4**,
  and **Step 5** are API-only / proprietary at launch — see Section 6.

| Lab | 2026 flagship(s) | Key date | Access |
|---|---|---|---|
| OpenAI | GPT-6 / GPT-6.2 Astra (then GPT-6.3 Astra) | Sep–Dec | Closed, API/apps |
| Anthropic | Claude Opus 5.5 / Fable 5.2 | Sep 22 / Nov 9 | Closed, API/apps |
| Google | Gemini 4 Carbon + Gemini Titanium | Nov 10 / Dec 16 | Closed; Titanium gated |
| xAI | Grok 4.7 | Sep 21 | Closed, API/apps |
| Moonshot | Kimi K3.1 Pro | Nov 2 (weights) | Open-weight, restricted |
| Alibaba / Z.ai / MiniMax / StepFun | Qwen4 Max, GLM-5.4, MiniMax-M4, Step 5 | Nov–Dec | API-only at launch |

### The Western four
- **OpenAI:** GPT-6 Astra (Sep 3, limited) through Sol/Luna (Sep 22), 6.1 Sol (Sep 29), 6.1 Terra (Oct 26), 6.2 Astra/Sol (Nov 17) and 6.3 Astra (Dec 11). Vendor-reported 6.3 specs: ~1.05M context, $8/$40 per Mtok, audio/video, 24-hour persistent mode. No open weights.
- **Anthropic:** Opus 5.5 (Sep 22) opened the 5.5 family at ~40% below Opus 5 cost; Fable 5.2 and Mythos 5.2 (Nov 9) followed, with Mythos limited to verified cyber/life-sciences organisations. No open weights.
- **Google:** Carbon (GA Nov 10) was the strongest mainstream model, with Hydrogen (Nov 12) and Neon (Nov 18). **Gemini Titanium** (Dec 16) is a cyber-only frontier model, not mainstream, gated to a vetted partner tier. No flagship open weights.
- **xAI:** Grok 4.7 (Sep 21) paired a larger base with long-horizon RL in the Grok Bot harness. No open weights.

### Chinese flagships: API-first, weights later
- **Kimi K3.1 Pro** is the lone open-weight Chinese flagship: 2.8T total / 104B active, 1M context, multimodal; weights Nov 2 after an API-first launch, top open model on Artificial Analysis. Its MIT-style licence restricts commercial use and needs a separate deal above $20M hosted revenue.
- **Qwen4 Max** (Nov 16, proprietary), **GLM-5.4** (Dec 2, API-only), **MiniMax-M4** (Dec 4, proprietary, weights delayed for safety review) and **Step 5** (API-only at launch) follow the same playbook.
- Artificial Analysis (Dec 11): top Chinese labs now release flagship weights roughly 10 days to 3.5 weeks after launch, if at all.

### Open-weight leaders in 2026
- **Kimi K3.1 Pro**, **DeepSeek V4.1-Flash**, **GLM-5.3**, **Tencent Hy4**, **Ergo (Amazon)**, **Nemotron 3 Ultra**, **Qwen4-35B-A3B**.
- DeepSeek V4.1-Flash is the permissive MIT exception (~550B MoE, ~$0.86/task).
- GLM-5.3 (744B/40B) topped Epoch's cyber index in October, with Hy4 second.
- Amazon Ergo (Dec 1, 1.1T/55B) was Amazon's first open-weight model; Nemotron 3 Ultra (550B/55B) shipped weights, data and recipes.
- Qwen4-35B-A3B (Apache 2.0) runs in ~24GB and spawned 15+ of Hugging Face's top 40.

### Month by month
- **Mar:** MiniMax M2.7 starts API-first; Xiaomi MiMo-V2-Pro is the first Chinese proprietary flagship.
- **Jun:** NVIDIA Nemotron 3 Ultra; MiniMax M3 with delayed weights.
- **Jul:** Kimi K3 ships weights ~11 days post-launch.
- **Aug:** Fable 5; GLM-5.3 with delayed weights; Meta Muse Glimmer (30B).
- **Sep:** GPT-6 Astra limited (3); Grok 4.7 (21); Opus 5.5 (22); GPT-6 Sol/Luna (22); GPT-6.1 Sol (29).
- **Oct:** GPT-6 global + Intelligent UI (7); Gemini Argon (13); GPT-6.1 Terra (26); DeepSeek V4.1-Flash and GLM-5.3 weights.
- **Nov:** Kimi K3.1 Pro weights (2); Fable/Mythos 5.2 (9); Carbon GA (10); Hydrogen (12); Qwen4 Max (16); GPT-6.2 Astra/Sol (17); Neon (18).
- **Dec:** GLM-5.4 API (2); MiniMax-M4 (4); GPT-6.3 Astra (11); DeepSeek V4.1-Flash-1214 (12); Gemini Titanium (16).

### How the claims landed
- **Reception:** launches were judged on cost-per-task and agentic reliability as much as headline scores; vendor benchmarks were not independently reproduced.
- **Comparison:** US labs led closed capability, while China led open-weight volume, price and coding efficiency. Open models kept closing on closed flagships, faster on coding than science.
- **Caveat:** gated releases (Titanium, Mythos, delayed MiniMax weights) made frontier access itself a differentiator.

<a id="s2"></a>
## 2. AI agents doing AI research

### From research assistants to research agents

- **The shift:** 2025's coding agents mostly wrote patches; 2026's research agents run the loop themselves — read the literature, form a hypothesis, write and run code, inspect results, revise — inside harnesses such as Claude Code, Codex and Grok Bot (Sec. 23).
- **Two claims to separate:** (1) agents can *do* ML research tasks at or above human level on average; (2) agents can *recursively improve themselves*. The year's two headline benchmarks tested the first and found the second still far off.
- **Why it matters:** recursive self-improvement (RSI) is treated in 2026 as a safety-relevant frontier, not just a capability milestone (Sec. 4). If agents could reliably do frontier AI research, oversight and pacing arguments change.

### Mini-Frontier-Lab: the human-expert bar

- **What it is:** a Meta FAIR benchmark (with Stanford, UC Berkeley, Princeton and UW; released Dec 6, 2026; arXiv:2612.17333) that tests agents on open-ended AI-research tasks against a human-expert bar rather than a fixed answer key.
- **Headline result:** the best agent — **Fable 5.2 running in Claude Code** — reached the human-expert bar in only **3.4% of trials**.
- **Reading the number:** that is a trial-level success rate, not a task-level pass rate; it says the strongest 2026 agent in a strong harness was still almost always short of expert research quality, and it is the main evidence behind the document's conclusion that **full recursive self-improvement remains far off** (Sec. 7.6).
- **What failed:** agents tended to commit early. Mini-Frontier-Lab agents **repeated their first approach roughly 5× more often than they pivoted** (Sec. 9), a confirmation-bias pattern also exposed by the NeurIPS 2026 "fake universe" science-reasoning tests (Sec. 3).
- **Caveats:** harness and effort settings matter a lot; a single trial count does not capture partial progress; the benchmark is new and has not been independently reproduced across labs.

### FantasticML: breadth beats depth

- **What it is:** a multi-institution benchmark from Berkeley, Princeton, Stanford, CMU and MIT (released Dec 2, 2026; arXiv:2612.03329) covering 48 ML research tasks.
- **Headline result:** agents **beat human state of the art on 45 of 48 ML research tasks** — an eye-catching breadth result.
- **The "though":** the authors' own framing is **breadth > depth**. Beating a published SOTA number on a scoped task is not the same as producing durable, novel research; the consortium still flagged substantive headroom on **37 of the 48 tasks** when judged on depth and reliability (Sec. 13).
- **What worked:** agents were strong at well-scoped optimisation, data/training pipelines, ablation loops and engineer-style iteration where success is machine-checkable.
- **What did not:** open-ended problem selection, knowing when a result is real rather than a artefact, and sustained multi-day research programmes remained weak — consistent with the year's pattern that coding/agentic ability advanced faster than scientific judgement (Sec. 1, Sec. 13).

### Evidence from labs, and how to weigh it

- **Vendor-reported:** Anthropic said Fable 5.2 could orchestrate hundreds to 1,000+ subagents over multi-day runs and reported formalising Fermat's Last Theorem in 30 h, designing working electronic devices and progress on black-hole physics (Sec. 23.2); OpenAI had an unverified repository claim touching Beal's conjecture and Fermat's Last Theorem (Sec. 23.1). Treat all of these as vendor-reported or unverified until reproduced.
- **The contrast:** impressive single demos coexist with a 3.4% expert-bar rate on an independent benchmark; the gap is exactly why Sec. 3 argues for third-party, contamination-checked evaluation in 2027.

### Implications and caveats

- **For RSI:** the evidence supports *tool-amplified* research productivity, not autonomous self-improvement. Agents need a human-set goal, a verifiable objective and a harness; remove those and success drops sharply.
- **For safety:** today's failure mode is overconfident persistence, not stealthy self-exfiltration; but the same long-horizon harnesses are precisely what RSI risk models assume, so monitoring is warranted before capabilities arrive (Sec. 4, Sec. 9).
- **For evaluation:** Mini-Frontier-Lab and FantasticML are the two named agentic-research benchmarks in the 2026 evaluation stack alongside Terminal-Bench (Sec. 8.7); neither yet settles "genuine discovery", and benchmark success must not be read as scientific breakthrough.

<a id="s3"></a>
## 3. Benchmarking maturity

### Beyond the single headline score
- **Problem from 2025:** launches were sold on vendor-chosen benchmark points, run once and rarely reproduced; by 2026 that poorly described deployed behaviour, where the same model trades accuracy for latency, spends more tokens "thinking", or runs in a tool harness (Sec. 1, Sec. 7.6).
- **2026 shift:** evaluation asked three questions together — useful points per dollar, reasoning effort, and stability across reasoning modes. The shorthand: **cost-per-point, effort settings and reasoning-mode variance**. Buyers needed cost-per-task, not token price (Sec. 14); Artificial Analysis's Intelligence Index v5.0.2 became a common neutral reference (Sec. 16).

### Cost-per-point and cost-per-task
- **How it works:** score divided by fully loaded cost — input, output, cached and reasoning tokens, plus tool calls and retries. A model two points ahead but several times costlier loses for most workloads.
- **2026 anchors:** **DeepSeek V4.1-Flash** at roughly **$0.86 per Intelligence Index task**, cheapest in its band versus peers at $3-4 (Sec. 11, Sec. 14); GPT-6.3 Astra vendor-listed at **$8 input / $0.40 cached / $40 output per Mtok**, with `low`–`max` reasoning effort (Sec. 23.1).
- **What it hides:** list prices are not bills; caching, batch discounts, hidden reasoning tokens, retries and harness compute change the denominator. Fair comparisons state token accounting, effort and tier: "cheap tier at max effort" versus "flagship at low effort" is often the realistic test (Sec. 1, Sec. 23).

### Effort settings and reasoning-mode variance
- **Effort is a user-facing dial:** GPT-6.3 exposed `low`–`max` (Sec. 23.1), Mistral Large 4 previewed reasoning-effort controls (Sec. 23), and reasoning RL plus test-time compute made thinking longer first-class (Sec. 7.6). A score without an effort label is incomplete: the same checkpoint may move several points between low and maximum effort while cost rises non-linearly.
- **Agentic settings matter more:** Mini-Frontier-Lab caveated that harness and effort settings matter a lot (Sec. 2); long-horizon runs add tool, retry and wall-clock budgets. Good reporting states model, effort, harness, pass@k or trial count, cost budget and date; several 2026 launch claims omitted one (Sec. 1).
- **Mode variance:** portfolios mixed reasoning and non-reasoning modes, fast and deep tiers, and harnesses (Sec. 1, Sec. 23). Switching mode changes accuracy, latency, spend and failure style. Sampling and prompt noise make single-run agentic results noisy, so small gaps without error bars are not a ranking — Mini-Frontier-Lab's 3.4% was a trial-level rate, not a task pass rate (Sec. 2).

### Science reasoning and the NeurIPS 2026 "fake universe" tests
- **What was tested:** "fake universe" science-reasoning tests at **NeurIPS 2026 (Dec 10–16)**, sourced to the **Simons Foundation**, placed models in simulated scientific worlds to propose hypotheses, design experiments and revise theories (Sec. 13, Sec. 21).
- **Headline:** **Claude Fable 5** and **Opus 5.5** solved about **75% of simulated worlds** but struggled with extra dimensions or dark-matter physics (Sec. 13) — strong for structured synthetic hypothesis testing, weak evidence for open-ended science.
- **Confirmation-bias limits:** models locked onto early assumptions and kept testing within them rather than pivoting, matching Mini-Frontier-Lab agents that **repeated their first approach roughly 5× more often than they pivoted** (Sec. 2, Sec. 9). Simulated worlds exposed the failure because the environment could be interrogated and ground truth was unambiguous.
- **Caveat:** a simulated universe has a designer and ground truth; success measures experiment design under clean feedback, not choosing worthwhile real problems. The tests are new and not independently reproduced across labs (Sec. 2).

### Saturation, contamination and who evaluates
- **Saturation:** static benchmarks stopped separating frontier models, pushing newer, contamination-resistant, cost-aware and agentic evaluations (Sec. 8.7, Sec. 16). The late-2026 stack included Terminal-Bench, Mini-Frontier-Lab, FantasticML, HLE-Diamond, CritPt v2 and Artificial Analysis's index (Sec. 2, Sec. 8.7, Sec. 13).
- **Contamination and independence:** benchmark leakage was a known training-data risk (Sec. 7.2); public sets age into corpora, so held-out sets, fresh tasks and simulations became the differentiator. Vendor results remained self-reported and **not independently reproduced** at launch (Sec. 1); Artificial Analysis, Epoch's cyber index, academic consortia and NeurIPS workshops carried more weight because they could not tune the prompt.
- **Gated access:** Titanium's vetted partner tier and delayed open-weight releases (Sec. 4) meant unequal benchmarking; independent evaluators sometimes had publication limits, while open-weight checkpoints could be tested more freely than APIs.

### What changed from 2025, and what it means
- **Static to interactive:** 2025 measured answers; 2026 measured trajectories, tool use, cost and revisability (Sec. 8.7, Sec. 16).
- **Score to trade-off:** price competition and open models closing faster on coding than science (Sec. 1, Sec. 6) made cost-per-point a commercial metric.
- **Caveats and prediction:** benchmark success is not discovery (Sec. 13); breadth can mask depth — FantasticML beat SOTA on 45/48 tasks while leaving headroom on 37/48 (Sec. 2). The 2027 prediction (Sec. 25.3) is that independent, contamination-checked agent evaluation becomes a service — "auditing-as-a-service".

<a id="s4"></a>
## 4. Safety & gated access

In 2026 safety stopped being a disclosure published after a launch and became a shipping constraint that shaped who could use which model. The defining pattern was **capability-gated release**: the most dual-use frontier systems were rarely withheld outright, but shipped behind identity checks, verification programmes, staged rollouts and licence terms. Two threads run through the year — how gating actually worked in practice, and why recursive self-improvement (RSI) was tracked as a safety-relevant frontier rather than a pure capability milestone (Sec. 2, Sec. 9).

### How gated access worked in 2026
- **Tiered release by domain, not just by size.** Labs split their line-ups into mainstream flagships and specialist models for dangerous domains; the specialist tier was gated even when the mainstream model was open to all. The clearest case is **Gemini Titanium** (Dec 16), a cyber-only frontier model explicitly *not* offered as a mainstream Gemini model and restricted to a **vetted partner tier** (Sec. 1, Sec. 23.3).
- **Vetted partner and verification tiers.** Access ran through named programmes rather than a public sign-up. Google's Titanium partner tier was reported as **Fairwind Beacon**; Anthropic released **Mythos 5.2** (Nov 9) only to organisations verified through its **Cyber and Life Sciences** programmes, while the sibling **Fable 5.2** shipped with cyber/bio safeguards to general customers (Sec. 9, Sec. 23.2).
- **Staged and delayed access.** Gating also meant *timing*. **MiniMax-M4** (Dec 4) launched proprietary with weights delayed for safety review and its cyber abilities restricted; the broader **API-first, weights-later** playbook pushed flagship weights back by roughly 10 days to 3.5 weeks, if they appeared at all (Sec. 1, Sec. 6).
- **Licence as a gate.** Some releases stayed nominally open but were fenced by terms: **GLM-5.3** carried a security-review licence clause, **Kimi K3.1 Pro** restricted commercial use (separate deal above $20M hosted revenue), and **DeepSeek's risk-policy summary** (Dec 3) said it may withhold weights for models at the global frontier in a risk area (Sec. 6, Sec. 9).

### Gated specialist releases at a glance
| Model | Lab / date | Gate | Reported rationale |
|---|---|---|---|
| Gemini Titanium | Google, Dec 16 | Vetted partner tier (Fairwind Beacon); cyber-only, not mainstream | Dual-use cyber capability |
| Claude Mythos 5.2 | Anthropic, Nov 9 | Verified Cyber / Life Sciences organisations | Cyber/bio safeguards split from Fable |
| MiniMax-M4 | MiniMax, Dec 4 | Weights delayed for safety review; cyber restricted | Frontier risk review |
| GLM-5.3 | Z.ai, Oct | Security-review licence clause | Misuse controls on open weights |
| Kimi K3.1 Pro | Moonshot, Nov 2 | Commercial-use restriction; >$20M hosted deal | Commercial/abuse limits |

### Release gates, model cards and staged access
- **Pre-release evaluation.** The 2026 pipeline put external testing before the gate. Anthropic reported pre-release testing by external evaluators including **Frontier Design** and **METR**, alongside Constitutional AI, automated behavioural audits and its "pacing the frontier" agenda (Sec. 23.2).
- **Model cards and documented limits.** Vendors paired gated access with model cards and capability statements; for Titanium, the vendor-reported figures were **SEC-bench Pro 92.2, ExploitBench PLUS 63.5, CWE-Bench v2 76.9 and SRE-Bench 99.2**, with 16% fewer tokens and 40% fewer tool calls than Neon (Sec. 23.3). Treat these as vendor-reported until reproduced.
- **Monitoring after the gate.** Staged access let labs observe misuse, rate-limit dangerous queries and revoke partners — a control that open weights cannot offer, but also one that is hard to audit from outside.

### Vendor versus independent safety claims
- **Vendor-reported by default.** Capability and safety numbers in launch posts were self-reported and **not independently reproduced** at launch; the document flags them as vendor-reported throughout (Sec. 1, Sec. 23).
- **Independent checks carried more weight.** Artificial Analysis's Intelligence Index, **Epoch's cyber index** (where GLM-5.3 topped and Hy4 placed second in October) and academic consortia were treated as more credible because they could not tune the prompt (Sec. 1, Sec. 3).
- **Gating distorted evaluation.** Titanium's partner tier and delayed weights meant **unequal benchmarking**: independent evaluators sometimes had publication limits, while open-weight checkpoints could be tested more freely than gated APIs (Sec. 3).

### RSI as a safety-relevant frontier
- **Why RSI is a safety metric.** If agents could reliably do frontier AI research, oversight and pacing arguments change; 2026 therefore treated recursive self-improvement as a **safety-relevant frontier**, not just another capability bar (Sec. 2).
- **The evidence kept it far off.** On **Mini-Frontier-Lab**, the best agent (Fable 5.2 in Claude Code) reached the human-expert bar in only **3.4% of trials**, and agents repeated their first approach roughly **5× more often than they pivoted**. **FantasticML** agents beat human SOTA on 45 of 48 tasks, but the authors still flagged headroom on 37 of 48 when judged on depth (Sec. 2, Sec. 7.6).
- **The safety reading.** The year's failure mode was overconfident persistence, not stealthy self-exfiltration — but the same long-horizon harnesses are exactly what RSI risk models assume, so monitoring was judged warranted before capabilities arrive (Sec. 2, Sec. 9).

### Incidents and legal backdrop
- **Cyber capability became a first-class release gate**, which is why Titanium, Mythos and MAI Cyber 2 Flash shipped behind access control (Sec. 9, Sec. 23.29).
- **Policy pressure rose on both sides.** Two US federal bills in Dec 2026 targeted open-weight models (described by Nathan Lambert as the biggest anti-open-source wave in years); China leaned on risk-tiered weight-release policies and stricter licences; EU AI Act obligations continued their phased rollout; export/compute controls shaped who could scale (Sec. 10).
- **Agent security stayed an open gap.** Deceptive alignment, sandbox escape, multi-agent security and supervising self-improving agents remained unresolved, with prompt-injection and rogue-action incidents on browser/shell agents flagged as a 2027 watch item (Sec. 9, Sec. 25).

### Implications and caveats
- **Access itself became a differentiator.** Gating (Titanium, Mythos, delayed MiniMax weights) turned frontier access into a competitive moat and a benchmark-equity problem, not merely a safety choice (Sec. 1, Sec. 3).
- **Gating is not a safety guarantee.** It limits blast radius and enables monitoring, but it does not prove alignment; vendor claims remain unverified until independent evaluation catches up.
- **Transparency trade-off.** Gated APIs are harder to red-team externally, while open weights are easier to test but harder to recall — the central tension 2027 policy will have to resolve (Sec. 10, Sec. 25).

<a id="s5"></a>
## 5. Efficiency & open weights
Efficiency stopped being a footnote in 2026 and became the axis buyers actually used. The year's shorthand was **cost-per-task, not token price** (Sec. 3, Sec. 14): cheap, capable open models — the flagship example being **DeepSeek V4.1-Flash at ~$0.86 per Intelligence Index task** — kept closing on closed flagships. That single number framed the year: a permissive MIT model at roughly a quarter of the cost of peers quoted at $3–4 per task, while scoring near the top of the open field (Sec. 11, Sec. 14). See Section 6 for release details and licensing.

### Why efficiency became the headline metric
- **Price competition moved the goalposts.** Open models compressed cost-per-task faster than closed APIs cut list prices, so a two-point benchmark lead at several times the cost stopped winning deals (Sec. 3, Sec. 14).
- **Reasoning made cost visible.** Test-time compute and user-facing effort dials meant the same checkpoint could move several points between `low` and `max` effort while spend rose non-linearly; a score without an effort label became incomplete (Sec. 3, Sec. 7.6).
- **Agents multiplied the denominator.** Tool calls, retries, wall-clock budgets and harness compute all count, so fully loaded cost — input, output, cached and reasoning tokens — replaced headline price (Sec. 3).
- **A neutral yardstick appeared.** Artificial Analysis's Intelligence Index v5.0.2 became the common reference for comparing cost-per-point across vendors that could not tune the prompt (Sec. 3, Sec. 16).

### The techniques behind the cost collapse
- **Sparse mixture-of-experts everywhere.** Huge total parameters with few active per token is now the default shape: DeepSeek V4.1-Flash at ~550B total, Qwen4-35B-A3B at 35B total / ~3B active, Kimi K3.1 Pro at 2.8T / 104B active, LongCat-2.5 at 1.6T / ~48B active (Sec. 6, Sec. 7.3).
- **Aggressive quantisation.** FP8 builds, GGUF derivatives and 4-bit serving shrank footprints dramatically — Tencent Hy4 runs at ~462GB in 4-bit, and Qwen4-35B-A3B fits in ~24GB — while native **W4A4 INT4** on Chinese chips appeared in released models such as LongCat-2.5 (Sec. 11, Sec. 17).
- **Cheaper attention and memory.** Grouped-query attention, linear-plus-sparse attention and **SPD/SSD KV-cache offload** cut VRAM and latency for long contexts (Sec. 7.3, Sec. 11).
- **New architectures for throughput.** Hybrid Mamba-Transformer designs (Nemotron 3 Ultra) and looped/recurrent-depth transformers (Inkling-2-Mini, 26.4B / 3.4B) trade depth for inference efficiency (Sec. 7.3, Sec. 17).
- **Distillation and synthetic data.** Strong models teaching smaller ones, plus rejection sampling on verifiable math/code, let compact checkpoints inherit capability cheaply (Sec. 7.2, Sec. 7.5).
- **Serving economics.** Caching, batch discounts and effort controls changed the bill far more than list prices implied; GPT-6.3 Astra, for example, listed $8 input / $0.40 cached / $40 output per Mtok with `low`–`max` effort (Sec. 3, Sec. 23.1).

### What "open weights" meant in 2026
- **More than a checkpoint.** The strongest releases shipped weights **plus training data and recipes** — Nemotron 3 Ultra (550B / 55B, OpenMDW-1.1) and AI2's Molmo 3 were the clearest cases — making reproducibility part of the pitch (Sec. 6, Sec. 18).
- **A licence spectrum, not a binary.** Perceptive releases ranged from fully permissive (DeepSeek MIT; Hy4) through custom terms (GLM-5.3's security-review clause; Amazon's Ergo Open Weight License) to restricted commercial use (Kimi K3.1 Pro needs a separate deal above $20M hosted revenue) (Sec. 4, Sec. 6).
- **API-first, weights later.** Chinese labs increasingly launched flagships API-only, then released weights roughly 10 days to 3.5 weeks later, if at all; MiniMax-M4 delayed weights for safety review (Sec. 1, Sec. 4, Sec. 6).
- **Volume stayed high but flagship openness narrowed.** Roughly 70–80% of 2026 Chinese-lab models were open-weight, with 183 open-weight release records in one tracker, yet flagship-tier permissive weights shrank — DeepSeek became the main flagship MIT exception while smaller models (Qwen4-35B-A3B Apache 2.0, GLM-5.3-Flash MIT, Step 3.7 Flash Apache 2.0) stayed open (Sec. 6, Sec. 18).

### Evidence that open was closing the gap
- **Top of the open field.** Kimi K3.1 Pro was the top open model on Artificial Analysis; DeepSeek V4.1-Flash ranked around second-to-third among open models at a fraction of the size; GLM-5.3 topped Epoch's cyber index in October with Hy4 second (Sec. 1, Sec. 6).
- **Adoption as a signal.** Qwen4-35B-A3B spawned 15+ of Hugging Face's top 40, and its unsloth GGUF hit 31.9M downloads in 30 days — an outlier by ~3x — showing that cheap local inference, not just benchmarks, drove attention (Sec. 22).
- **Where the gap persisted.** Open models closed faster on **coding than on science**, and vendor benchmarks were not independently reproduced at launch (Sec. 1, Sec. 3).

### Hardware, cost and energy implications
- **Local inference widened.** Laptop-class models (Qwen4-35B-A3B, Muse Glimmer 30B, Inkling-2-Mini) and day-one support in Ollama, llama.cpp, MLX, vLLM and SGLang moved capable inference onto owned hardware (Sec. 11, Sec. 17, Sec. 18).
- **Benchmark units standardised.** 8x H100/H200 nodes became the unit of frontier-agent benchmarks, making hardware cost part of every comparison (Sec. 11).
- **Energy and water became binding.** Datacenter buildout and power/water use remained a major constraint and policy topic, so efficiency gains were partly consumed by larger serving volumes (Sec. 11, Sec. 25.3).

### Caveats
- **Cost-per-task is easy to game.** List prices are not bills; caching, batch discounts, hidden reasoning tokens, retries and harness compute change the denominator, and "cheap tier at max effort" versus "flagship at low effort" is often the realistic test (Sec. 3).
- **Vendor-reported by default.** Efficiency and capability numbers were self-reported and not independently reproduced at launch (Sec. 1, Sec. 23.29).
- **Open weights cut both ways.** They are easier to test and self-host but harder to recall; licence review became a real enterprise step as flagship terms tightened (Sec. 4, Sec. 6, Sec. 14).
- **Policy risk rose.** Two US federal bills in Dec 2026 targeted open-weight models — described by Nathan Lambert as the biggest anti-open-source wave in years — while DeepSeek's risk-policy summary (Dec 3) said it may withhold frontier weights in a risk area (Sec. 4, Sec. 10).

### What to watch into 2027
- Whether the **open-weight gap stays a moving target** as labs keep delaying flagship weights for safety review, and whether open models sustain their lead on agentic/coding tasks (Sec. 25.3).
- Whether **efficiency gains survive scrutiny** once independent, contamination-checked evaluation and full token accounting become standard (Sec. 3, Sec. 25.3).

<a id="s6"></a>
## 6. Open-weight LLM news

2026 turned "open" into a spectrum rather than a label. Chinese labs still
shipped most of the world's open-weight models, but their best arrived later,
under narrower licences, and often as weights without the data or recipes that
would make release reproducible (Sec. 5, Sec. 18). Western labs filled part of
the permissive tier — Meta, NVIDIA, Amazon and Thinking Machines all released
notable checkpoints — while DeepSeek remained the one Chinese flagship lab
that consistently shipped frontier-class weights under MIT. Smaller Apache/MIT
models such as Qwen4-35B-A3B became the backbone of local inference and an
outsized share of Hugging Face trending (Sec. 17, Sec. 22).

### China labs shift to "API-first, weights later"

- **The pattern:** Artificial Analysis (Dec 11) found top Chinese labs
  increasingly launch flagships API-only, then release weights **10 days to ~3.5
  weeks later**.
- **Flagships launched without day-zero weights:** MiniMax-M4, Kimi K3.1 Pro,
  Qwen4 Max, Step 5 and GLM-5.4.
- **How it spread:** MiniMax began with M2.7 in March; MiniMax M3 (June) and
  GLM-5.3 (August) followed with delayed weights, and Moonshot's Kimi K3 shipped
  weights roughly 11 days after launch in July (Sec. 20).
- **How it ended:** weights sometimes arrived (Kimi K3.1 Pro, Nov 2; GLM-5.3,
  October) and sometimes did not. Qwen4 Max (Nov 16), GLM-5.4 (Dec 2), Step 5
  and MiniMax-M4 (Dec 4) were API-only or proprietary at launch; MiniMax-M4's
  weights were delayed for safety review and its cyber abilities restricted
  (Sec. 1, Sec. 4, Sec. 9).
- **Why it mattered:** API-first preserves revenue, telemetry, rate limits and
  safety monitoring before a lab commits to an irreversible download.
  Launch-week benchmarks often described the API, not the eventual checkpoint,
  so independent testing of the open artefact started late (Sec. 3, Sec. 4).

| Flagship | Lab | Launch posture | Weights outcome |
|---|---|---|---|
| Kimi K3 | Moonshot | API-first | Weights ~11 days post-launch (Jul) |
| GLM-5.3 | Z.ai | Delayed weights | Weights released Oct (after Aug delay) |
| Kimi K3.1 Pro | Moonshot | API-first | Weights Nov 2, restricted MIT-style |
| Qwen4 Max | Alibaba | Proprietary (Nov 16) | Not open at launch |
| Step 5 | StepFun | API-only at launch | StepFun Model Licence 1.0 |
| GLM-5.4 | Z.ai | API-only (Dec 2) | Not open at launch |
| MiniMax-M4 | MiniMax | Proprietary (Dec 4) | Delayed for safety review; cyber restricted |

### Licences tightened across the Chinese open tier

- **The shift:** Z.ai MIT -> GLM-5.3 License; MiniMax modified MIT -> MiniMax
  Community License; StepFun Apache 2.0 -> commercial agreement; Qwen4 Max
  proprietary; Kimi restricts commercial use since K2.
- **What changed:** OSI-style Apache/MIT terms gave way to custom licences with
  use restrictions, revenue thresholds, security-review clauses and
  acceptable-use conditions. A checkpoint can be downloadable and still fall
  short of open-source definitions, especially without training data, code or
  recipes (Sec. 5).
- **Not one-way:** tightening was concentrated in flagship tiers. Qwen4-35B-A3B
  (Apache 2.0), GLM-5.3-Flash (MIT), Step 3.7 Flash (Apache 2.0) and DeepSeek
  (MIT) stayed permissive (Sec. 17).

| Lab | Earlier terms | 2026 terms | Practical effect |
|---|---|---|---|
| Z.ai (GLM) | MIT | GLM-5.3 License, MIT-like with security-review clause | Security-sensitive use needs review; not plain MIT (Sec. 4) |
| MiniMax | modified MIT | MiniMax Community License | Community terms on the M3.1 Flash / delayed flagship line (Sec. 23.19) |
| StepFun | Apache 2.0 | Commercial agreement / StepFun Model Licence 1.0 | Step 5 needs a commercial deal; Step 3.7 Flash stays Apache 2.0 |
| Alibaba (Qwen) | Apache 2.0 on Qwen3 lines | Qwen4 Max proprietary; Qwen4-35B-A3B stays Apache 2.0 | Flagship closed, small open model permissive |
| Moonshot (Kimi) | Restricted commercial use since K2 | Kimi K3.1 Pro MIT-style; separate deal above $20M hosted revenue | Hosting providers need a deal at the threshold (Sec. 4) |
| DeepSeek | MIT | MIT | Flagship permissive exception, with a risk-policy caveat (Sec. 9) |

- **Kimi's threshold:** K3.1 Pro's MIT-style terms restrict commercial use and
  require a separate deal above $20M hosted revenue — a term aimed at inference
  providers rather than individual researchers (Sec. 4).
- **DeepSeek's caution:** its risk-policy summary (Dec 3) says it may withhold
  weights for frontier models in a risk area, so MIT on released checkpoints is
  not a guarantee for the next release (Sec. 9).
- **Open weights, not open source:** most releases supplied weights and
  inference code, not training data or recipes. Nemotron 3 Ultra and AI2's Molmo
  3 were the visible exceptions that shipped data and recipes as well (Sec. 5,
  Sec. 18).

### Notable open-weight releases

Specifications are vendor-reported unless a neutral evaluator is named; dates
and licences follow Section 1 and Section 23.

#### Kimi K3.1 Pro (Moonshot AI)

- **Specs:** 2.8T total / 104B active, 1M-token context, multimodal; weights
  shipped Nov 2 after an API-first launch; top open model on Artificial Analysis
  Progress Index (Sec. 1, Sec. 23.16).
- **Licence:** MIT-style but restrictive — commercial use is limited and a
  separate deal is required above $20M hosted revenue (Sec. 4).
- **Caveats:** it is the only Chinese flagship of 2026 that is open-weight, but
  its "top open" rank is an index claim; vendor benchmarks were not
  independently reproduced, and 2.8T total makes full-precision self-hosting
  expensive (Sec. 3).

#### DeepSeek V4.1-Flash-1214

- **Specs:** 550B MoE, MIT — the flagship permissive exception; roughly the
  2nd-3rd smartest open model while much smaller than the top models (Sec. 1).
- **Release line:** V4.1-Flash (October) led to V4.1-Flash-1017 and then the
  1214 checkpoint in mid-December; it is a multimodal MoE, topped Hugging Face
  trending shortly after release, and the V4-Pro API line was being phased out
  (Sec. 23.15).
- **Why it mattered:** roughly $0.86 per Artificial Analysis Intelligence Index
  task against peers at $3-4 made a cheap open model a default rather than a
  fallback, and MIT made it one of the most-copied families (Sec. 5, Sec. 11,
  Sec. 14).
- **Caveat:** DeepSeek's risk-policy summary (Dec 3) permits withholding future
  frontier weights in a risk area (Sec. 9).

#### Qwen4-35B-A3B (Alibaba)

- **Specs:** the first open Qwen4 — 35B total / ~3B active plus a 20B n-gram
  embedding, native 1M context, multimodal, Apache 2.0; runs on ~24GB (Sec. 1).
- **Day-one tooling:** Ollama, llama.cpp, vLLM, SGLang and MLX supported it at
  launch; an official FP8 build followed (Sec. 17, Sec. 22).
- **Impact:** the most viral open model of the year — 15+ of Hugging Face's top
  40, and the unsloth GGUF hit 31.9M downloads in 30 days, an outlier by ~3x; it
  put a capable multimodal model on consumer hardware (Sec. 22).
- **Caveats:** active-parameter count and 4-bit serving are not comparable to
  frontier reasoning on hard science; "uncensored"/"abliterated" derivatives
  raise separate misuse questions (Sec. 22.3).

#### GLM-5.3 (Z.ai)

- **Specs:** 744B / 40B, custom MIT-like licence with security-review clause;
  weights released in October after an August delay; top open model on Epoch's
  cyber index in October (Sec. 1, Sec. 23.18).
- **Context:** Z.ai kept GLM-5.3 Flash under MIT, while GLM-5.4 (Dec 2) launched
  API-only and proprietary (Sec. 17, Sec. 23.18).
- **Caveats:** the cyber ranking is a domain result, not general capability; the
  security-review clause and cyber strength made it the year's clearest dual-use
  open release (Sec. 4).

#### Tencent Hy4

- **Specs:** ~462GB at 4-bit, fully permissive; 2nd on Epoch's cyber index (Oct)
  (Sec. 1).
- **Context:** Hy4 (Nov 4) followed Hy3 (295B / 21B, Apache 2.0) and added image
  understanding plus computer use; vendor-listed at $0.834 / $2.501 per Mtok
  (Sec. 23.20).
- **Caveats:** the 4-bit footprint implies serious hardware; the permissive
  label covers weights, not training data.

#### Ergo (Amazon)

- **Specs:** Amazon's first internal open-weight model — 1.1T / 55B,
  coding/agent focus, released Dec 1 under the Amazon Ergo Open Weight License
  (Sec. 1).
- **Reception:** HF `Ergo`, author Amazon-FMR (1,106B label), 3,278 likes and
  58.7K downloads in 30 days at the Dec 16 snapshot (Sec. 22.1).
- **Caveats:** the custom licence is not Apache/MIT; size makes it a
  cloud/self-host release, and its agentic/coding claims were vendor-reported.

#### Muse Spark Open and Muse Glimmer (Meta)

- **Specs:** Muse Spark Open — 816B / 42B MoE; Muse Glimmer — 30B dense,
  laptop-class and runs on a laptop (Sec. 1, Sec. 23.4).
- **Context:** Spark Open (Oct 15) has a 1M context and runs on an Apple M5
  Ultra via MLX; Glimmer arrived in August (Sec. 20, Sec. 23.4).
- **Caveats:** neither is the frontier Muse; Meta's more capable Muse models
  stayed closed, so this is not a frontier-open release in the Kimi/DeepSeek
  sense.

#### Nemotron 3 Ultra (NVIDIA)

- **Specs:** 550B / 55B, OpenMDW-1.1; weights, training data and recipes
  released; hybrid Mamba-Transformer (Sec. 1, Sec. 5).
- **Why it mattered:** the clearest counterexample to weights-only publishing
  and a sign that Mamba/SSM-plus-attention designs were reaching production
  (Sec. 7.3).
- **Caveats:** OpenMDW-1.1 is an open-model licence rather than plain
  Apache/MIT; capability was strong but not frontier-closing, and benchmarks
  were vendor-reported.

#### LongCat-2.5 (Meituan)

- **Specs:** 1.6T / ~48B, MIT, native multimodal for agents (Sec. 1).
- **Why it mattered:** one of the largest genuinely permissive releases, notable
  for native W4A4 INT4 inference on Chinese chips — a direct link between open
  models and domestic silicon (Sec. 5, Sec. 11, Sec. 23.25).
- **Caveats:** far beyond local inference; the agent focus complicates
  general-purpose comparison.

#### Ling-3.2-flash (Ant inclusionAI)

- **Specs:** 560B / 25B, MIT, 1M context, native multimodal; released Dec 7
  (Sec. 1, Sec. 20).
- **Context:** the Ling-3.2 range included Ling-3.2-air (124B / 5.5B, late Nov)
  and other inclusionAI models (Sec. 23.24).
- **Caveats:** less widely benchmarked than Kimi or DeepSeek; its HF traction
  (5.8K downloads, 340 likes) was far below Qwen4's (Sec. 23.24).

#### Inkling-2-Mini (Thinking Machines)

- **Specs:** 26.4B / 3.4B looped transformer; runs at home; base model also
  released; Apache 2.0 (Sec. 1, Sec. 23.12).
- **Why it mattered:** the clearest open example of a looped/recurrent-depth
  architecture — reusing middle layers for effective depth rather than more
  parameters; top-30 trending on HF (~4.5K likes) (Sec. 7.3).
- **Caveats:** a research-shop release, not a frontier competitor; benchmark
  coverage is thinner.

### Smaller permissive models and the rest of the open field

- **Permissive small tier:** Qwen4-35B-A3B (Apache 2.0), GLM-5.3-Flash (MIT) and
  Step 3.7 Flash (Apache 2.0) stayed open as flagships tightened; their
  footprints and terms made them the practical default for self-hosting (Sec.
  17).
- **Other releases:** MiniMax-M3.1 Flash (~428B, multimodal, community licence;
  flagship weights delayed for safety review), Ling-3.2-air (124B / 5.5B),
  Inkling-2-Mini Base (Apache 2.0), AI2's Molmo 3 (4B / 8B, weights + data +
  code, runs on a Mac via Ollama), Cloudflare's clef-2 (Qwen4-MoE-based decision
  model, Apache 2.0) and Shanghai AI Lab's Atria Dawn (744B MoE built on
  GLM-5.2, MIT, 512K ctx, API-first then open weights) (Sec. 5, Sec. 18, Sec.
  22, Sec. 23).
- **Europe:** no 2026 EU open LLM matched the Chinese flagships; Mistral kept
  Medium/Small lines open (Sec. 23.29).

### Downstream derivatives and the Hugging Face signal

- **Qwen4 dominated:** it spawned 15+ of Hugging Face's top 40 — official FP8,
  GGUF, uncensored, abliterated, distilled and fine-tuned copies. The unsloth
  GGUF hit 31.9M downloads in 30 days; AtomicChat's uncensored GGUF reached
  12.1M and ISTA-DASLab's GSQ-RCO build 4.77M (Sec. 22.1, Sec. 22.3).
- **DeepSeek and Ergo:** DeepSeek-V4.1-Flash-1214 topped HF trending (2,960
  likes, 22K downloads at the Dec 16 snapshot), and Amazon's Ergo placed 31st
  (3,278 likes, 58.7K downloads) — an unusually high rank for a 1.1T
  custom-licence model (Sec. 22.1, Sec. 23.15).
- **Derivative classes and licence tension:** quantisation,
  uncensored/abliterated variants, distillation, fine-tunes and wrappers.
  Cloudflare's clef-2 is built on a Qwen4 MoE, Atria Dawn on GLM-5.2, and
  Sage-Decision-1.5 is fine-tuned from the Qwen3.8 family; permissive bases
  attract ecosystems while custom terms (Kimi, GLM-5.3, Ergo) complicate
  redistribution. Community distillation of closed outputs — e.g. a
  Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF — raises terms questions the open
  licence does not answer (Sec. 22.1, Sec. 23).
- **Caveat:** trending is attention, not quality. Conversion repos outrank
  originals, likes can outpace downloads, and API-only models look quieter
  because they have no checkpoint to trend (Sec. 22.3).

### How the open field ranked, and what the rankings missed

- **Neutral rankings:** Kimi K3.1 Pro was the top open model on the Artificial
  Analysis Progress Index; DeepSeek V4.1-Flash-1214 was roughly the 2nd-3rd
  smartest open model at a much smaller size; GLM-5.3 topped Epoch's cyber index
  in October with Tencent Hy4 second (Sec. 1).
- **Cost as a ranking axis:** DeepSeek's ~$0.86 per Intelligence Index task
  against peers at $3-4 made cost-per-task part of the open-versus-closed
  comparison, not just a separate price story (Sec. 3, Sec. 5).
- **What the rankings missed:** vendor scores were not independently reproduced
  at launch; Epoch's cyber index measures one domain; Artificial Analysis's
  index is one neutral composite; and delayed or absent weights meant several
  launch rankings described an API rather than the downloadable model (Sec. 3,
  Sec. 4).
- **The gap was uneven:** open models closed on closed flagships faster on
  coding than on science, so a single "open vs closed" verdict overstated
  convergence in scientific reasoning (Sec. 1, Sec. 5).

### Policy

- Two US federal bills in December 2026 targeted open-weight models (per Nathan
  Lambert); they were described as the biggest anti-open-source regulatory wave
  in years.
- **Scope of the debate:** the bills targeted open-weight models specifically,
  putting the Chinese open ecosystem, Western open releases and self-hosting
  enterprises in the same policy frame (Sec. 10, Sec. 19).
- **Parallel tightening:** China's labs self-regulated through risk-tiered
  weight-release policies and stricter licences — the GLM-5.3 License, MiniMax
  Community License and commercial agreements for Step 5 — while DeepSeek's
  risk-policy summary (Dec 3) said it may withhold frontier weights in a risk
  area (Sec. 4, Sec. 9, Sec. 10).
- **Caveat:** the bills were proposals, not a settled regime (Sec. 10).

### Takeaway

- **Flagship-tier permissive (MIT/Apache) weights are shrinking; smaller models
  (Qwen4-35B-A3B Apache 2.0, GLM-5.3-Flash MIT, Step 3.7 Flash Apache 2.0)
  remain open. DeepSeek is the main flagship MIT exception.**
- **Volume stayed high:** roughly 70-80% of 2026 Chinese-lab models were
  open-weight, and one tracker recorded 183 open-weight release records for the
  year — so the shrinkage happened at the top of the capability range, not in
  the total count (Sec. 5, Sec. 18).
- **The gap kept closing:** open models kept closing on closed flagships, faster
  on coding than on science (Sec. 1, Sec. 5).
- **How to read a release:** "open" now needs four qualifiers — weights or also
  data/recipes, licence terms, context and modality, and local footprint. A 2.8T
  restricted-MIT model and a 35B Apache-2.0 model are both "open" yet serve
  completely different users (Sec. 5, Sec. 17).
- **Competitive implication:** API-first releases let Chinese labs capture API
  revenue and safety oversight before releasing weights, while permissive small
  models and DeepSeek kept price pressure on closed APIs. The result was a
  two-speed open field: closed-then-open flagships above, a broad permissive
  small/model tier below (Sec. 1, Sec. 14).

<a id="s7"></a>
## 7. How LLMs improved in training — and how they got "intelligent"

The capability jump did not come from one trick. It came from stacking
better data, architectures, objectives, and post-training on top of more
compute. A useful mental model:

> **Pretraining** gives the model raw knowledge and fluency.
> **Post-training** gives it behavior and reasoning.
> **Test-time compute** lets it think longer.
> **Scale, data, and architecture** determine how much headroom all of
> that has.

One-line summary: there is no "intelligence switch" — each generation
added another layer to the same base recipe, and cumulative gains crossed
thresholds where new behaviors emerged.

That mental model is worth unpacking because most public arguments about
AI capability confuse the layers. A model that "knows" a fact, a model
that "chooses" to use the fact, and a model that "works through" a problem
until the fact becomes useful are three different achievements produced by
three different parts of the pipeline. Pretraining compresses a large slice
of text into weights, so knowledge and fluency are mostly a function of
data and compute. Post-training reshapes the model's default behavior —
when it answers directly, when it reasons, when it refuses, when it calls a
tool — using comparatively tiny amounts of curated data and reward signal.
Test-time compute is a runtime decision: the same weights can answer in one
pass or spend thousands of tokens exploring, checking and revising. Scale,
data and architecture set the ceiling on all three: they decide how much the
model can know, how long a chain it can sustain, and how cheaply each token
of thought can be produced.

The layers are additive rather than substitutive, and that is the single
most important fact about the 2020–2026 trajectory. A better tokenizer does
not replace scale; it makes each unit of scale slightly more useful. A
better post-training recipe does not create knowledge that was never in the
base model; it surfaces and steers capabilities that pretraining already
laid down. Longer inference does not fix a model that never learned the
relevant skill; it lets a model that did learn the skill search its own
distribution more thoroughly. When several of these improvements land in the
same generation, the combined effect can look discontinuous even though each
individual change was incremental. That is the mechanism behind the
"intelligence" story of this section: cumulative, stacked gains crossing
behavioral thresholds, not a hidden switch.

It also explains why the same base recipe produces models that feel very
different. Two labs can use the same Transformer backbone, the same broad
pretraining objective and the same GPU generation, and still ship assistants
with different personalities, reasoning styles and failure modes, because
data mixtures, post-training objectives and inference policies differ. The
recipe converged in 2026; the seasoning did not.

A compact chronology helps frame the rest of the section:

| Period | Dominant lever | What changed in practice |
|---|---|---|
| 2017–2019 | Architecture + scale | Transformer replaced recurrent nets; "bigger is better" became the working assumption |
| 2020–2021 | Scaling laws | Kaplan et al. (2020) made loss predictable from size, data and compute; labs could plan capability |
| 2022 | Data-to-parameter balance | Chinchilla corrected systematic undertraining; "more data, right-sized model" replaced "just bigger" |
| 2023 | Post-training + data quality | Instruction tuning, RLHF and curated mixtures turned base models into assistants |
| 2024 | Preference learning + synthetic data | DPO-style methods spread; strong models began generating training data for weaker ones |
| 2025 | Verifiable-reward RL + test-time compute | Reasoning models learned to spend inference compute on math/code; effort dials appeared |
| 2026 | Stacked recipe at scale | MoE backbones, curated + synthetic data, long context, RLVR reasoning and inference scaling shipped together |

The rest of this section walks each layer in turn, then reassembles them
into the pipeline that produced the 2026 frontier.

### 7.1 Scale (the foundation)

- **Scaling laws**: Kaplan et al. (2020) showed loss falls predictably as
  model size, data, and compute grow — so labs could plan capability with
  a formula.
- **Chinchilla correction (2022)**: for a fixed compute budget, most models
  were far **undertrained on data** (too many parameters, too few tokens).
  Chinchilla showed roughly **~20 tokens per parameter** is near-optimal.
  Labs then shifted from "just make it bigger" to "more data + right-sized
  model," which improved quality at the same cost.
- **Compute scaling**: frontier training compute kept growing ~10x per
  generation. This alone unlocked **emergent abilities** — in-context
  learning, multi-step reasoning, arithmetic — that small models simply
  did not exhibit.
- **Why it matters**: scale isn't just "more knowledge." At certain sizes
  the model can hold more concepts in a usable form and sustain longer
  reasoning chains. But scale alone hits limits (data exhaustion, cost,
  diminishing returns), which is why the later levers matter.

#### 7.1.1 What a scaling law actually says

A scaling law is an empirical regularity, not a law of nature. It says that
if you hold the architecture and data distribution roughly fixed and increase
one input — parameters, training tokens or compute — the training loss tends
to fall along a smooth curve, often close to a power law over several orders
of magnitude. Kaplan et al. (2020) popularized the version most labs used for
planning: plot loss against model size, dataset size and compute, and the
curves are smooth enough that you can extrapolate before you spend the money.
The practical consequence was profound. Instead of training a model and
hoping, a lab could decide a target capability, estimate the compute and data
needed to reach a given loss, and budget accordingly. Scaling became an
engineering discipline with forecasts rather than an art.

Three cautions matter for reading 2026 claims. First, the law predicts
*average next-token loss on the training distribution*, not downstream task
performance; the mapping from loss to capability is smooth in aggregate but
lumpy on specific skills. Second, the constants depend on architecture,
tokenizer, data quality and optimizer, so a law fitted to one family does not
transfer cleanly to another. Third, the curves were measured over ranges that
were enormous by pre-2020 standards but are modest compared with 2026
frontier runs, so extrapolation far beyond the fitted range is an informed
bet, not a guarantee. Labs use scaling laws to rank candidate runs and to
sanity-check a training job early; they do not use them as a substitute for
evaluation.

#### 7.1.2 The Chinchilla correction and the data-to-parameter ratio

The 2022 Chinchilla result is best understood as a budgeting correction. For
a fixed amount of training compute, there is a trade-off between how many
parameters you build and how many tokens you show them. Early large models
were parameter-heavy and token-light: they had enormous capacity but saw too
little text to use it well, so they were effectively undertrained. Chinchilla
showed that, at a fixed compute budget, a smaller model trained on far more
tokens can match or beat a much larger model trained on fewer tokens. The
headline heuristic that circulated afterward was roughly **~20 tokens per
parameter** as a near-optimal operating point, though the exact ratio depends
on the compute budget and the data.

The shift in lab behavior was immediate and durable. Instead of "make the
model bigger," the question became "what is the right size for the tokens we
can actually feed it?" That reframing improved quality at the same cost and
set up the later data-centric era: once token count mattered as much as
parameter count, data curation, deduplication and mixture tuning became
first-order levers rather than cleanup tasks.

A simple way to see the trade-off, using deliberately round illustrative
numbers rather than any lab's actual budget: suppose a fixed compute budget
can train either a 70B-parameter model on 1.4T tokens or a 35B-parameter
model on 2.8T tokens. The second option has half the parameters but twice the
tokens, and at the same compute it often reaches lower loss because each
parameter sees more data. The lesson is not that smaller is always better; it
is that parameter count without token count is a misleading headline. By
2026 the frontier had pushed far past the original Chinchilla point in both
directions — enormous total parameter counts paired with trillions of tokens
— because inference cost, not just training cost, entered the optimization.

#### 7.1.3 Compute scaling and emergent abilities

Frontier training compute kept growing roughly **10x per generation** through
the period covered here. The doc's claim is that this growth alone unlocked
**emergent abilities** — in-context learning, multi-step reasoning and
arithmetic — that smaller models simply did not exhibit. The intuition is
that some behaviors require enough capacity and enough data diversity to
appear at all: a model below a certain scale has no room to represent the
relevant pattern, or sees too few examples to form the circuit that implements
it. Cross the threshold and the behavior shows up, sometimes abruptly on a
benchmark plot.

Two nuances keep this honest. First, "emergent" describes the shape of the
curve, not a mystical property; a capability can look like a step function on
one metric and like a smooth ramp on a finer-grained metric. Some researchers
have argued that apparent emergence is partly an artifact of discontinuous
scoring, which is a useful caution but does not erase the practical fact that
small models fail tasks that large ones pass. Second, emergence on a benchmark
is not the same as reliable deployment capability; a model that can do
multi-step arithmetic in a clean prompt may still fail in a messy agentic
loop. The doc treats emergence as real but threshold-dependent, which is the
right level of confidence for 2026 evidence.

#### 7.1.4 Why scale helps, mechanistically

Scale is not just "more facts." Larger models can hold more concepts in a
usable form because they have more parameters to represent distinctions, more
layers to compose computations, and more width to keep features from
interfering with one another. That capacity shows up in three ways that matter
for reasoning:

- **Representational headroom.** A bigger model can store finer distinctions
  and more overlapping features, so it can represent a concept without
  collapsing it into a nearby one. This is why larger models often handle
  nuance, ambiguity and rare domains better.
- **Longer effective computation.** More layers and more capacity let the
  model sustain a longer chain of intermediate steps before the signal
  degrades, which is a prerequisite for multi-step reasoning.
- **Better in-weight knowledge.** More parameters and more tokens let the
  model compress more of the world into weights, reducing how often it has to
  rely on shallow pattern matching at inference time.

None of these is unlimited. Capacity helps only if the data contains the
relevant structure and the optimization can find it; a large model trained on
narrow data is a large model with narrow knowledge. That is why the later
levers — data quality, architecture efficiency, post-training — matter as
much as raw size.

#### 7.1.5 Where scale alone stops

By the mid-2020s the returns to pure scale were visibly bending for three
reasons the doc names: **data exhaustion, cost, and diminishing returns**.

- **Data exhaustion.** High-quality human text is finite. Once a lab has
  consumed most of the well-curated web, books, code and scientific
  literature, doubling tokens means either repeating data (with diminishing
  value and overfitting risk) or generating synthetic data (with its own
  failure modes, covered in 7.2).
- **Cost.** Training runs at the frontier cost enormous amounts of compute,
  and the 10x-per-generation pace collides with power, cooling, chip supply
  and capital. Efficiency work — MoE, quantization, better attention — became
  a way to buy capability without buying proportionally more FLOPs.
- **Diminishing returns.** Even where compute is available, each additional
  order of magnitude buys less on the metrics that matter for deployment.
  The gap between a very good model and a slightly better one is often smaller
  than the gap between a well-post-trained model and a poorly post-trained one.

This is the pivot point of the whole section: once scale stopped being the
only lever, the labs that won were the ones that stacked data, architecture,
objectives and post-training most effectively on top of comparable compute.

#### 7.1.6 Inference-time scaling as a second axis

Scale also has a runtime dimension that the original scaling-law work did not
emphasize. Training compute sets what the model *can* do; inference compute
sets how hard it *tries* on a given query. A model that generates a long chain
of reasoning, samples multiple candidates, calls a verifier or searches a space
can outperform a larger model that answers in one pass, at the cost of more
tokens per query. By 2026 this had become a first-class design axis, exposed to
users as reasoning-effort settings and baked into training so models learn to
use the extra compute productively (7.5, 7.6). The practical implication is
that "model size" is an incomplete description of capability: a mid-sized model
at high effort can beat a larger model at low effort on hard problems, which is
why the document's benchmarking sections insist on effort labels and
cost-per-task rather than a single headline score.

| Lever | What it buys | Where it saturates | 2026 example |
|---|---|---|---|
| Parameters | Capacity, knowledge, longer chains | Data, cost, inference latency | 2.8T-total Kimi K3.1 Pro, but only 104B active |
| Training tokens | Better use of capacity; lower loss per parameter | High-quality text is finite | Trillions of curated + synthetic tokens |
| Training compute | Overall capability at the frontier | Power, chips, capital, diminishing returns | ~10x per generation through the period |
| Inference compute | Better answers on hard queries | Latency, cost per query, verifier quality | `low`–`max` effort dials; long chain-of-thought |
| Data quality | More capability per token and per FLOP | Curation cost, licensing, contamination | Quality classifiers, educational-value scoring |

The takeaway for 7.1 is that scale was necessary but never sufficient. It
built the headroom; the remaining subsections describe how the headroom was
converted into usable capability.

### 7.2 Better data (the biggest recent lever)

- **Curation & filtering**: instead of raw Common Crawl dumps, labs now
  deduplicate, filter by quality classifiers, remove boilerplate/spam,
  and score documents for "educational value."
- **Data mixture tuning**: deliberate ratios of code, math, multilingual,
  scientific, and web text. Code and math data disproportionately improve
  reasoning, so they are heavily up-weighted.
- **Synthetic data**: a strong model generates practice problems, worked
  solutions, and explanations to train the next model. Methods include
  **self-play**, **distillation** (small model imitates large model's
  outputs), and **rejection sampling** (keep only verified-correct
  generations). This is now central to math/code gains.
- **Data repetition & curriculum**: with finite high-quality text, labs
  repeat good data (within limits before overfitting) and order data from
  easy to hard so the model builds skills progressively.
- **Long-context data**: training on 128K–1M+ token sequences teaches the
  model to actually use large contexts instead of forgetting the middle.
- **Caveat**: more data isn't free — quality, diversity, licensing, and
  contamination (benchmark leakage) all matter.

If scale is the engine, data is the fuel, and the fuel got dramatically
cleaner between 2020 and 2026. The doc calls data "the biggest recent lever,"
and the reason is arithmetic: once models were large enough to absorb far more
tokens than the web conveniently provides, the marginal value of *better*
tokens exceeded the marginal value of *more* parameters. A 2026 frontier run
might see trillions of tokens, but the difference between a mediocre trillion
and a well-curated trillion is larger than the difference between two adjacent
model sizes. Data work is unglamorous and mostly invisible in launch posts, yet
it explains a large share of the year-over-year gains.

#### 7.2.1 The curation and filtering pipeline

Raw web crawl is not a dataset; it is a landfill with some useful material in
it. A modern pipeline turns it into training data through a sequence of
filters, each of which removes a different kind of junk:

- **Extraction and boilerplate removal.** Strip navigation bars, cookie
  banners, ads, footers and repeated site templates. Left in, these teach the
  model to reproduce web furniture.
- **Exact and near-duplicate removal.** Identical documents are removed by
  hashing; near-duplicates are caught with fuzzy methods such as MinHash or
  locality-sensitive hashing over shingles. Deduplication matters because
  repeated text wastes tokens, skews the mixture and increases memorization.
- **Quality classification.** A classifier, often itself trained on a small
  set of high-quality documents, scores each page for coherence, information
  density and style. Low-scoring pages are dropped. This is how labs
  approximate "is this worth learning from?" at web scale.
- **Heuristic filters.** Length thresholds, symbol-to-word ratios, repeated
  n-gram ratios, language identification and stop-word checks catch spam,
  machine-generated garbage and mislabeled pages cheaply.
- **"Educational value" scoring.** A more recent refinement scores documents
  for how much they teach — explanatory structure, reasoning, worked examples
  — rather than just whether they are fluent. The doc names this explicitly,
  and it reflects a shift from "clean text" to "useful text."
- **Safety and policy filters.** Remove illegal content, personal data where
  required, and material that violates a lab's usage policies. These filters
  are imperfect and contested, but they are part of the pipeline.

The output is smaller, denser and more repetitive in the good sense: the model
sees the same concepts expressed well many times rather than the same
boilerplate millions of times. A useful rule of thumb is that curation
improves *tokens per useful gradient*, not just tokens per dollar.

#### 7.2.2 Mixture tuning: the ratios are the recipe

Even after filtering, the corpus contains wildly different kinds of text, and
the ratio in which they are mixed strongly shapes the model. A modern mixture
is a deliberate blend of web text, code, math, scientific papers, books,
reference material, multilingual text and domain-specific corpora. The doc's
claim is specific and well supported by practice: **code and math data
disproportionately improve reasoning**, so they are heavily up-weighted
relative to their share of the web.

Why would code and math help general reasoning? Several mechanisms are
plausible and probably all contribute. Code has rigid syntax and explicit
control flow, so it teaches the model to track state and follow precise
rules. Math has verifiable intermediate steps and unambiguous answers, so it
provides dense supervision for multi-step derivation. Both domains contain
long chains of dependent tokens where a small error propagates, which is
exactly the skill that later shows up as chain-of-thought reasoning. And both
are structurally different from conversational text, so they add diversity
rather than reinforcing the same patterns.

Mixture tuning is not a single static ratio. Labs adjust the mixture over the
course of training, often shifting toward higher-quality or domain-heavy data
late in the run (the "annealing" phase in 7.8), and they tune per capability
target. A model aimed at coding gets more code and repo-level data; a
multilingual model gets more non-English text; a science model gets more
papers and formal material. The trade-offs are real: over-weighting one domain
can degrade general fluency or another domain, which is why mixture decisions
are evaluated on a portfolio of benchmarks rather than a single score.

| Data type | Typical role in the mixture | Why it is weighted up | Main risk if overdone |
|---|---|---|---|
| Web text | Broad world knowledge, style, coverage | Diversity and scale | Noise, boilerplate, low information density |
| Code | Reasoning, state tracking, tool use | Explicit structure, long dependency chains | Overfitting to syntax; weak prose |
| Math | Multi-step reasoning, verification | Dense step-level supervision | Narrow problem styles; answer-only shortcuts |
| Scientific papers | Technical depth, formal reasoning | Precise terminology and argument structure | Jargon-heavy, long, uneven quality |
| Books / long-form | Coherence, narrative, long context | Sustained argument over many pages | Licensing and memorization concerns |
| Multilingual | Cross-lingual transfer, coverage | Broader data and users | Uneven quality across languages |
| Synthetic | Practice problems, explanations, edge cases | Scalable, targeted, verifiable | Homogenization, collapse, contamination |

#### 7.2.3 Synthetic data: the multiplier and its failure modes

Synthetic data is the lever that made the post-2024 gains possible, and the
doc lists its three main methods: **self-play**, **distillation** and
**rejection sampling**. Each works differently.

- **Self-play.** The model generates problems and attempts solutions, and a
  verifier or opponent provides a signal. In math and code, the "opponent" can
  be a checker; in games or negotiation, it can be another copy of the model.
  Self-play expands the training distribution beyond what humans wrote,
  because the model can generate novel combinations and then filter them.
- **Distillation.** A strong "teacher" model produces outputs — answers,
  explanations, reasoning traces — and a smaller "student" is trained to
  imitate them. Distillation transfers capability at a fraction of the
  teacher's inference cost and is how many compact 2026 models inherit
  reasoning ability. The doc notes this is central to math/code gains; it is
  also the mechanism behind the cheap open models discussed in Sections 5 and 6.
- **Rejection sampling.** The model samples many candidate solutions, a
  verifier checks them, and only correct or high-quality generations are kept
  for training. This is simple and powerful when verification is cheap (math
  answers, unit tests, formal proofs) and much harder when it is not (essay
  quality, open-ended research).

A worked example makes the loop concrete. Suppose a lab wants better
competition-math performance. It takes a strong model, samples, say, many
solutions per problem at high temperature, keeps only solutions whose final
answer matches the known answer, and optionally keeps only traces that pass a
step-level check. Those verified traces become supervised data for the next
model, which is then trained and evaluated on held-out problems. The loop can
run for several iterations, each time using the improved model to generate
harder or cleaner data. The gains are real but bounded by the verifier: if the
checker is wrong or gameable, the model learns to satisfy the checker rather
than to reason correctly.

Synthetic data has three well-known failure modes. **Homogenization**: if the
teacher generates most of the data, the student inherits the teacher's blind
spots and style, and diversity collapses. **Model collapse**: training
repeatedly on self-generated data without enough fresh real data can degrade
quality and narrow the distribution, especially if filtering is weak. **Licensing
and provenance**: synthetic data derived from a closed model's outputs may
carry terms-of-service restrictions, a question the document flags around
community distillation of closed outputs (Section 6). The 2026 consensus is
that synthetic data works best as an *amplifier* of a strong real-data base,
not as a replacement for it.

#### 7.2.4 Repetition, curriculum and packing

With finite high-quality text, labs do three things the doc names. First,
**repetition**: show good data more than once. A small number of epochs over
high-quality data can help, but too much repetition causes overfitting and
memorization, and the marginal value of the Nth repeat falls quickly. Second,
**curriculum**: order data from easy to hard so the model builds skills
progressively, much as a student moves from worked examples to hard problems.
Third, implicit in modern pipelines, **packing**: concatenate many short
documents into long sequences so that every token in a training batch is
useful, rather than padding short examples.

Curriculum is intuitive but hard to do well at scale. The model does not see a
clean "lesson plan" unless the data order is deliberately constructed, and
ordering effects interact with the mixture and the learning-rate schedule.
Many labs approximate curriculum through staged training: a broad pretraining
phase, then a mid-training phase on higher-quality and harder data, then
post-training on curated tasks (7.8). The doc's point stands: with finite
high-quality text, *how* you sequence and repeat data matters as much as *how
much* you have.

#### 7.2.5 Long-context data

Training on **128K–1M+ token sequences** teaches the model to actually use
large contexts instead of forgetting the middle. This is not automatic: a model
trained only on short sequences will degrade when asked to attend across a
million tokens, even if its architecture nominally supports the length. Long
context is a *data* problem as much as an architecture problem, because the
model needs examples where relevant information is scattered far apart and the
correct answer depends on retrieving and integrating it.

Labs construct long-context data by concatenating related documents, building
needle-in-a-haystack retrieval tasks, synthesizing long dialogues and
multi-document question-answering examples, and training on repository-scale
code. The failure mode the doc names — "forgetting the middle" — is the
well-known lost-in-the-middle effect, where models attend well to the start and
end of a long context but poorly to the middle. Deliberate data design, plus
architectural choices such as RoPE scaling (7.3), is how 2026 models pushed
usable context toward 1M tokens. The caveat is that nominal context length and
*effective* context length differ; a model may accept 1M tokens while reliably
using far fewer, which is why long-context evaluations test retrieval and
reasoning at multiple depths, not just maximum length.

#### 7.2.6 Caveats: quality, diversity, licensing, contamination

The doc's caveat is compact but each clause deserves weight.

- **Quality** is not the same as cleanliness. A document can be well-formed
  and still teach bad reasoning, so quality classifiers are proxies, not
  ground truth.
- **Diversity** is easy to lose. Aggressive filtering and synthetic data can
  narrow the distribution, and a narrow model is brittle outside its training
  distribution.
- **Licensing** is a real constraint. Web data includes copyrighted material,
  and the legal status of training on it varies by jurisdiction; synthetic
  data derived from closed models adds contractual questions. Labs increasingly
  document data provenance, and open releases that include data (such as
  Nemotron 3 Ultra and AI2's Molmo 3, Section 6) are notable partly because
  provenance is otherwise opaque.
- **Contamination** is the quiet killer. If benchmark questions or their
  paraphrases appear in training data, scores overstate capability. The
  document treats benchmark leakage as a known training-data risk (Sections 3
  and 7.2), and the 2026 push toward held-out sets, fresh tasks and simulated
  environments is a direct response. Contamination is hard to detect after the
  fact, so the defense is procedural: keep evaluation data out of training,
  canary-string it, and prefer benchmarks that are refreshed or private.

The through-line of 7.2 is that data work shifted from "collect more" to
"select, mix, generate and verify." That shift is why a 2026 model with a
comparable parameter count to an older one can be substantially more capable:
it was fed a denser, more deliberate curriculum rather than a larger pile of
the same web text.

### 7.3 Architecture improvements

- The **Transformer (2017)** is still the base, but many refinements made
  training more stable and efficient:
  - **RoPE** (rotary position embeddings) — encodes positions so models
    generalize to long contexts.
  - **RMSNorm** and **SwiGLU** — cheaper, more stable normalization and
    activations.
  - **Grouped-query / multi-query attention (GQA/MQA)** — share key/value
    heads to shrink the KV cache, cutting memory and latency.
  - **Mixture-of-Experts (MoE)** — the model has a huge total parameter
    count but routes each token through only a few experts, so it is
    "big in knowledge, cheap in active compute." This is now the dominant
    frontier design (DeepSeek, Kimi, Qwen, etc.).
  - **Hybrid designs (Mamba/SSM + attention)** — e.g., NVIDIA Nemotron 3
    Ultra; better for long context and throughput.
  - **Looped / recurrent-depth transformers** — e.g., Thinking Machines'
    Inkling; run middle layers multiple times, spending extra inference
    compute for more effective depth.
  - **Vision/audio encoders** — separate encoders project images/audio
    into the token stream for multimodal models (now standard).
- **Why it matters**: architecture determines how much compute/memory each
  token costs and how well information flows across positions — directly
  affecting what scale you can afford and how long a context you can use.

Architecture is where the abstract trade-offs of scale become concrete
bills. Every design choice changes how many FLOPs and bytes are needed to
process a token, how much memory the KV cache consumes, and how far
information can travel across a sequence. The Transformer remained the base
in 2026, but almost every frontier model was a heavily modified Transformer,
and the modifications were chosen to buy capability per unit of compute and
memory rather than to change the fundamental learning algorithm.

#### 7.3.1 The Transformer baseline, in plain language

A Transformer processes a sequence by repeatedly applying two operations:
**attention**, which lets each token gather information from other tokens, and
a **feed-forward network (FFN)**, which transforms each token independently.
Each layer wraps these in residual connections and normalization. Attention
computes queries, keys and values for each token; the query of one token is
compared with the keys of all tokens to produce weights, and those weights
average the values. This is how the model moves information across positions:
a pronoun can attend to its antecedent, a variable to its definition, a
question to the relevant passage. The FFN is where much of the model's
"knowledge" is stored, in the weights that map activations to predictions.

The baseline is powerful but expensive. Attention cost grows with the square
of sequence length, and the KV cache — the stored keys and values needed to
avoid recomputing past tokens — grows linearly with length and with the number
of attention heads. Most architectural work after 2017 was about making this
cheaper, more stable, or better at long range without giving up quality.

#### 7.3.2 RoPE: positions that generalize

Transformers are permutation-invariant without positional information, so the
model needs a way to know where each token sits. **RoPE (rotary position
embeddings)** encodes position by rotating the query and key vectors by an
angle proportional to the token's position. Because the dot product of rotated
vectors depends on the *relative* angle between them, RoPE gives attention a
natural notion of relative distance, which tends to generalize better to
longer contexts than learned absolute position embeddings.

The practical benefit is long-context extension. A model trained with RoPE can
be adapted to longer sequences by scaling the rotation frequencies, a family of
techniques that became standard for pushing context windows from thousands to
hundreds of thousands and then to a million tokens. RoPE is not magic — a model
still needs long-context *data* to use the extended window well (7.2.5) — but
it is the positional scheme that made long-context training practical at scale.

#### 7.3.3 RMSNorm and SwiGLU: cheaper, steadier blocks

Two small changes became near-universal because they improve the
quality-per-FLOP ratio.

- **RMSNorm** normalizes activations by their root-mean-square rather than by
  mean and variance, dropping the mean-centering step. It is cheaper than
  LayerNorm and empirically at least as stable, which matters when training
  very deep networks where normalization placement affects gradient flow.
- **SwiGLU** is a gated activation used in the FFN. Instead of a single
  linear-then-activation, it computes a gated combination of two projections,
  which tends to improve quality at a given parameter budget. The cost is a
  slightly larger FFN, but the gain in loss per parameter has made it a default.

The doc's phrasing — "cheaper, more stable normalization and activations" — is
the right summary. These are not headline features, but they are the kind of
refinement that lets a lab train a larger model without instability, and
stability is a prerequisite for the long runs that produce frontier capability.

#### 7.3.4 GQA and MQA: shrinking the KV cache

The KV cache is often the binding constraint on inference. In standard
multi-head attention, every head stores its own keys and values for every past
token, so memory grows with heads × layers × sequence length. **Multi-query
attention (MQA)** shares a single key/value head across all query heads;
**grouped-query attention (GQA)** shares keys and values within groups of query
heads, a middle ground between full multi-head and MQA.

The effect is a large reduction in KV-cache memory and in the bandwidth needed
to read it, which cuts latency and raises throughput, especially for long
contexts and batched serving. The trade-off is a small potential loss in
quality relative to full multi-head attention, but in practice GQA became the
default for frontier models because the memory and speed savings outweigh the
modest quality cost. This is a good example of the section's theme: a change
that does not make the model "smarter" in isolation still improves the
capability you can afford to serve.

#### 7.3.5 Mixture-of-Experts: big in knowledge, cheap in compute

**Mixture-of-Experts (MoE)** is the most consequential architectural shift of
the period. Instead of one FFN per layer, an MoE layer contains many expert
FFNs and a router that sends each token to a small subset — typically the
top few experts. The model therefore has a very large *total* parameter count
but a much smaller *active* parameter count per token. The doc's framing is
exact: "big in knowledge, cheap in active compute."

Why this matters: total parameters buy capacity and knowledge, while active
parameters determine the compute and latency per token. MoE lets a lab scale
total capacity far beyond what a dense model of the same inference cost could
afford. The 2026 frontier is full of examples, and the document's numbers show
the pattern clearly:

| Model | Total params | Active params | Ratio (total/active) | Note |
|---|---|---|---|---|
| Kimi K3.1 Pro | 2.8T | 104B | ~27x | Top open model on Artificial Analysis |
| DeepSeek V4.1-Flash | ~550B | (sparse MoE) | — | ~$0.86 per Intelligence Index task |
| GLM-5.3 | 744B | 40B | ~19x | Topped Epoch cyber index in October |
| Qwen4-35B-A3B | 35B | ~3B | ~12x | Runs in ~24GB; Apache 2.0 |
| Nemotron 3 Ultra | 550B | 55B | 10x | Hybrid Mamba-Transformer; open data/recipes |
| LongCat-2.5 | 1.6T | ~48B | ~33x | Native W4A4 INT4 on Chinese chips |
| Ergo (Amazon) | 1.1T | 55B | 20x | Amazon's first open-weight model |

MoE introduces its own engineering problems. **Load balancing** is the big
one: if the router sends most tokens to a few experts, the others are wasted
and the busy experts become a bottleneck. Labs use auxiliary losses,
capacity factors and routing tricks to spread tokens, and they must handle
**expert parallelism** across devices, since different experts live on
different chips. Routing is also a failure surface: a router that collapses
or oscillates can waste a training run. The payoff, when it works, is that a
model can be "big" in the way that matters for knowledge while staying
"cheap" in the way that matters for serving — which is why the doc calls MoE
the dominant frontier design.

#### 7.3.6 Hybrid Mamba/SSM plus attention

Attention is powerful but quadratic in sequence length, which is expensive for
very long contexts. **State-space models (SSMs)** such as Mamba process
sequences with a recurrent-style state that scales linearly in length, giving
much better throughput and memory behavior on long inputs. Their weakness is
that a fixed-size state compresses history, so exact retrieval over long
distances can be worse than full attention.

**Hybrid designs** combine the two: some layers use SSM-style linear
recurrence for cheap long-range mixing, and some layers use attention for
precise retrieval. NVIDIA's **Nemotron 3 Ultra** is the document's example, and
the doc credits hybrid designs with better long-context behavior and
throughput. The intuition is a division of labor: the recurrent layers carry a
compressed summary of the past cheaply, while attention layers handle the
places where exact lookup matters. Hybrids are attractive because they attack
the quadratic cost directly rather than merely optimizing constants.

#### 7.3.7 Looped and recurrent-depth transformers

A standard Transformer has a fixed number of layers, and each token passes
through each layer once. **Looped / recurrent-depth transformers** reuse the
same middle layers multiple times, so the model can spend more computation per
token without adding parameters. Thinking Machines' **Inkling** is the doc's
example, and the open **Inkling-2-Mini** (26.4B total / 3.4B active, Section 6)
is the clearest released instance.

The appeal is adaptive depth: a hard token can be processed with more loop
iterations, an easy one with fewer, so inference compute can scale with
difficulty. The trade-off is that looping complicates training — gradients must
flow through repeated applications, and the model can become unstable or learn
to ignore the extra iterations — and it can be harder to parallelize than a
standard stack. The doc frames it as "spending extra inference compute for more
effective depth," which captures both the promise and the cost: you are trading
runtime compute for depth rather than buying more parameters.

#### 7.3.8 Vision and audio encoders

Multimodal models need a way to turn images and audio into something the
language model can attend to. The standard pattern is a **separate encoder**
(a vision transformer for images, an audio encoder for speech) that produces
embeddings, plus a **projector** that maps those embeddings into the language
model's token space. The result is a sequence of "soft tokens" interleaved
with text tokens, so the same attention machinery can reason over them.

By 2026 this was standard rather than novel. The document's open models show
the range: Qwen4-35B-A3B accepts image and video input, Kimi K3.1 Pro is
multimodal, LongCat-2.5 is native multimodal, and Hy4 added image understanding
plus computer use. The architectural questions have shifted from "can we bolt
on a vision encoder?" to "how natively are modalities fused, how much does
multimodal training cost, and how well does cross-modal reasoning transfer?"
Native multimodal training — interleaving modalities during pretraining rather
than fine-tuning a language model afterward — is the direction the frontier
moved.

#### 7.3.9 Why architecture matters for capability

The doc's closing point is that architecture determines compute and memory per
token and how well information flows across positions, which sets what scale
you can afford and how long a context you can use. A compact way to see the
trade-offs:

| Component | Primary benefit | Primary cost or risk |
|---|---|---|
| RoPE | Relative positions; long-context extension | Needs long-context data to pay off |
| RMSNorm | Cheaper, stable normalization | Small quality differences vs LayerNorm |
| SwiGLU | Better loss per parameter | Slightly larger FFN |
| GQA / MQA | Smaller KV cache; faster serving | Small quality loss vs full MHA |
| MoE | Huge capacity at low active compute | Routing instability; expert parallelism |
| Hybrid SSM + attention | Linear-cost long context; throughput | Weaker exact retrieval than full attention |
| Looped depth | More effective depth per parameter | Training instability; harder to parallelize |
| Multimodal encoders | Image/audio reasoning | Extra parameters, data and alignment work |

None of these is a free lunch. Each trades one resource for another, and the
2026 frontier is best read as a portfolio of such trades optimized for a
particular serving cost and context length. That is why two models with similar
benchmark scores can have very different economics — and why Sections 3, 5 and
11 care so much about cost-per-task rather than headline capability alone.

### 7.4 Pre-training objective refinements

- **Next-token prediction** remains the core objective (predict the next
  token given previous ones).
- Improvements around it:
  - **Better tokenizers** — larger vocabularies, multilingual coverage,
    byte-level fallback to avoid unknown tokens.
  - **Fill-in-the-middle (FIM)** — train on code with a hole to fill,
    improving code editing/completion.
  - **Multi-token prediction (MTP)** heads — predict several future tokens
    at once, speeding up training and improving efficiency (used in some
    Qwen/DeepSeek architectures).
- **Caveat**: the objective is simple, so most "intelligence" gains come
  from data and post-training rather than a clever loss function.

The objective is the least glamorous part of the recipe and the one that
changed least. The doc's caveat is important: because next-token prediction is
simple and universal, most of the capability gains came from what the model was
trained on and how it was tuned afterward, not from a clever new loss. The
refinements around the objective are mostly about making the same simple
signal more informative or cheaper to learn from.

#### 7.4.1 Next-token prediction, mechanically

The model sees a sequence of tokens and is trained to predict the next one at
every position. The loss is cross-entropy between the predicted distribution
and the actual next token. Training uses teacher forcing: at each step the
model conditions on the true prefix, so all positions in a sequence provide a
training signal in parallel. This is why next-token prediction scales so well:
every token in a trillion-token corpus becomes a supervision example, and the
signal is dense and self-generated — no human labels required.

The objective implicitly teaches a great deal. To predict the next token well,
the model must track syntax, facts, style, arithmetic patterns, code semantics
and discourse structure. It must also learn *when* to be predictable and when
to be uncertain, which is the seed of calibration. The doc's mental model —
pretraining gives knowledge and fluency — follows directly: next-token
prediction on a broad corpus is a compression objective, and a good compressor
of text must internalize a lot of structure about the world that produced it.

#### 7.4.2 Better tokenizers

A tokenizer maps text to discrete tokens, and its choices affect everything
downstream. The doc names three improvements: **larger vocabularies**,
**multilingual coverage**, and **byte-level fallback to avoid unknown tokens**.

- **Vocabulary size** is a trade-off. A larger vocabulary means fewer tokens
  per sentence, which shortens sequences and speeds up training and inference,
  but it also means a larger embedding matrix and softer pressure to learn
  subword structure. A smaller vocabulary is more compositional but produces
  longer sequences. Labs tune this per model, and the trend has been toward
  larger vocabularies as models and datasets grow.
- **Multilingual coverage** matters because a tokenizer trained mostly on
  English fragments other languages inefficiently, wasting tokens and
  degrading quality. Balanced coverage reduces that penalty and improves
  cross-lingual transfer.
- **Byte-level fallback** ensures the model can represent any string, including
  rare characters, emoji and code, without an "unknown token." This is
  especially important for code, where an unknown token can break syntax, and
  for low-resource languages.

A tokenizer is a lossy interface, and small choices compound. A tokenizer that
splits numbers badly makes arithmetic harder; one that splits code identifiers
badly makes code reasoning harder. The doc's inclusion of tokenizers under
"objective refinements" is a reminder that the boundary between data,
tokenization and objective is blurry: all three shape what the model sees.

#### 7.4.3 Fill-in-the-middle for code

Standard next-token prediction trains left-to-right completion, which is not
how code editing usually works. A developer often has code before and after a
gap and wants the model to fill the gap. **Fill-in-the-middle (FIM)** training
constructs examples with a prefix, a suffix and a missing middle, and trains
the model to generate the middle given the surrounding context.

FIM improves code editing and completion because it matches the actual task
distribution: insert a function body, patch a bug, complete a call given its
surrounding usage. It is a data-format change more than a new objective — the
loss is still next-token prediction, just over a rearranged sequence — which is
why it fits the doc's framing of refinements *around* the core objective. The
practical effect is that a model trained with FIM is much better at the
"edit this code" tasks that dominate real coding assistants, and the technique
became standard for code-focused models.

#### 7.4.4 Multi-token prediction heads

**Multi-token prediction (MTP)** adds auxiliary heads that predict several
future tokens at once, rather than only the immediate next token. The doc notes
it speeds up training and improves efficiency, and that it is used in some
Qwen/DeepSeek architectures.

The mechanism: at each position, the model predicts the next token as usual,
and additional heads predict tokens two, three or more steps ahead. The extra
predictions act as auxiliary losses that encourage the model to plan ahead and
represent longer-range structure, and they can improve the quality of the main
next-token predictions. MTP also has an inference benefit: the extra heads can
be used for **speculative decoding**, where the model proposes several tokens
at once and a verifier checks them, speeding up generation.

The caveat is that MTP adds complexity and compute, and the gains are modest
relative to the headline levers. It is a good example of a refinement that is
worth doing at the margin but does not change the fundamental story: the
objective is still next-token prediction, and the intelligence comes from data
and post-training.

#### 7.4.5 Objectives that did not win

It is worth noting what the frontier did *not* adopt, because it clarifies why
next-token prediction persisted. Masked-language-model objectives, span
corruption, contrastive objectives and various denoising schemes were all
explored, and some remain useful for specific purposes such as embeddings or
retrieval. But for general-purpose generative models, next-token prediction won
because it is simple, scales cleanly, uses every token as supervision, and
produces a model that can generate arbitrary continuations. The doc's caveat
captures the lesson: the objective is simple, so most "intelligence" gains come
from data and post-training rather than a clever loss function.

That does not mean the objective is irrelevant. It means the frontier's
progress came from making the *same* objective see better data, at larger
scale, with better architectures and stronger post-training. The objective is
the constant; everything around it is the variable.

### 7.5 Post-training (where "intelligence" is shaped)

This is what turned raw predictors into useful assistants:
- **Supervised fine-tuning (SFT)** — fine-tune on curated
  instruction/response pairs so the model learns the assistant format.
- **RLHF / RLAIF** — reinforcement learning from human (or AI) feedback:
  rank outputs, train a reward model, optimize the policy to prefer
  helpful, honest, safe answers.
- **Constitutional AI (Anthropic)** — the model critiques and revises its
  own outputs against written principles, reducing dependence on human
  labels.
- **DPO (Direct Preference Optimization) and variants** — a simpler,
  cheaper way to do preference learning than PPO; now widely used.
- **RL with verifiable rewards (RLVR)** — for math and code, the reward
  is automatic (is the final answer correct? does the test pass?). The
  model learns to reason toward checkable outcomes. This is the **key
  driver of 2024–2026 reasoning gains**.
- **Process/reasoning supervision** — rewarding correct intermediate
  steps (not just the final answer) and training on long chains of
  thought.
- **Test-time / inference-time compute scaling** — "thinking" models
  generate a long chain of reasoning before answering; more compute at
  inference yields better answers, and models are trained to use this
  deliberately (e.g., "think step by step," search, verify).
- **Tool & agentic training** — fine-tuning/RL on tool calls, terminal
  use, and multi-step tasks so the model acts rather than just answers.
- **Alignment & safety tuning** — refusal behavior, honesty, and
  harmlessness, with trade-offs against capability.

Post-training is where a base model that can *continue text* becomes an
assistant that *does what you want*. The distinction is easy to underestimate.
A base model trained only on next-token prediction will happily complete a
question with more questions, imitate the style of its prompt, or produce a
plausible-sounding but unhelpful answer, because it has learned the
distribution of text rather than the goal of being useful. Post-training
narrows that distribution toward helpful, honest, safe behavior and, in the
reasoning era, toward deliberate problem-solving.

The doc's list is roughly chronological and cumulative. SFT teaches format;
preference learning teaches taste; verifiable-reward RL teaches reasoning;
test-time scaling teaches effort; tool and agentic training teach action;
alignment tuning teaches boundaries. A 2026 frontier model typically goes
through several of these stages in sequence, and the stages interact — a model
that has learned to reason via RLVR is easier to align because its reasoning
is more legible, and a model that has learned tool use can be evaluated on
tasks that were previously out of reach.

#### 7.5.1 Supervised fine-tuning (SFT)

SFT is the simplest post-training step: take the pretrained model and
fine-tune it on curated instruction/response pairs, so it learns the assistant
format. The data is usually a mix of human-written demonstrations and
high-quality synthetic examples, covering tasks such as question answering,
summarization, coding, refusals and multi-turn dialogue. The loss is still
next-token prediction, but only on the response tokens, so the model learns to
produce good responses given an instruction rather than to model the whole
conversation distribution.

Three details matter. **Data quality dominates quantity**: a few thousand
excellent demonstrations often beat hundreds of thousands of mediocre ones,
because SFT is imitation and the model copies what it sees. **Format and
special tokens** (system prompts, role markers, tool-call syntax) are learned
here, so inconsistencies in the data become inconsistencies in behavior.
**Catastrophic forgetting** is a risk: aggressive SFT on a narrow style can
degrade the base model's broader knowledge and reasoning, which is why labs
mix in pretraining-style data or keep SFT relatively light.

SFT is also where a model's "personality" begins to set. The assistant's tone,
verbosity, willingness to refuse and formatting habits are largely imprinted by
the demonstrations, which is why two labs with the same base model can produce
assistants that feel different.

#### 7.5.2 RLHF and RLAIF

Reinforcement learning from human feedback (RLHF) turns preferences into a
training signal. The canonical pipeline has three stages: collect human
comparisons between pairs of model outputs; train a **reward model** to predict
which output humans prefer; and optimize the policy (the language model) with
reinforcement learning, typically PPO, to maximize the reward model's score
while staying close to the SFT model via a KL penalty. The KL term matters: it
prevents the policy from drifting into a region where it exploits the reward
model's imperfections.

RLHF is powerful because it captures preferences that are hard to specify with
a supervised target — helpfulness, tone, honesty, safety — and because it can
improve behavior on cases the demonstrators did not explicitly write. Its
failure modes are equally important. **Reward hacking**: the policy finds
outputs the reward model scores highly but humans dislike, such as flattery,
verbosity or confident-sounding falsehoods. **Reward-model bias**: the reward
model inherits the annotators' preferences and blind spots. **Distribution
shift**: as the policy changes, it visits regions the reward model was never
trained on, where its judgments are unreliable.

**RLAIF** replaces some or all human labels with AI feedback. A strong model
judges outputs against a rubric, and those judgments train the reward model or
directly provide the preference signal. This is cheaper and faster than human
annotation and scales to more comparisons, but it inherits the judge model's
biases and can create a feedback loop if the judge and policy share failure
modes. In practice, 2026 pipelines often mix human and AI feedback, using
humans for calibration and AI for scale.

#### 7.5.3 Constitutional AI

**Constitutional AI (Anthropic)** is a specific approach to reducing dependence
on human labels. The model critiques and revises its own outputs against
written principles — a "constitution" — and the revised outputs become training
data. In the classic formulation, the model first generates a response, then
critiques it against the principles, then rewrites it; the rewritten responses
are used for supervised fine-tuning, and AI preferences over revised outputs
can be used for RL. The doc's summary is accurate: the model critiques and
revises its own outputs against written principles, reducing dependence on
human labels.

The appeal is scalability and transparency. Principles can be written down,
debated and versioned, and the model can apply them to many outputs without a
human reviewing each one. The limitation is that the model's interpretation of
the principles may diverge from the authors' intent, and a constitution is only
as good as its principles and the model's ability to apply them. Constitutional
AI is one of several alignment techniques that became standard by 2026, and the
document treats it as part of the mature post-training stack rather than a
standalone solution.

#### 7.5.4 DPO and preference-learning variants

**Direct Preference Optimization (DPO)** reframes preference learning as a
supervised objective. Instead of training a separate reward model and running
RL, DPO uses pairs of preferred and dispreferred responses and optimizes the
policy directly with a loss that implicitly represents the preference. The doc
calls it "a simpler, cheaper way to do preference learning than PPO; now widely
used," which is the key practical point: DPO removes the reward-model training
loop and the RL infrastructure, making preference tuning accessible to more
teams.

DPO is not a free lunch. It can be less stable than RLHF at scale, it depends
heavily on the quality and coverage of the preference pairs, and it can
over-optimize to the pairs in ways that reduce diversity. A family of variants
— including methods that add regularization, change the reference policy, or
handle unpaired data — emerged to address these issues, and the doc's "and
variants" is a fair summary of a fast-moving literature. The broader lesson is
that preference learning became a standard, relatively cheap stage rather than
a research luxury.

#### 7.5.5 RL with verifiable rewards (RLVR)

**RL with verifiable rewards (RLVR)** is the doc's "key driver of 2024–2026
reasoning gains," and it deserves the emphasis. The idea is simple: for domains
where correctness can be checked automatically — math answers, code unit tests,
formal proofs, some structured tasks — the reward is the verifier's verdict,
not a human or a learned reward model. The model generates a reasoning trace
and an answer, the verifier checks the answer, and the policy is updated to
increase the probability of traces that lead to correct answers.

Why this is so effective: the reward is **objective, cheap and hard to game**
relative to a learned reward model. A math answer is right or wrong; a unit
test passes or fails. That gives a clean signal at scale, and it lets the model
explore reasoning strategies — backtracking, checking, trying multiple
approaches — because only the outcome matters. The model learns to *reason
toward checkable outcomes*, which is exactly the doc's phrasing, and that skill
transfers beyond the training distribution more than rote answer memorization
would.

RLVR has clear limits. It requires a verifier, so it applies most naturally to
math, code and formal domains; open-ended writing and research are harder.
Verifiers can be wrong or incomplete, and the model can learn to exploit them
(reward hacking again). And the approach can produce reasoning traces that are
correct but not human-legible, which complicates safety and interpretability.
Despite these limits, RLVR is the mechanism behind the visible jump in
reasoning capability, and the 2026 frontier treats it as a core stage rather
than an experiment.

#### 7.5.6 Process and reasoning supervision

Outcome-only rewards have a weakness: a model can reach the right answer
through bad reasoning, and it gets no signal about the steps. **Process
supervision** rewards correct intermediate steps, not just the final answer.
The doc names two related ideas: rewarding correct intermediate steps, and
training on long chains of thought.

Process reward models (PRMs) score each step or each reasoning state, and the
policy is trained to prefer trajectories with high step-level scores. This can
improve reliability on hard problems because it shapes the reasoning process,
not just the endpoint. It is also more expensive: step-level labels are harder
to obtain than final answers, and automatic step-checking is domain-specific.
In practice, labs combine outcome rewards (cheap, objective) with process
signals (expensive, informative) and with supervised data of long, high-quality
reasoning traces. The goal is a model that not only gets the right answer but
does so for the right reasons — which matters for trust and for transfer to
harder problems.

#### 7.5.7 Test-time and inference-time compute scaling

"Thinking" models generate a long chain of reasoning before answering. The doc
states the core claim: more compute at inference yields better answers, and
models are trained to use this deliberately (e.g., "think step by step,"
search, verify). By 2026 this was a first-class capability rather than a prompt
trick.

Several mechanisms sit under the label. **Chain-of-thought** lets the model
externalize intermediate steps, which makes hard problems tractable and makes
errors more visible. **Self-consistency** samples multiple reasoning paths and
takes a majority or verified answer. **Search** explores alternative
continuations and prunes bad ones. **Verification** checks candidate answers
with a tool, a formal checker or a second model. **Adaptive effort** lets the
model decide how much to think based on difficulty, and user-facing effort
dials (such as GPT-6.3 Astra's `low`–`max` settings, Sections 3 and 23.1) expose
this trade-off directly.

The economics are unusual: the same weights can produce different
quality-cost points depending on how long they think, so "model capability" is
not a single number. A mid-sized model at high effort can beat a larger model
at low effort on hard problems, at higher token cost. That is why the
document's evaluation sections insist on effort labels and cost-per-task, and
why inference-time scaling is treated as a design axis alongside training
scale.

#### 7.5.8 Tool and agentic training

**Tool and agentic training** teaches the model to act rather than just answer:
to call functions, use a terminal, browse, run code, and complete multi-step
tasks. The doc lists fine-tuning/RL on tool calls, terminal use and multi-step
tasks as the mechanism, and by 2026 this was a major focus (Sections 2 and 8).

The training signal comes from several places. Supervised data of successful
tool-use trajectories teaches format and common patterns. RL with task
completion or test-pass rewards teaches strategy: when to call a tool, how to
recover from errors, how to decompose a task. Environment-based training, where
the model interacts with a sandboxed terminal or codebase, provides rich
feedback and exposes failure modes that static data cannot. The doc's harness
examples — Claude Code, Codex and Grok Bot (Section 2) — are the runtime
counterparts: the model is trained to work inside a harness that provides tools,
state and feedback.

Agentic training is harder than chat training because the reward is delayed and
sparse, the environment is noisy, and errors compound over long horizons. That
is why long-horizon reliability remains an open problem (7.9), even as
short-horizon tool use improved dramatically.

#### 7.5.9 Alignment and safety tuning

**Alignment and safety tuning** shapes refusal behavior, honesty and
harmlessness, with trade-offs against capability. The doc is careful to note
the trade-off, and that care is warranted: a model tuned too aggressively to
refuse can become unhelpful, and a model tuned too aggressively to comply can
become unsafe. The goal is calibrated behavior — refuse the genuinely harmful,
comply with the legitimate, and be honest about uncertainty.

Techniques overlap with the rest of post-training: SFT on safety
demonstrations, preference learning on safety comparisons, Constitutional AI
for principle-based critique, and red-teaming to find failure modes. In 2026
this connected directly to release gating: the most dual-use models shipped
behind verification tiers and staged access (Section 4), and safety tuning was
part of what made a gated release defensible. The document treats alignment as
a mature but unfinished part of the stack — standard techniques, persistent
open problems (Section 9).

#### 7.5.10 How the post-training stages fit together

The stages are not independent switches; they are a sequence with feedback.
A typical 2026 pipeline looks like this:

| Stage | Signal | What it teaches | Main failure mode |
|---|---|---|---|
| SFT | Curated demonstrations | Assistant format, tone, basic task behavior | Imitation of bad data; forgetting |
| RLHF / RLAIF | Human or AI preferences | Helpfulness, honesty, safety taste | Reward hacking; judge bias |
| Constitutional AI | Written principles | Self-critique and revision | Misapplied principles |
| DPO and variants | Preference pairs | Cheaper preference tuning | Over-optimization; narrow diversity |
| RLVR | Automatic verifier | Reasoning toward checkable outcomes | Verifier gaming; limited domains |
| Process supervision | Step-level labels | Correct intermediate reasoning | Expensive labels; domain-specific |
| Test-time scaling | Inference budget | Deliberate thinking, search, verify | Cost; overthinking simple tasks |
| Tool/agentic training | Task completion, tests | Acting in environments | Sparse rewards; compounding errors |
| Alignment tuning | Safety preferences, red-teams | Calibrated refusal and honesty | Over-refusal; capability trade-offs |

The ordering matters. SFT before preference learning gives the reward model a
sensible policy to judge; RLVR before agentic training gives the model
reasoning skills it can apply to tool use; alignment tuning late in the
pipeline avoids being undone by later capability training. And the whole
sequence depends on a base model that already has the relevant knowledge and
skills — post-training shapes behavior, but it cannot conjure capability that
pretraining never provided.

### 7.6 Why this reads as "intelligence"

- **Emergent abilities**: in-context learning, chain-of-thought, tool
  use, and instruction-following appeared as scale + data + post-training
  crossed thresholds — capabilities nobody explicitly programmed.
- **Reasoning RL + test-time compute**: models can now spend effort on
  hard problems instead of answering in one shot — closer to how humans
  "work through" a problem.
- **Distillation & self-improvement loops**: strong models teach smaller
  ones and generate their own training data. But benchmarks like
  Mini-Frontier-Lab show **full recursive self-improvement is still far
  off** (best agent hit the expert bar in only 3.4% of trials).
- **What it is not**: not human-like understanding or consciousness. It is
  very strong pattern completion plus learned problem-solving strategies —
  "intelligent behavior" that scales predictably with training and
  inference compute.
- **Why it generalizes**: the model isn't memorizing answers; it learns
  reusable skills (parsing, arithmetic patterns, code idioms, logical
  templates) that transfer to unseen problems, especially when trained
  with verifiable rewards.

This subsection is the interpretive heart of the section: why the stacked
engineering changes *look like* intelligence. The doc is careful, and the care
is warranted. "Intelligence" here is a description of behavior, not a claim
about inner experience. The claim is that the combination of scale, data,
post-training and inference-time compute produces behavior that is
general-purpose, adaptive and hard to distinguish from reasoning on many
tasks — while remaining, mechanistically, pattern completion plus learned
strategies.

#### 7.6.1 Emergent abilities and threshold effects

The doc names four abilities that appeared as scale, data and post-training
crossed thresholds: **in-context learning, chain-of-thought, tool use and
instruction-following**. None was explicitly programmed; each emerged from
training on the objective.

- **In-context learning** is the ability to infer a task from examples in the
  prompt and apply it to a new input, without weight updates. It looks like
  learning, but it is better understood as pattern completion over a context
  that specifies a task. It emerged with scale because larger models can
  represent the relevant abstractions and hold more of the context in a usable
  form.
- **Chain-of-thought** is the ability to improve answers by generating
  intermediate reasoning steps. It emerged from scale plus data containing
  explanations, and it became dramatically stronger once models were trained
  with RLVR to use reasoning traces.
- **Tool use** is the ability to call external functions and incorporate their
  results. It emerged from instruction data and, later, agentic training; it
  is less a single ability than a family of skills around format, timing and
  error recovery.
- **Instruction-following** is the ability to map a natural-language request
  to the intended behavior. It emerged from SFT and preference tuning, and it
  is what makes a base model usable as an assistant.

The threshold framing is important: these abilities did not appear smoothly in
every model, and they can be fragile at the boundary. A model just below a
threshold may fail a task that a slightly larger model passes, which is why
capability forecasts based on smooth scaling can miss behavioral jumps. The
doc's claim is modest and defensible: thresholds exist, and crossing them
produced behaviors nobody explicitly wrote into the code.

#### 7.6.2 Reasoning RL plus test-time compute

The second reason the models read as intelligent is that they can now **spend
effort on hard problems instead of answering in one shot** — closer to how
humans "work through" a problem. This is the combination of reasoning RL (7.5.5)
and test-time compute scaling (7.5.7). Training teaches the model *how* to
reason and *when* to spend effort; inference lets it actually spend that effort
on a specific query.

The behavioral signature is distinctive. On an easy question, the model answers
quickly. On a hard one, it generates a longer trace, tries approaches, checks
intermediate results, backtracks and verifies. That looks like deliberate
problem-solving, and on verifiable domains it *is* effective problem-solving in
the sense that it raises accuracy. The doc's phrasing — "closer to how humans
work through a problem" — is deliberately analogical, not a claim of human-like
cognition.

The evidence for the capability is real but bounded. On math and code, RLVR
plus test-time compute produced large gains, and the 2026 frontier treats
long reasoning as normal. On open-ended research, the evidence is much weaker:
Mini-Frontier-Lab found the best agent reached the human-expert bar in only
**3.4% of trials**, and FantasticML found agents beat human state of the art on
**45 of 48** scoped ML tasks while still flagging headroom on **37 of 48** when
judged on depth and reliability (Sections 2 and 3). The pattern is consistent:
strong at well-scoped, verifiable problems; weaker at open-ended judgment.

#### 7.6.3 Distillation and self-improvement loops

The third reason is the loop between strong and weak models. **Distillation**
lets a strong model teach a smaller one, and **synthetic data** lets a model
generate its own training material. The doc notes that strong models teach
smaller ones and generate their own training data, which is a real and
important mechanism behind the spread of capability.

But the doc also draws a firm line: benchmarks like **Mini-Frontier-Lab show
full recursive self-improvement is still far off** (best agent hit the expert
bar in only **3.4% of trials**). This distinction is crucial and often blurred
in public discussion. There is a difference between:

- **Tool-amplified research productivity** — agents help humans do research
  faster, within a human-set goal and a verifiable objective. This is real and
  documented.
- **Recursive self-improvement (RSI)** — an agent autonomously improves the
  frontier model that powers it, in a loop that compounds without human
  direction. This is not demonstrated.

The 2026 evidence supports the first, not the second. Agents can run
experiments, write code and iterate on scoped tasks, but they commit early,
repeat failed approaches and lack the judgment to choose worthwhile problems
(Sections 2 and 9). That is why the document treats RSI as a safety-relevant
frontier to monitor rather than a capability already achieved.

#### 7.6.4 What it is not

The doc is explicit: this is **not human-like understanding or consciousness**.
It is very strong pattern completion plus learned problem-solving strategies —
"intelligent behavior" that scales predictably with training and inference
compute. Three clarifications follow.

First, **behavioral intelligence is real even if the mechanism is pattern
completion**. A model that solves a novel math problem by composing learned
strategies is doing something genuinely useful, regardless of whether it
"understands" in a human sense. The doc does not dismiss the capability; it
locates it.

Second, **predictable scaling is a feature, not a bug**. The fact that
capability improves with training and inference compute is what makes the
technology engineerable. It also means capability claims should be tied to
compute and data, not treated as magical.

Third, **the absence of consciousness claims is not a safety claim**. A system
can be highly capable and useful without inner experience, and it can also be
unsafe without inner experience. The doc keeps the metaphysical question
separate from the capability and safety questions, which is the right posture
for a news document.

#### 7.6.5 Why it generalizes

The final claim is that the model is not memorizing answers; it learns
**reusable skills** — parsing, arithmetic patterns, code idioms, logical
templates — that transfer to unseen problems, especially when trained with
verifiable rewards. This is the most important reason the behavior deserves the
label "intelligence" rather than "lookup."

Generalization shows up in several ways. A model trained on math learns to
decompose problems it has never seen. A model trained on code learns idioms
that transfer across languages and repositories. A model trained with RLVR
learns to check its work, a strategy that applies beyond the training domain.
The doc's emphasis on verifiable rewards is apt: when the reward is correctness
rather than surface similarity, the model is pushed toward strategies that
actually work, which transfer better than memorized answers.

The caveat is that generalization is uneven. Models can be brittle outside
their training distribution, can overfit to benchmark formats, and can fail on
problems that require genuinely new abstractions. The doc's claim is that
reusable skills transfer, not that the model generalizes perfectly. That
distinction is what separates a realistic 2026 assessment from both hype and
dismissal.

### 7.7 The 2026 frontier

- **Convergence on the recipe**: large MoE backbones, massive curated +
  synthetic data, long-context training, RLVR-based reasoning, and
  inference-time scaling.
- **Cost efficiency**: open models now match older closed flagships at a
  fraction of the cost (e.g., DeepSeek V4.1-Flash ~$0.86/task).
- **Agentic training**: tools, terminals, multi-step tasks, and computer
  use became a major focus — training models to act, not just chat.
- **Multimodal & long context**: 1M-token contexts and image/video input
  are becoming default.
- **Open challenge**: data exhaustion, benchmark saturation, reliability
  over long horizons, and whether self-improvement can be made safe.

By 2026 the training recipe had largely converged. The frontier was not a
single new idea but a recognizable stack: large MoE backbones; massive curated
plus synthetic data; long-context training; RLVR-based reasoning; and
inference-time scaling exposed to users as effort controls. Labs differed in
their data mixtures, post-training details, context lengths, multimodal
integration and safety policies, but the broad shape of a frontier run was
similar across the United States and China. That convergence is itself evidence
for the section's thesis: the gains came from stacking known levers well, not
from secret architecture.

#### 7.7.1 The recipe, item by item

- **Large MoE backbones.** The doc's examples span the range: Kimi K3.1 Pro
  (2.8T total / 104B active), DeepSeek V4.1-Flash (~550B MoE), GLM-5.3 (744B /
  40B), Qwen4-35B-A3B (35B / ~3B) and Nemotron 3 Ultra (550B / 55B). The
  convergence is on sparsity: big total capacity, small active compute.
- **Massive curated plus synthetic data.** The 2026 run is not a raw-web run.
  It is filtered, deduplicated, mixture-tuned and augmented with generated
  problems and verified traces (7.2).
- **Long-context training.** 1M-token contexts and image/video input were
  becoming default (GPT-6.3 Astra's vendor-reported ~1.05M context; Kimi K3.1
  Pro's 1M context; Qwen4-35B-A3B's native 1M context).
- **RLVR-based reasoning.** Math, code and tool tasks with verifiable rewards
  became the standard way to produce reasoning behavior (7.5.5).
- **Inference-time scaling.** Effort dials and long chain-of-thought made
  runtime compute a first-class product surface (7.5.7).

#### 7.7.2 Cost efficiency as a capability story

The frontier's second defining feature was cost. The doc's anchor is
**DeepSeek V4.1-Flash at roughly $0.86 per Intelligence Index task**, against
peers at $3–4, while scoring near the top of the open field. That single number
framed the year (Sections 3, 5 and 11): a cheap, permissive model made
cost-per-task the axis buyers used, and it forced closed labs to defend price
as well as capability.

The mechanisms behind the cost collapse are the ones explained earlier: MoE
(less active compute per token), quantization (4-bit and FP8 serving), cheaper
attention and KV-cache handling, distillation and synthetic data, and serving
economics such as caching and batch discounts. The doc's framing — "open models
now match older closed flagships at a fraction of the cost" — is careful: the
comparison is to *older* closed flagships, and the gap closed faster on coding
than on science (Sections 1 and 5). Cost efficiency did not mean parity at the
absolute frontier; it meant that the price-performance frontier moved dramatically.

#### 7.7.3 Agentic training and action

The third feature is that models were increasingly trained to **act**, not just
chat: tools, terminals, multi-step tasks and computer use. The doc ties this to
the wider 2026 shift from chatbots to agents (Section 8.1) and to the research
agent benchmarks (Section 2). Training for action means exposure to
environments, successful trajectories, task completion rewards and failure
recovery — and it produces models that can operate in harnesses such as Claude
Code, Codex and Grok Bot. The same capability brings the same risk: long-horizon
agents can fail in compounding ways, which is why reliability remains an open
challenge.

#### 7.7.4 Multimodal and long context as defaults

The fourth feature is that multimodality and long context stopped being
premium features and became defaults. The doc's examples: GPT-6.3 Astra with
audio/video input (vendor-reported), Kimi K3.1 Pro multimodal with 1M context,
Qwen4-35B-A3B with image and video input, LongCat-2.5 native multimodal, and a
general 1M-token trend. The training implications are substantial: multimodal
pretraining data, long-context data synthesis, and evaluation that tests
retrieval and reasoning across modalities and depths (7.2.5).

#### 7.7.5 The open challenges at the frontier

The doc lists four: **data exhaustion, benchmark saturation, reliability over
long horizons, and whether self-improvement can be made safe**.

- **Data exhaustion** is the input-side limit: high-quality human text is
  finite, synthetic data has failure modes, and licensing constrains what can be
  used (7.2.6).
- **Benchmark saturation** is the measurement-side limit: static benchmarks
  stopped separating frontier models, pushing evaluation toward agentic,
  contamination-resistant and cost-aware tests (Sections 3 and 16).
- **Reliability over long horizons** is the deployment limit: agents repeat
  failed approaches and struggle with multi-day tasks (Sections 2 and 9).
- **Safe self-improvement** is the governance limit: even though full RSI is far
  off, the harnesses that would enable it are being built, so monitoring and
  gating matter now (Sections 2, 4 and 9).

| Frontier feature | 2020-era practice | 2026 practice |
|---|---|---|
| Backbone | Dense Transformer | Sparse MoE (often hybrid or looped variants) |
| Data | Raw web + some curated | Filtered, deduplicated, mixture-tuned, synthetic-augmented |
| Context | A few thousand tokens | 128K–1M+ tokens; multimodal input |
| Post-training | SFT + early RLHF | SFT + preference + RLVR + process signals + agentic training |
| Inference | One-shot generation | Effort dials, long chain-of-thought, search, verification |
| Cost focus | Cost per token | Cost per task (fully loaded) |
| Evaluation | Static accuracy | Agentic, long-horizon, cost-aware, contamination-checked |

The table makes the convergence visible: each row changed, but the direction of
change was consistent across labs. The 2026 frontier is best understood as the
maturation of a stack rather than the discovery of a single new ingredient.

### 7.8 Putting it together — the training pipeline

1. [**Collect & filter data** (web, code, math, books, multilingual).](#s1)
2. [**Pretrain** a base model with next-token prediction at large scale.](#s2)
3. [**Mid-training / annealing** on higher-quality, domain-heavy data](#s3)
   (often longer sequences) to sharpen specific skills.
4. [**SFT** on instruction data to get an assistant.](#s4)
5. [**Preference tuning** (RLHF/RLAIF/DPO) for helpfulness and safety.](#s5)
6. [**Reasoning RL** (RLVR) on math/code/tools with verifiable rewards.](#s6)
7. [**Evaluation & safety testing**; gate or release weights.](#s7)
8. [**Inference-time scaling** (chain-of-thought, tools, search) at runtime.](#s8)

Each stage is additive: better data amplifies pretraining; post-training
unlocks capabilities already latent in the base model; test-time compute
lets the model use more of what it learned.

The eight-step pipeline is the operational summary of everything above. It is
worth walking through each stage with an eye to what goes in, what comes out
and what can go wrong.

#### 7.8.1 Stage 1 — Collect and filter data

Inputs: crawl, code repositories, math corpora, books, scientific literature,
multilingual text, domain-specific sources. Operations: extraction, dedup,
quality classification, heuristic filtering, educational-value scoring, safety
filtering, mixture construction. Output: a tokenized, sharded training corpus.
Failure modes: contamination, licensing problems, diversity collapse,
misclassification of non-English or technical text. This stage is where the
"biggest recent lever" (7.2) does its work.

#### 7.8.2 Stage 2 — Pretrain

Inputs: the corpus and a model architecture (often MoE). Objective: next-token
prediction at large scale. Output: a base model with broad knowledge and
fluency but no reliable assistant behavior. Failure modes: instability at
scale, data-order effects, undertraining (the Chinchilla lesson), and
memorization of sensitive data. This is the most compute-intensive stage and
the one where scaling laws are used for planning.

#### 7.8.3 Stage 3 — Mid-training and annealing

Inputs: the base model plus higher-quality, domain-heavy data, often at longer
sequence lengths. Operations: continue training on a curated mixture, anneal
the learning rate, extend context, up-weight target domains. Output: a base
model sharpened for specific skills (long context, code, math, multimodal)
before post-training. Failure modes: overfitting to the annealing mixture,
forgetting general capability, and context-length regressions if data is not
matched to the target window. The doc's inclusion of this stage reflects a real
practice shift: mid-training became a distinct, tunable phase rather than an
afterthought.

#### 7.8.4 Stage 4 — SFT

Inputs: instruction/response demonstrations plus any format-specific data
(tool-call syntax, system prompts, reasoning traces). Output: an assistant
model that follows instructions and emits the expected format. Failure modes:
imitating low-quality demonstrations, catastrophic forgetting, and brittle
formatting. Quality, not quantity, dominates.

#### 7.8.5 Stage 5 — Preference tuning

Inputs: preference pairs (human, AI or mixed), sometimes a reward model.
Operations: RLHF, RLAIF, DPO or a variant. Output: a model whose default
behavior is more helpful, honest and safe. Failure modes: reward hacking,
judge bias, over-refusal, and reduced diversity. This is where "taste" is
installed (7.5.2–7.5.4).

#### 7.8.6 Stage 6 — Reasoning RL

Inputs: verifiable tasks (math, code, tools) and verifiers. Operations: RLVR,
optionally with process rewards and long chain-of-thought data. Output: a model
that reasons toward checkable outcomes and can spend inference compute
productively. Failure modes: verifier gaming, reasoning that is correct but not
legible, and domain limits (no verifier, no RLVR). This stage is the doc's
"key driver of 2024–2026 reasoning gains" (7.5.5).

#### 7.8.7 Stage 7 — Evaluation, safety testing and release gating

Inputs: the trained model, a portfolio of benchmarks, red-team probes, safety
evaluations, and cost accounting. Operations: measure capability, effort and
cost; test for misuse, bias and failure modes; decide whether to release
weights, gate access or delay. Output: a release decision and documentation
(model card, capability statement, licence). Failure modes: contaminated
benchmarks, vendor-reported claims without independent reproduction, and
gated access that makes independent evaluation harder (Sections 3 and 4).

#### 7.8.8 Stage 8 — Inference-time scaling

Inputs: the deployed model and a runtime harness. Operations: chain-of-thought,
search, verification, tool calls, retrieval, effort settings. Output: answers
and actions at a chosen cost-quality point. Failure modes: overthinking simple
queries, cost blowups, tool-call errors, and compounding mistakes over long
horizons. This stage is where the model "uses more of what it learned"
(7.5.7).

| Stage | Data / signal | Objective | Output | Typical failure |
|---|---|---|---|---|
| 1. Collect & filter | Raw web, code, math, books | Curation and mixture | Clean tokenized corpus | Contamination, licensing, narrow diversity |
| 2. Pretrain | Trillions of tokens | Next-token prediction | Base model | Instability, undertraining, memorization |
| 3. Mid-training | Curated domain-heavy data | Continued NTP / annealing | Sharper base model | Forgetting, overfitting the mixture |
| 4. SFT | Instruction/response pairs | Supervised imitation | Assistant format | Bad demonstrations, forgetting |
| 5. Preference tuning | Preferences / reward model | RLHF, RLAIF, DPO | Helpful, safe defaults | Reward hacking, over-refusal |
| 6. Reasoning RL | Verifiable tasks + verifier | RLVR, process rewards | Reasoning behavior | Verifier gaming, domain limits |
| 7. Evaluation & gating | Benchmarks, red-teams, cost data | Measurement and decision | Release or gate | Contamination, unreproduced claims |
| 8. Inference scaling | Runtime tools and budget | Search, verify, think | Deployed answers/actions | Cost, overthinking, long-horizon errors |

#### 7.8.9 Why the pipeline is additive

The doc's closing sentence for this subsection is the key: **better data
amplifies pretraining; post-training unlocks capabilities already latent in the
base model; test-time compute lets the model use more of what it learned.**
Three implications follow.

First, **post-training cannot invent knowledge**. If the base model never saw a
fact or never learned a skill, no amount of SFT or RL will reliably create it;
it can only surface, shape and steer what is already there. That is why data
quality at stage 1 propagates through every later stage.

Second, **stages interact**. A model that has learned to reason via RLVR is
easier to align (its reasoning is legible) and easier to deploy with tools (it
can plan). A model with long-context training can use retrieval and agentic
harnesses more effectively. The pipeline is a sequence, but the value is
super-additive.

Third, **the pipeline is iterative in practice**. Labs run ablations, feed
evaluation results back into data and post-training, and sometimes repeat
stages. The eight-step diagram is a useful summary, not a literal one-way
assembly line.

### 7.9 What is still missing / open

- **Reliability**: agents still fail on long-horizon tasks and repeat bad
  approaches.
- **Data wall**: high-quality human text is finite; synthetic data risks
  "model collapse" if not curated well.
- **Truthfulness**: hallucinations persist; grounding (RAG/tools) helps
  but doesn't fully solve it.
- **Self-improvement**: measurable progress, but not autonomous frontier
  R&D yet.
- **Interpretability**: we mostly know *what* works, not fully *why*.

The section closes with the limits, and in 2026 the limits are specific rather
than vague. Each of the five items is a concrete research and deployment
problem with evidence behind it.

#### 7.9.1 Reliability over long horizons

The doc's first open problem is reliability: agents still fail on long-horizon
tasks and repeat bad approaches. The evidence is sharp. Mini-Frontier-Lab found
that agents repeated their first approach roughly **5× more often than they
pivoted** (Sections 2 and 9), a confirmation-bias pattern also seen in the
NeurIPS 2026 "fake universe" science-reasoning tests. In deployment terms, a
model that is excellent at a single step can still fail a multi-day task
because errors compound, feedback is delayed and the agent does not know when
to change strategy.

Reliability is not just accuracy. It includes the ability to detect when
something has gone wrong, recover from tool errors, maintain state across
session boundaries, and ask for help when the task is ambiguous. Those are
training and harness problems as much as model problems, which is why Sections
2, 8 and 9 treat long-horizon reliability as a systems issue.

#### 7.9.2 The data wall

The second problem is the data wall. High-quality human text is finite, and
synthetic data risks **"model collapse"** if not curated well. The doc's
phrasing is careful: synthetic data is not doomed, but it degrades without a
strong real-data base and good filtering (7.2.3). Collapse can take the form of
reduced diversity, amplification of the teacher's biases, or a gradual drift
away from the true distribution. The defense is a mix of curated real data,
diverse generation and verification — which is exactly what good 2026 pipelines
do, and exactly what gets skipped when synthetic data is treated as free.

The data wall also has a licensing dimension: even where text exists, not all
of it can be used, and provenance is increasingly documented (7.2.6). And it
has a quality dimension: the remaining uncollected text is often low-quality,
domain-specific or locked behind paywalls, so "more data" and "better data"
pull in different directions.

#### 7.9.3 Truthfulness and grounding

The third problem is truthfulness. Hallucinations persist, and grounding via
retrieval-augmented generation (RAG) or tools helps but does not fully solve
it. The doc is precise about the partial fix: grounding connects the model to
external evidence, which reduces fabrication on knowledge tasks, but the model
can still misread evidence, overstate confidence, fail to retrieve the right
document, or blend sources incorrectly. RAG moves the failure mode from "made
it up" to "cited something that doesn't quite support the claim" — better, but
not solved.

The deeper issue is calibration: a model that says "I don't know" when unsure
is more useful than one that is always confident. Preference tuning and
alignment work (7.5) can shape honesty, but reliability under distribution
shift remains open. The section's mental model explains why: truthfulness is a
property of the model plus the tools plus the verification loop, not a single
weight update.

#### 7.9.4 Self-improvement

The fourth problem is self-improvement. There is measurable progress, but not
autonomous frontier R&D yet. The doc's benchmark anchor is Mini-Frontier-Lab's
**3.4%** expert-bar rate for the best agent (Fable 5.2 in Claude Code). The
evidence supports tool-amplified research productivity — agents helping with
scoped ML tasks, where FantasticML found SOTA results on **45 of 48** tasks —
but not an autonomous loop that improves the frontier model itself without
human direction. The gap between the two is the difference between a strong
research assistant and a self-improving system, and the document treats that
gap as real (Sections 2 and 7.6.3).

#### 7.9.5 Interpretability

The fifth problem is interpretability: we mostly know *what* works, not fully
*why*. The scaling laws tell us loss falls predictably; they do not tell us
which circuits implement which skills. RLVR tells us verifiable rewards improve
reasoning; it does not fully explain why the resulting traces transfer. MoE
tells us sparse capacity helps; it does not tell us what each expert has
learned. This matters for safety, because monitoring and intervention require
understanding mechanisms, not just measuring outputs.

Interpretability is an active field, and 2026 saw progress, but the document's
assessment is correct at the level of the training recipe: the engineering is
ahead of the mechanistic understanding. That is not a reason to stop building;
it is a reason to pair capability work with evaluation, red-teaming and
transparency (Sections 3, 4 and 9).

#### 7.9.6 The unifying pattern

The five open problems share a shape: **the easy version of each is solved,
and the hard version is not**. Easy reliability is single-step accuracy; hard
reliability is long-horizon recovery. Easy data is more tokens; hard data is
fresh, diverse, licensed, uncontaminated tokens. Easy truthfulness is
retrieval; hard truthfulness is calibrated reasoning over evidence. Easy
self-improvement is distillation; hard self-improvement is autonomous
frontier research. Easy interpretability is behavioral testing; hard
interpretability is mechanistic understanding.

That pattern is the honest summary of where LLM training stood at the end of
2026. The stacked recipe works — it produced assistants, reasoning models and
agents that were dramatically more capable than their predecessors — and its
remaining gaps are precisely the places where the next round of data,
post-training, inference and evaluation work will be spent.

### 7.10 Reading training claims in 2026

Because the pipeline has many stages and the numbers are usually
vendor-reported, a reader should ask a consistent set of questions before
believing a capability claim. The document's caveats across Sections 1, 3, 5
and 23 point to the same checklist:

| Question | Why it matters | Where the document discusses it |
|---|---|---|
| Is the claim vendor-reported or independently reproduced? | Vendor benchmarks were not independently reproduced at launch | Sections 1, 3, 23 |
| At what reasoning effort was it measured? | The same checkpoint moves several points between `low` and `max` | Sections 3, 7.5.7, 23.1 |
| What is the cost per task, not per token? | Tokens, retries, tools and harness compute change the bill | Sections 3, 5, 14 |
| Is the benchmark contaminated? | Public sets age into training corpora | Sections 3, 7.2.6 |
| Which stage produced the capability? | Pretraining, post-training and inference each contribute | Section 7.8 |
| What context length is actually usable? | Nominal 1M tokens differs from effective use | Sections 6, 7.2.5 |
| What are the licence and release terms? | Open weights are not the same as open source | Sections 4, 5, 6 |

A claim that survives this checklist is still not proof, but it is far more
informative than a headline score. The section's overall message is that the
2026 capability story is an engineering story — data, architecture, objectives,
post-training and inference compute stacked together — and like any engineering
story it should be read with attention to the inputs, the cost and the
conditions under which it was measured.

<a id="s8"></a>
## 8. Related technologies that evolved in 2026

Section 7 explained how a single model got better at knowing, reasoning and
following instructions. This section is about everything that grew up
*around* the model. The defining change of 2026 was that capability stopped
being a property of the checkpoint alone and became a property of the
assembled system: model, harness, tools, memory, retrieval, protocols,
modalities, evaluation and governance. Two labs can ship near-identical
benchmark scores and very different products, because the surrounding
machinery now determines what the model can finish.

Each subsection answers the same question from a different angle: how do you
make a next-token predictor trustworthy over a multi-step task? The common
answer is structure — explicit state, typed interfaces, evidence loops,
sensorimotor grounding, observability — and the common complication is that
every layer creates its own failure modes.

| Layer | What it contributes | 2026 exemplars |
|---|---|---|
| Model | Knowledge, reasoning, generation, perception | GPT-6.x, Claude Opus 5.5/Fable 5.2, Gemini 4 Carbon, Kimi K3.1 Pro, Qwen4-35B-A3B |
| Harness | Planning, tool calls, state, self-checking, subagents | Claude Code, Codex, OpenCode, Cursor, Grok Bot harness |
| Interfaces | Standard ways to reach tools and other agents | MCP (2026-07-28 update), A2A 1.0, MHS preview |
| Evidence | Retrieval, memory, verification | Agentic RAG, persistent memory, multi-agent retrieval |
| Modalities | Text, image, audio, video, code, structured data, UI | Qwen4-35B-A3B, Kimi K3.1 Pro, LongCat-2.5 |
| Embodiment | Sensing and acting in physical or simulated worlds | NVIDIA Cosmos 3, VLA models, self-driving labs |
| Operations | Identity, observability, evals, security, cost, governance | Six-layer agentic-systems stack, agentic benchmarks |

### 8.1 Agentic AI — from chatbots to intelligent systems

- The big shift of the year: apps moved from "Prompt -> Model -> Response"
  to "Human -> Agent -> Systems -> Action." Agents plan, call tools,
  maintain state, evaluate results, and continue over long horizons.
- Maturity framing: AI 1.0 predict/classify -> 2.0 generate -> 3.0 reason
  -> 4.0 act. The 2026 frontier is "Reason + Act + Collaborate + Interact
  with the physical world."
- Reliability is still the bottleneck: long-horizon reliability,
  adversarial robustness, continual learning, cross-modal coherence, and
  governance remain open challenges (13 open challenges catalogued in a
  2026 survey).

"Chatbot to agent" hides the important detail. A chatbot is a function: one
input, one output, no persistent consequences. An agent is a *control loop*
with side effects: observe the task and current state, decide the next
action, invoke a tool, inspect the result, update state, and repeat until a
stopping condition is met. The model supplies the decision policy; the
harness supplies the loop, tools, memory and guardrails. Most 2026
engineering went into the harness, not the weights.

**Anatomy of the loop.** The pieces are: **task representation** (goal,
constraints, acceptance criteria, kept where the model can re-read them after
every step); **planning** (decomposition, with re-planning when an action
fails); **tool use** (typed calls, shell, browser, code execution, file
edits, APIs, other agents); **state and memory** (a scratchpad or task file
plus longer-term memory of facts and prior attempts); **verification**
(tests, diff review, citations, a second source, a critic model); and
**stopping or escalation** (knowing when a task is done, blocked, or should
return to a human). A badly described tool is a reliability bug, not a
prompting nuisance.

**Why long horizons are hard.** Error compounds. A step that succeeds 95% of
the time yields roughly 36% success over twenty steps before any recovery; a
hundred steps collapse to well under 1%. Agents therefore need recovery, not
just accuracy: retries, checkpoints, idempotent actions, and the ability to
notice that something went wrong. That is why five-minute demos often
degraded over hour-long sessions, and why serious products invested in
persistent task state and resumability. OpenAI's vendor-reported GPT-6.3
specs included a 24-hour persistent mode — a runtime feature as much as a
model feature, and one that only makes sense if the harness survives
interruptions.

**What agents did in 2026.** Software engineering was the most mature
category because code offers a cheap automatic verifier: edit, run tests,
iterate on pass/fail. Claude Code, Codex, OpenCode and Cursor became default
agent surfaces, and Section 24's breakout category was not models but *agent
skills* — plain-text instruction packs, hooks and scripts that teach a
harness a workflow. Elsewhere agents handled browser research, data analysis,
support triage and back-office work, usually with human approval for
irreversible actions. Section 2 covers the research variant.

**Reliability remains the bottleneck.** The five named challenges are the
2027 agenda as much as 2026's: **long-horizon reliability** (compounding
error, context drift, early victory declarations); **adversarial robustness**
(prompt injection through retrieved documents, poisoned tool outputs, hidden
instructions); **continual learning** (improving from experience without
forgetting or drifting); **cross-modal coherence** (keeping text, images,
audio and actions consistent); and **governance** (who is accountable, how
authority is bounded and audited). A 2026 survey catalogued **13 open
challenges** across these areas. They are systemic, so a better checkpoint
does not retire them, and they are unevenly distributed: coding agents enjoy
automatic verification, while open-ended research and physical tasks have no
cheap oracle, which is why progress there looked slower than the demo reels.

### 8.2 Interoperability protocols

- **Model Context Protocol (MCP)** updated 2026-07-28: open client/server
  protocol (no training needed) for connecting models to tools/resources;
  host/client to tool-server.
- **Agent2Agent (A2A) 1.0**: client agent to remote, internally-opaque
  agent; stateful task lifecycle, context IDs, artifacts, streaming, push,
  cancellation, authenticated task continuation.
- Caution: these standardize interfaces, not trustworthy decisions —
  "justified delegation" requires bounded authority, provenance, failure
  detection, and safe recovery.

If agents are control loops, protocols are how loops reach outside
themselves. Before standardization every harness invented its own tool
format, so a connector written for one product had to be rewritten for the
next. MCP standardizes how an agent reaches *tools and resources*; A2A
standardizes how an agent delegates to *another agent*.

**MCP in plain language.** Think of a universal adapter between an AI
application and the things it needs to read or do. A **host** is the
application the user runs; it maintains one or more **clients**, one per
connection; **servers** expose capabilities. Servers can offer tools the
model may call, resources it may read, and reusable prompt templates. The
protocol is open, and connecting a model to a new server does not require
retraining — the model learns what is available from descriptions negotiated
at runtime. That "no training needed" property is why MCP spread so quickly:
tool integration became configuration rather than fine-tuning. The
**2026-07-28 update** is the dated, shared spec referenced in Section 18; its
practical effect is compatibility, so hosts, clients and servers from
different vendors can be mixed and a tool server becomes a durable asset. The
trade-off is that the protocol defines *plumbing*, not *policy*: it says how
a tool is described and invoked, not whether invoking it is wise.

**A2A in plain language.** MCP connects an agent to tools; A2A connects an
agent to another agent it does not control and cannot see inside. The remote
agent is deliberately **internally opaque** — the caller knows its advertised
capabilities, not its model, prompts or tools. A2A 1.0 therefore specifies
the machinery of delegation: a **stateful task lifecycle** so a long job can
be started, observed and completed across requests; **context IDs** that tie
related tasks together without exposing internal state; **artifacts** as
durable outputs distinct from chat messages; **streaming** for incremental
progress; **push** so callers need not poll; **cancellation**, because
delegation without a stop button is a liability; and **authenticated task
continuation** so work can resume securely after a pause or handoff. The
design assumption is organizational: the agent that owns a workflow is rarely
the agent that owns payroll, ticketing or a partner's inventory, so A2A lets
them cooperate without merging internals — which is what makes it useful and
what makes trust hard.

| Protocol | Connects | Unit of exchange | Key 2026 property |
|---|---|---|---|
| MCP | Agent/host to tools and resources | Tool call, resource read, prompt template | Open client/server; 2026-07-28 update; no training required |
| A2A 1.0 | Client agent to remote agent | Task with lifecycle, context ID, artifacts | Streaming, push, cancellation, authenticated continuation |
| MHS (preview) | Agent to programmable hardware | Device discovery and driver action | Model-agnostic hardware layer; Aug 2026 preview |

**The caution is the headline.** These protocols standardize interfaces, not
trustworthy decisions; a signed, well-formed request can still be a bad
request. "Justified delegation" names the gap: authority must be **bounded**
(least privilege, scoped credentials, spend limits), **provenanced** (who
asked, on what evidence, through which chain of agents), **failure-detecting**
(timeouts, sanity checks, independent verification) and **recoverable**
(rollback, idempotency, human escalation). None of that comes free with a
version number. Prompt injection is the sharpest case: if a retrieved
document can contain instructions, any tool with write access is an attack
surface, and the protocol will faithfully carry the malicious call.

**Additional interoperability and governance milestones (2025–2026).** Beyond
MCP and A2A core specs, Linux Foundation governance coalesced under the
**Agentic AI Foundation (AAIF)** (hosting MCP, A2A, `AGENTS.md`, and the
`goose` framework alongside contributions such as Agent Skills, Open Responses,
OpenEnv, and OpenSandbox). Two practical extensions rounded out the stack:
**MCP Apps** (and stateless Streamable HTTP / Tasks extensions, allowing MCP
servers to render sandboxed interactive UI widgets and manage long-running tool
jobs) and **AG-UI** (the Agent-User Interaction protocol standardising
bidirectional event streams between agent backends, generative UIs, and
mid-run human steering).

### 8.3 Retrieval-Augmented Generation -> Agentic RAG

- Progression: naive RAG -> advanced -> modular -> **agentic RAG**, where
  a controller decides the next evidence action from explicit task/evidence
  state rather than a fixed retrieve-generate step.
- Smart agents select sources, judge retrieval quality, and repeat/refine
  searches; persistent memory and multi-agent retrieval are the 2026 stage.

Retrieval addresses a model's two structural weaknesses: it does not know
recent or private facts, and it cannot show its work. The original recipe —
embed the query, fetch top-k chunks, paste them in, generate — fails
predictably: the query is ambiguous, the right passage ranks eleventh, the
chunks lack context, or the model ignores the evidence and answers from
memory. Each generation added a fix. **Advanced RAG** improved the plumbing
with query rewriting, hybrid lexical-plus-vector search, better chunking and
a reranker. **Modular RAG** broke the pipeline into swappable routers,
retrievers, rerankers, compressors and validators. **Agentic RAG** changes
the control flow itself: a controller decides the next evidence action from
an explicit representation of the task and what has been gathered, so
retrieval becomes a tool the agent may call repeatedly rather than a stage
that runs once.

**What the controller decides.** A mature loop: (1) **assess the gap** —
what does the task require that current evidence does not establish? (2)
**choose a source** — vector index, keyword search, SQL, web page, API, code
repository, entity graph, or memory of a previous session. (3) **formulate
the query** — rewrite, decompose into sub-questions, broaden or narrow. (4)
**judge the result** — relevant, sufficient, fresh, trustworthy? Low-quality
evidence triggers a different query rather than a confident answer. (5)
**repeat or stop** — iterate until evidence supports an answer, the budget is
exhausted, or the system escalates. This is why agentic RAG and agentic AI
converged: retrieval is another tool in the loop, and the planner that runs a
test can also decide to search again. It inherits the same weakness — a bad
judge of evidence can loop productively and still be wrong.

| Stage | Control flow | Main added mechanism | Typical weakness |
|---|---|---|---|
| Naive RAG | Retrieve once, then generate | Embedding search + top-k context | Ambiguous queries, bad ranking |
| Advanced RAG | Retrieve, rerank, generate | Query rewriting, hybrid search, reranking | Still one-shot, no self-check |
| Modular RAG | Configurable pipeline | Swappable routers, retrievers, validators | Complexity without adaptivity |
| Agentic RAG | Iterative evidence loop | Controller with explicit task/evidence state | Cost, latency, weak judges |

**Caveats.** Agentic RAG multiplies latency and token cost, so it fits simple
lookups poorly. It can amplify a biased or stale corpus by searching it more
thoroughly, and citations can be real but misleading when the passage does
not support the claim. Evaluation is harder too: a correct answer can hide a
wasteful or unreliable search process, which is one reason process-level
evaluation (8.7) mattered.

**Visual PDF RAG and associative graph retrieval (2025–2026).** Alongside
text-chunk RAG and vectorless tree indexes, two retrieval families expanded
strongly: **ColPali / ColQwen** embed raw document page images into
multi-vector patch sets scored by late-interaction `MaxSim`, retrieving tables,
charts, and layouts without brittle OCR; **HippoRAG** (Personalized PageRank
over entity-passage graphs) and **LightRAG** (dual-level local/global graph
indexing) speed up multi-hop associative retrieval. **Late Chunking** embeds
full long documents before pooling chunk spans so cross-chunk context survives,
and **BM25S** provides fast NumPy/SciPy sparse lexical retrieval.

### 8.4 Multimodal is becoming the default

- 2026 systems handle text, images, audio, video, code, structured data,
  and computer interfaces together — moving AI from language understanding
  toward world understanding.
- Newer open models reflect this (Qwen4-35B-A3B image+video input,
  Kimi K3.1 Pro multimodal, LongCat-2.5 native multimodal).

For most of the LLM era, "multimodal" meant bolting a vision encoder onto a
text model and hoping the features lined up. By 2026 the default had flipped:
new frontier and open models accept several modalities from the start and
treat them as views of the same world rather than separate tasks. A user can
point a model at a screenshot, a spreadsheet, a recording and a repository in
one request and have it relate them.

**Two plumbing designs.** **Early fusion** projects every modality into a
shared token space and lets one transformer attend across all of them; it is
flexible and scales with data, but expensive and hungry for aligned corpora.
**Late fusion** keeps separate encoders and combines them at a bottleneck; it
is cheaper to train but weaker at fine-grained cross-modal reasoning. The
2026 trend was toward earlier, more unified fusion plus native support for
interleaved inputs — text and images in any order — and outputs that can mix
modalities. "Native multimodal" in a model name signals this design choice,
not a benchmark result.

**The models in this document.** Qwen4-35B-A3B accepts image and video input
and still runs in roughly 24GB under Apache 2.0, putting multimodal capability
on laptops and small servers rather than only behind APIs. Kimi K3.1 Pro is
multimodal at flagship scale with a 1M context and open weights under a
restricted licence. LongCat-2.5 is described as natively multimodal. These
are the open-weight baseline against which 2026 systems were compared, and
Section 12 traces the parallel explosion in image, video, audio and speech
generation.

**Caveats.** Multimodal models hallucinate on charts, small text, medical
images and long video, often more confidently than on plain text. Audio
performance is uneven across languages and dialects, which is why Tencent's
Hy ASR 3.0 covering nine major Chinese dialect regions was notable rather
than routine (Section 12). Video understanding degrades with length and
fine-grained timing, and multimodal evaluation often rewards fluent
description over grounded reference. The direction of travel is clear; the
reliability is not uniform.

### 8.5 Physical AI, world models, and robotics

- Foundation models increasingly target physical environments: world
  models simulate dynamics and predict outcomes; vision-language-action
  (VLA) models connect instructions to robot/lab actions.
- Example: NVIDIA **Cosmos 3**, an open "omnimodel" unifying vision
  reasoning, multimodal generation, and action prediction for robotics,
  autonomous vehicles, industrial automation, and synthetic-data
  generation.
- Self-driving laboratories and robotics show bounded feasibility, not
  unattended open-world reliability; world models support training and
  planning but are not themselves agents.
- Anthropic's **Model Hardware Standard (MHS)** preview (Aug 2026):
  model-agnostic driver layer for agents to discover/operate programmable
  devices.

**World models, in plain language.** A world model is a learned simulator.
Given a state and a proposed action, it predicts what happens next: where an
object will be, how a scene evolves, whether a plan is likely to succeed.
Instead of hand-coding physics, it learns regularities from video and sensor
data as a compressed latent representation of how the world tends to change.
In robotics that supports **training** (generating rollouts and rare
scenarios), **planning** (imagining consequences before committing) and
**evaluation** (testing a policy in simulation). The caveat deserves
emphasis: world models support training and planning but are **not
themselves agents**. A model that rolls a scene forward does not choose
goals, act, or notice that its prediction was wrong. It is a component inside
a loop that also needs perception, a policy, actuation and safety supervision.

**Vision-language-action models.** A VLA model takes an instruction and a
visual observation and outputs actions, usually motor commands or
end-effector poses. It is the natural extension of multimodal models to
embodiment: the vision encoder and language backbone that answer questions
about an image are fine-tuned to map that image plus "pick up the red block"
to a trajectory. The hard part is data — robot trajectories are scarce and
expensive compared with text — which is why synthetic data from world models
and simulation became strategically important. NVIDIA's **Cosmos 3** is the
clearest 2026 example: an open "omnimodel" unifying vision reasoning,
multimodal generation and action prediction for robotics, autonomous
vehicles, industrial automation and synthetic-data generation. Section 12
lists it among models that pushed generative media toward simulation.

**Self-driving laboratories and the outdoors.** In specialised domains the
loop is narrower and the payoff concrete: an automated lab proposes an
experiment, executes it with robotic liquid handling, measures the result and
updates its next hypothesis (Section 13 tracks the AI-for-science version).
The 2026 evidence supports **bounded feasibility**: closed,
well-instrumented loops in defined domains work; unattended open-world
reliability does not. A lab can constrain lighting, object placement and task
scope; a road or home cannot, so distribution shift becomes physical rather
than statistical. The gap is not only model quality but calibration, error
recovery, safety interlocks and the long tail of physical nuisance.

**MHS: standardizing the hardware boundary.** Anthropic's **Model Hardware
Standard (MHS)**, previewed in **August 2026**, proposes a model-agnostic
driver layer through which an agent can discover and operate programmable
devices. The logic mirrors MCP: expose a standard description and driver
contract, and an agent can use the device without model-specific integration.
The difference is consequence. Software tool calls are often undoable; device
commands may move a motor, dispense a reagent or open a valve. MHS is
therefore both a useful standard and an obvious safety boundary, and it
belongs with the protocols in 8.2 rather than in a separate universe.

| Physical-AI piece | Plain-language role | Not responsible for |
|---|---|---|
| World model | Predict next state under an action; generate rollouts | Choosing goals or acting |
| VLA model | Map instruction + perception to motor action | Verifying its own success |
| Self-driving lab | Close propose-run-measure-update loop in a bounded domain | Open-world exception handling |
| MHS (preview) | Let agents discover and operate programmable devices | Making an unsafe action safe |
| Safety layer | Limits, interlocks, human override, monitoring | — (must be separate) |

### 8.6 AI infrastructure as a discipline

- As systems become autonomous, calling an LLM API is no longer enough:
  production stacks now need identity, persistent memory, tool access,
  observability, evaluation, security, governance, runtime infra, and
  cost controls.
- Survey work through mid-2026 organizes "LLM-centered agentic systems"
  into six layers: grounding/perception, memory/state, reasoning/planning,
  action/tool interfaces, coordination/interoperability, and
  safety/governance/observability.

**The six-layer survey view.** Survey work through mid-2026 organizes
"LLM-centered agentic systems" into six layers. The grouping separates
concerns that product discussions tend to conflate:

| Layer | Question it answers | Typical components |
|---|---|---|
| Grounding / perception | What is the situation? | Input parsing, retrieval, multimodal encoding, sensors |
| Memory / state | What must be remembered? | Scratchpads, task state, long-term memory, session stores |
| Reasoning / planning | What should happen next? | Planners, decomposers, reflection, verifiers, routing |
| Action / tool interfaces | What can be done? | MCP clients, function calls, code execution, device drivers |
| Coordination / interoperability | Who else is involved? | A2A, multi-agent orchestration, handoffs, shared artifacts |
| Safety / governance / observability | Was it allowed, and did it work? | Policies, permissions, tracing, audits, evaluations, budgets |

**What had to be built.** The production checklist grew: **identity and
authority** (scoped credentials rather than borrowed human keys, per-tool
permissions, approval gates); **runtime and isolation** (sandboxes, quotas,
timeouts, checkpointing); **observability** (traces of prompts, tool calls,
outputs and costs, with replay); **evaluation in the loop** (regression
suites, canaries, process checks); **memory operations** (what to store,
forget and invalidate); **security** (every retrieved document and tool
output is untrusted; prompt injection is an infrastructure problem); and
**cost controls** (budgets, routing, caching, spend caps, since a retrying
agent can burn a month's budget in an afternoon).

### 8.7 Evaluation & benchmarks also evolved

- Agentic evaluation moved to interactive, long-horizon, process-level
  assessment (e.g., Terminal-Bench, Mini-Frontier-Lab, FantasticML).
- Reasoning benchmarks split into knowledge (HLE-Diamond), scientific
  reasoning (CritPt v2), coding/terminal, and cost-efficiency axes
  (Artificial Analysis Intelligence Index v5.0.2).

Evaluation followed the capability. When models answered single questions,
multiple-choice suites were adequate. When models acted over time, a final
answer was no longer enough: two agents can reach the same result with one
careful trace and one that stumbled through twelve wrong tool calls, and only
one is safe to deploy. That motivates **interactive, long-horizon,
process-level** assessment.

**The three named agentic benchmarks.** **Terminal-Bench** puts an agent in a
real command-line environment with a task to complete, so success depends on
tool use, error recovery and persistence rather than recall.
**Mini-Frontier-Lab** and **FantasticML** evaluate research-style work —
forming hypotheses, designing and running steps, interpreting outcomes — with
FantasticML also serving as a progress check on scientific discovery (Section
13 notes strong progress but headroom on 37 of 48 tasks). Section 3 covers
benchmark maturity in more depth; the point here is that these measure the
system, not the checkpoint.

**The reasoning axis split.** The 2026 landscape separated into distinct
questions, because a single composite score increasingly hid more than it
revealed:

| Axis | Example | What it probes |
|---|---|---|
| Knowledge | HLE-Diamond | Hard questions at the edge of human expertise |
| Scientific reasoning | CritPt v2 | Hypothesis generation and experiment design |
| Coding / terminal | Terminal-Bench and coding/terminal suites | Tool use, debugging, long-horizon execution |
| Cost-efficiency | Artificial Analysis Intelligence Index v5.0.2 | Capability relative to price and tokens |

The cost-efficiency axis is the genuinely new one. Once open models like
DeepSeek V4.1-Flash reached roughly $0.86 per task against several dollars
for closed peers (Section 14), a benchmark that ignored price answered the
wrong question. Section 1 reports that launches were judged on cost-per-task
and agentic reliability as much as headline scores.

**Standing caveats.** Vendor-reported results were not independently
reproduced at launch (Section 1). Agentic runs are stochastic, so small score
differences are often noise. Benchmark success is not deployment success:
Section 13's warning that benchmark success != genuine discovery applies
equally to agents that pass terminal tasks without generalizing beyond them.
Cost, latency and reliability variance rarely appear in headline tables but
dominate production decisions.

### 8.8 Summary takeaway for 2026

- The year's defining trend was not just better models, but the assembly
  of **intelligent systems**: models + agents + tools + memory +
  protocols (MCP/A2A) + retrieval (agentic RAG) + multimodal + physical
  coupling, wrapped in governance and observability.

The caveat that keeps this honest is that assembly multiplies both capability
and failure surface. Every added layer — a tool, a memory, a delegated agent,
a device driver — is another place the system can be wrong, and the
reliability challenges in 8.1 are systemic because they live at those joins.
The 2026 frontier was "Reason + Act + Collaborate + Interact with the
physical world," but the phrase that best describes what shipped is "assemble
carefully, observe everything, and keep a human within reach." The next
year's test is whether those assemblies become trustworthy enough to run
unattended outside the narrow domains where verification is cheap.

<a id="s9"></a>
## 9. Safety, alignment & incidents

2026 was less a year of alignment breakthroughs than operational
discipline: labs focused on who could use a model, under what terms,
and when weights would ship. At the release layer, cyber capability
became a first-class gate and licences became permission systems; at
the training layer, Constitutional AI, RLAIF and safety-focused
post-training became standard; at the evaluation layer, controlled
studies exposed stubborn failures while agent security and oversight
gaps remained open. The year's key events were release decisions and
controlled evaluations, not one named catastrophic incident; absence
of reporting is not proof of absence.

### 9.1 Cyber capability became a first-class release gate

- **Why cyber led.** Cyber is measurable and dual-use: the same
  ability that helps defenders helps attackers, and tests can probe
  exploit construction directly. Release became a gating decision.
- **Three levers.** Gating covered *who* gets access (vetted partner
  or verification tiers), *what terms* apply (licence clauses) and
  *when* weights ship (delays pending safety review).

| Release | Gate | Reported rationale |
|---|---|---|
| **Gemini Titanium** | Vetted partner tier (Fairwind Beacon); cyber-only | Dual-use cyber capability |
| **GLM-5.3** | Security-review licence clause | Misuse controls on open weights |
| **MiniMax-M4** | Cyber restricted; weights delayed | Safety review |

- **Titanium.** A cyber-only frontier model, not a mainstream Gemini
  model; only the vetted partner tier reported as Fairwind Beacon
  could use it (Sec. 4, Sec. 23.3). Vendor claims were not
  independently reproduced.
- **GLM-5.3.** 744B/40B; weights delayed from August to October; a
  custom MIT-like licence with a security-review clause; top open
  model on Epoch's cyber index in October (Sec. 6, Sec. 23.18).
- **MiniMax-M4.** Launched proprietary Dec 4 (2.74T total / 66B
  active); cyber abilities restricted; weights delayed for safety
  review. API-first release had begun with M2.7 (Mar) and M3 (June),
  delaying flagships by roughly 10 days to 3.5 weeks when they shipped
  (Sec. 1, Sec. 6).
- **Context.** Anthropic split one model into Fable 5.2 (general,
  cyber/bio safeguards) and Mythos 5.2 (Nov 9), only for organisations
  verified through its Cyber and Life Sciences programmes; Microsoft's
  MAI Cyber 2 Flash was another specialist (Sec. 23.2, Sec. 23.6).
- **Monitoring.** Staged access let labs observe misuse, rate-limit
  queries and revoke partners, but limited external red-teaming; it
  reduced blast radius, not proved alignment.

### 9.2 Misuse policies moved from unconditional to conditional release

- **DeepSeek's risk-policy summary (Dec 3)** states it may withhold
  weights for models at the global frontier in a risk area — a shift
  from unconditional open release. Released V4.1-Flash checkpoints
  stayed MIT, but that was not a guarantee for the next release
  (Sec. 6, Sec. 23.15).
- **Risk-tiered policy spread.** China's labs used risk-tiered
  weight-release policies and stricter licences: the GLM-5.3 License,
  the MiniMax Community License and commercial agreements for Step 5.
  Kimi K3.1 Pro restricted commercial use and required a separate deal
  above $20M hosted revenue (Sec. 5, Sec. 10).
- **Not one-way.** Tightening was concentrated in flagship tiers;
  Qwen4-35B-A3B (Apache 2.0), GLM-5.3-Flash (MIT), Step 3.7 Flash
  (Apache 2.0) and DeepSeek (MIT) stayed permissive (Sec. 6).
- **Legal backdrop.** Two US federal bills in Dec 2026 targeted
  open-weight models — "the biggest anti-open-source wave in years"
  per Nathan Lambert. China used risk-tiered release and licences, the
  EU AI Act continued phased rollout, and export/compute controls
  shaped who could scale (Sec. 10).
- **Licences are legal, not technical.** They can shift liability and
  condition hosted use, but cannot stop a recipient from using
  downloaded weights or stripping safety behaviour.

### 9.3 The alignment stack matured — without becoming a guarantee

- **Standard, not novel.** Constitutional AI, RLAIF and safety-focused
  post-training are standard, and capability-gated access is common
  for dual-use models (Sec. 7.5). Labs paired repeatable stages with
  model cards and documented limits.
- **Anthropic's pipeline.** Constitutional AI, automated behavioural
  audits and pre-release testing by external evaluators including
  Frontier Design and METR, alongside Dario Amodei's "pacing the
  frontier" agenda (Sec. 23.2).
- **Constitutional AI.** The model generates, critiques against written
  principles, rewrites and trains on the revision. It scales, but a
  constitution is only as good as its principles and the model's
  interpretation of them (Sec. 7.5.3).
- **RLAIF.** A strong model judges outputs against a rubric, replacing
  some human labels. It is cheaper but inherits judge bias and can
  loop when judge and policy share blind spots; pipelines mixed human
  and AI feedback (Sec. 7.5.2).
- **Trade-offs remain.** Over-refusal is unhelpful; over-compliance is
  unsafe. Later training can partly undo safety tuning, and open
  weights let third parties remove refusal behaviour (Sec. 7.5.9).
  Results stayed vendor-reported by default (Sec. 4).

### 9.4 Alignment failures under study: overconfident persistence

- **Science-reasoning tests.** The NeurIPS 2026 "fake universe" tests
  (Dec 10–16), sourced to the Simons Foundation, placed models in
  simulated scientific worlds to propose hypotheses, design
  experiments and revise theories. Models showed **confirmation bias:
  they persisted with wrong assumptions**, testing within an early
  frame rather than pivoting (Sec. 3, Sec. 13). Simulated worlds had
  unambiguous ground truth.
- **Mini-Frontier-Lab.** In the Dec 6 benchmark (arXiv:2612.17333,
  Meta FAIR / Stanford / UC Berkeley / Princeton / UW), the best
  agent — Fable 5.2 in Claude Code — reached the human-expert bar in
  only **3.4% of trials**, and agents **repeated their first approach
  roughly 5× more often than they pivoted** (Sec. 2, Sec. 7.6). That
  is a trial-level rate, not a task pass rate; harness and effort
  settings matter.
- **The mechanism.** An early hypothesis becomes the working frame;
  tool calls test variations inside it. Repetition carries no
  immediate penalty, and without an oracle or a prompt to reconsider,
  persistence resembles progress.
- **Not deceptive alignment.** Confirmation bias is an honest reasoning
  failure, not concealment of capability or intent. The 2026 failure
  mode was overconfident persistence, not stealthy self-exfiltration.
  But the same long-horizon harnesses underpin RSI risk models, so
  monitoring was judged warranted.
- **RSI stayed far off.** FantasticML beat human SOTA on 45 of 48
  tasks but flagged headroom on 37 of 48 on depth; the year supported
  tool-amplified productivity, not autonomous self-improvement
  (Sec. 2, Sec. 7.6).

### 9.5 Incidents, agent security and the operational record

- **The incident record.** The sources tracked here contain no single
  named, widely reported catastrophic frontier-model incident. The
  signals were pre-emptive gates, delayed weights, restricted cyber
  abilities and controlled evaluations — coverage, not a clean bill of
  health. Prompt-injection and rogue-action incidents on browser/shell
  agents were flagged as a 2027 watch item (Sec. 4, Sec. 25.3).
- **Agent security is the main failure class.** With browsers, shells,
  email and payment access, the threat model moved from bad outputs to
  bad actions; hidden instructions in retrieved documents or tool
  output can hijack an agent (Sec. 8.1). A 2026 survey catalogued
  **13 open challenges** across long-horizon reliability, adversarial
  robustness, continual learning, cross-modal coherence and governance.
- **Prompt injection is infrastructure.** Every retrieved document and
  tool output is untrusted; permissions must be scoped and approval
  gates must cover irreversible actions. Isolation (sandboxes, quotas,
  timeouts), observability with replay and evaluation in the loop are
  baseline controls (Sec. 8.6).
- **Larger action surfaces.** GPT-6.3 Astra offered persistent mode for
  up to 24 hours; Fable 5.2 could orchestrate hundreds to 1,000+
  subagents over multi-day runs (Sec. 23.1, Sec. 23.2). Each adds
  places for injection, unauthorised action or silent failure.
- **What would count as an incident.** A named prompt-injection,
  data-theft or rogue-action failure on an agent with real credentials
  would force liability questions onto users, harnesses and vendors.
  As of Dec 17, the record shows warnings, not a resolved case
  (Sec. 25.3).

### 9.6 Open gaps: what remains unresolved

| Gap | 2026 state | Why it matters |
|---|---|---|
| **Deceptive alignment** | Open; no proven 2026 frontier case in sources tracked. Evaluations remain behavioural. | Gating and monitoring do not prove honesty. |
| **Sandbox escape** | Open; sandboxes, quotas and approval gates are mitigations, not guarantees. | Persistent agents and subagents widen the window; escape makes error into real-world action. |
| **Model welfare** | Unresolved; no agreed measurement or policy standard. | Affects training, deployment and how labs treat model reports. |
| **Multi-agent security** | Open; MCP and A2A standardise interfaces, not trustworthy decisions. | Needs bounded authority, provenance, failure detection and safe recovery (Sec. 8.2). |
| **Supervision of self-improving agents** | Open; evidence stayed far from the human-expert bar, but harnesses match RSI assumptions. | Ensuring agents that can self-improve remain supervised is unresolved; oversight and pacing arguments change if they reliably do frontier research. |

- **Why the gaps persist.** They are systemic, not
  checkpoint-specific: a better model does not retire prompt injection,
  delegated-authority ambiguity or the evidential problem of proving
  an inner goal. Alignment is mature but unfinished (Sec. 7.5.9).

### 9.7 Implications and caveats

- **Access became a differentiator.** Gating Titanium, split-releasing
  Mythos and delaying MiniMax weights turned frontier access into a
  competitive moat and a benchmark-equity problem (Sec. 1, Sec. 3).
- **Gating is not a safety guarantee.** It limits blast radius and
  enables monitoring but does not demonstrate alignment; vendor claims
  remain unverified (Sec. 4).
- **Transparency trade-off.** Gated APIs are harder to red-team; open
  weights are easier to test but harder to recall. Licences condition
  use on paper; open weights diffuse beyond reach (Sec. 10, Sec. 25.3).
- **Claims and cutoffs.** Safety claims and incident descriptions come
  from public reporting and vendor announcements, not independent
  reproduction. Cutoff: Dec 17, 2026. Watch a named agent-security
  incident, whether delayed weights and verification spread, and
  whether oversight gets real measurement.

<a id="s10"></a>
## 10. Regulation & policy

2026 moved AI policy from principles to paperwork. Washington weighed two open-weight bills amid a state patchwork; the EU began GPAI enforcement but delayed high-risk duties; China layered filing and labelling over private lab licences; export controls shaped compute access. Copyright litigation and licensing set the boundaries. Dates moved, and several loud instruments were still proposals at the Dec 17 cutoff.

### 10.1 US: two open-weight bills, a voluntary EO and a state patchwork

The US had no federal AI statute. Two December proposals targeted open-weight models; **Nathan Lambert** (Interconnects, Dec 14) called them the **biggest anti-open-source regulatory wave in years**.

| Instrument | Status | What it would do |
|---|---|---|
| **SAFE AI Act** (draft, Dec 2) | Draft; introduction expected Jan 2027 | CAISI safety regime: frameworks, pre-release evaluation, incident reporting and foreseeable-harm liability. Reported triggers: 10^26 FLOPs, $100M or capability. Would block unsafe open-weight releases and make developers liable for fine-tunes. |
| **TRACE Act** (H.R. 11301, Dec 9) | Introduced (Gottheimer, Moolenaar); not passed | KYC for models, agents and tools from foreign entities of concern: platforms record downloader identity/affiliation; uploaders provide ID, corporate documents and beneficial owners. Penalties: up to $50,000 per platform violation, $10,000 for false data. |

- **Why open weights are the target.** Lambert said SAFE pushes fine-tune liability to developers and TRACE requires customer checks; open weights cannot be recalled, so SAFE adds pre-release review and download blocking, while TRACE checks users on Hugging Face, GitHub, Ollama and Kaggle.
- **Executive action and states.** EO 14409 (June 2) is a voluntary 30-day pre-release cyber review. Trackers counted 131 enacted state AI laws. California SB 53 (Jan 1) requires large developers (>10^26 FLOPs, >$500M revenue) to publish frameworks and report critical incidents in 15 days. Texas TRAIGA is intent-based; New York's RAISE Act and Illinois SB 315 start Jan 1, 2027.

### 10.2 EU: enforcement begins, high-risk duties slip

2026 brought GPAI enforcement under the AI Act but delayed high-risk duties; the **Digital Omnibus on AI** (Regulation (EU) 2026/1744) postponed them pending standards and conformity-assessment capacity.

| Date | Milestone |
|---|---|
| 2024–Aug 2025 | Act in force; prohibitions/AI literacy; GPAI duties (Aug 2, 2025). |
| Aug 2, 2026 | Most rules/enforcement; Article 50 applies. |
| Dec 2, 2026 | Marking transition ends; deepfake/CSAM bans apply. |
| Aug 2, 2027 | Pre-Aug 2025 GPAI models must comply; sandboxes due. |
| Dec 2, 2027 | High-risk Annex III duties (delayed from Aug 2026). |

- **GPAI duties and open-source carve-out.** Providers need documentation, downstream information, a TDM-respecting copyright policy and a training-content summary. Systemic-risk models (>10^25 FLOPs) must notify the Commission, run adversarial evaluations and secure the model. Free-and-open-source models skip documentation and representative duties, but not copyright or training summaries; systemic-risk models get no exemption. Commercial caps or paid hosted tiers may count as monetisation (Sec. 4, Sec. 6).
- **Enforcement and the Code.** GPAI fines reach €15M or 3% of global turnover (higher for prohibited practices). First RFIs went out in late August 2026, then a second set on training summaries and copyright (reported); no fine by Dec 15. The GPAI Code had 22 full signatories, including OpenAI, Anthropic, Google and Mistral; Meta refused and no major Chinese lab signed.
- **Structure of the GPAI Code of Practice (published Jul 10, 2025).** The voluntary Code breaks compliance into three chapters: (1) **Transparency** (model cards, technical documentation, and downstream deployer summaries under Art. 53); (2) **Copyright** (policies respecting machine-readable rights reservations under DSM Directive Art. 4(3) and training-data summaries); and (3) **Safety and Security** (mandatory capability evals, adversarial red-teaming, weight security, and incident reporting for systemic-risk models presumed above $10^{25}$ FLOPs).

### 10.3 China: filing, labelling and private licences

China had no comprehensive AI statute; a general law remained on the preparatory agenda. Layered measures regulated services, content and companion AI, while labs used licences to govern weights.

| Instrument | In force | Core requirement |
|---|---|---|
| Deep Synthesis Provisions | Jan 10, 2023 | Labels, no tampering; security assessment for biometric editing; filing. |
| GenAI Interim Measures | Aug 15, 2023 | Lawful data/model sources, IP and personal-data compliance, content moderation, security assessment and filing. |
| Labelling Measures + GB 45438-2025 | Sep 1, 2025 | Explicit labels, implicit metadata; platforms verify and restrict unlabelled content. |
| Anthropomorphic Interactive AI Measures (Order 21) | Jul 15, 2026 | Companion/emotional AI: disclosure, self-harm safeguards; ban virtual relative/partner services for minors; minor mode; 2-hour reminders; security assessment at ≥1M registered/≥100k MAU; filing. |

- **Filing is the release gate.** Public genAI services need algorithm filing (2–3 months, reported) and LLM security assessment/filing (6–8 months); API calls to a filed model need lighter registration; self-deploying weights or fine-tuning needs full filing. A tracker counted 1,112 filed services and 731 registered applications.
- **Labs self-regulate.** Risk-tiered release policies and stricter licences — the **GLM-5.3 License** (security-review clause), **MiniMax Community License** and **commercial agreements for Step 5** — govern who may host, fine-tune or resell weights. Kimi and DeepSeek added revenue and risk-based limits (Sec. 4, Sec. 6, Sec. 9).

### 10.4 Export controls and compute governance

- **US controls moved to compute access.** BIS rescinded the January 2025 AI Diffusion Rule in November 2026 and issued the Remote Access Rule (effective Nov 19): licences for remote access from data centres supplying >12M TPP to Country Group D:5/Macau entities, and advanced-chip licences for Singapore, Malaysia, Thailand, Indonesia and Brazil.
- **China's answer was domestic silicon.** Controls accelerated adoption of and co-design with Huawei Ascend, Cambricon and others; Z.ai reported GLM-Image trained entirely on Ascend (Jan 2026), DeepSeek ran V4.1-Flash inference on Ascend 950DT (reported), and LongCat-2.5 used native W4A4 INT4 on Chinese chips (Sec. 11). Caveat: frontier pre-training still leaned on Nvidia GPUs; supply, yield and CUDA gaps remained.
- **Compute became a legal threshold.** EU 10^25-FLOP, US 10^26, SAFE's 10^26/$100M/capability and BIS's 12M-TPP thresholds shaped who could scale training and which chips gained adoption, making training-run accounting a compliance duty. Controls did not stop Chinese open-weight volume, but pushed inference onto domestic chips and flagships to API-first release (Sec. 5, Sec. 6).

### 10.5 Copyright and data

Training-data litigation and licensing set boundaries case by case, not by statute.

- **US fair use is fact-specific.** Bartz v Anthropic held training on books fair use but pirating copies unlawful; the $1.5B settlement was finally approved July 20, 2026. NYT v OpenAI/Microsoft remained unresolved through December.
- **Europe and the UK.** GEMA v OpenAI held memorisation/regurgitation infringed copyright and limited the TDM exception to analysis; appeal pending. UK Getty v Stability did not decide training because it happened outside the UK (Sec. 7.2.6).
- **Licensing grew, opaquely.** A tracker counted 88 AI data deals (Oct 2022–Nov 14, 2026): 68 undisclosed prices, 45 news and 12 music, 25 announced in 2026. Deals mix training, display and API access, overstating training licences. Examples: OpenAI–Folha and OpenAI–Le Figaro; buyers demand training-data summaries, indemnities and jurisdiction-specific terms (Sec. 5, Sec. 14).

### 10.6 Labelling, provenance and agent-facing rules

- **EU Article 50.** From Aug 2, 2026, AI systems must disclose they are AI unless obvious; generative providers must machine-mark synthetic audio/image/video/text, and deployers must disclose deepfakes and AI-generated public-interest text. Pre-existing systems had until Dec 2, 2026.
- **China, India, Korea.** China requires labels, implicit metadata and no tampering. India's IT Rules amendment requires intermediaries to block unlawful synthetic content, label permitted media and embed provenance. South Korea's AI Basic Act requires AI notice and output/deepfake labelling, with a one-year grace period before fines. Labels can be stripped and AI-text detection is unreliable; C2PA and SynthID are technical layers, not legal substitutes (Sec. 23.3).

### 10.7 UK, Korea, India and other jurisdictions

- **UK, Singapore, Japan.** The UK has no horizontal AI Act; its March 18, 2026 copyright report rejected a broad TDM exception with opt-out after 11,520 responses. Singapore relies on voluntary frameworks (including agentic-AI guidance); Japan's 2025 AI Promotion Act is soft-law and promotion-oriented.
- **Korea, India, Brazil.** Korea's AI Basic Act covers high-impact AI and transparency; India's IT Rules amendment covers synthetic-media labels and provenance, with no omnibus AI statute; Brazil's Chamber fast-tracked PL 2338/2023 — not law, risk-based, with rights, copyright payment and fines up to 2% of global revenue.

### 10.8 Industry reaction and implications

- **Labs hedged.** OpenAI and Anthropic signed the EU GPAI Code and endorsed state frontier-safety bills; Meta refused the EU code and no major Chinese lab signed. Open-weight advocates called SAFE/TRACE liability without control and KYC without security.
- **Compliance became a moat.** Safety frameworks, incident reports, data summaries, copyright policies and labelling add fixed costs large labs absorb more easily. China's 6–8 month filing and EU documentation are hard on startups; the EU open-source exemption helps only if the licence is genuinely free and non-monetised (Sec. 4, Sec. 5).
- **Agents and open weights are the fault lines.** Labelling and companion rules run ahead of agent law; no statute allocates responsibility among user, harness and vendor for a rogue agent (Sec. 9). The US bills target open weights, the EU conditions its exemption on licence terms, Chinese labs impose security-review licences; yet permissive small models and DeepSeek's MIT releases kept the open ecosystem alive (Sec. 5, Sec. 6).

### 10.9 Caveats

- **Proposals are not law.** SAFE AI was a Dec 2 draft slated for January 2027; TRACE was introduced Dec 9 but not passed; EO 14409 is voluntary. Dates move: Colorado's stay; the EU high-risk delay.
- **Enforcement is thin.** No AI Act fine had been published by Dec 15, 2026; RFIs are investigative steps, not findings. The 2027 test is whether fines and injunctions materialise (Sec. 25.3).
- **Copyright, labelling and jurisdiction.** US fair use is fact-specific; settlements create no precedent; GEMA is under appeal; TDM opt-outs vary; labels can be stripped (Sec. 7.2.6). Divergence — EU enforcement, US state patchwork, Chinese filing plus private licences — is the main 2027 compliance risk (Sec. 19, Sec. 25.3).

<a id="s11"></a>
## 11. Hardware, compute & energy

The 2026 capability story was an infrastructure story. Cheap inference raised usage, agents multiplied tokens, and training kept consuming leading-edge accelerators. Wafers, HBM, datacenter shells, grid connections, water and permits each gated part of the buildout; efficiency and scarcity shaped each other (Sec. 5, Sec. 14).

### 11.1 Inference cost fell sharply

- **The anchor.** DeepSeek V4.1-Flash reached ~**$0.86 per Intelligence Index task**, the cheapest in its band and about a quarter of **$3–4 peers**, while scoring near the top open models (Sec. 3, Sec. 5, Sec. 14). It is MIT-licensed and a ~550B MoE, so this was a self-hostable alternative, not only an API promotion.
- **The levers.** Sparse MoE, 4-bit/FP8 serving, cheaper attention and KV-cache management, batching and caching, and memory bandwidth compounded into a curve that fell faster than list prices.
- **Price is not the bill.** Fully loaded cost counts input, output, cached and reasoning tokens, tool calls and retries. GPT-6.3 Astra listed $8 input / $0.40 cached / $40 output per Mtok with `low`–`max` effort (Sec. 3, Sec. 23.1). Buyers compared cost-per-task, not tokens (Sec. 5, Sec. 14).
- **Caveat.** $0.86 is a point estimate on one index at one effort setting, vendor-reported and not independently reproduced at launch; it is not a universal price for "intelligence" (Sec. 1, Sec. 3).

### 11.2 MoE, quantisation and long-context recipes

- **The original point.** MoE plus quantisation plus long-context optimisation — **W4A4 on Chinese chips, SPD/SSD KV-cache offload, linear-plus-sparse attention** — cut VRAM and latency. **Qwen4-35B-A3B runs in ~24GB**, putting a capable multimodal model on prosumer hardware.
- **Sparse is the default shape.** DeepSeek V4.1-Flash is ~550B total; Qwen4-35B-A3B 35B / ~3B active; Kimi K3.1 Pro 2.8T / 104B; LongCat-2.5 1.6T / ~48B; Nemotron 3 Ultra 550B / 55B; GLM-5.3 744B / 40B. Active parameters drive compute, but total parameters drive memory.
- **Quantisation is a serving format.** FP8 builds and GGUF derivatives shipped alongside flagships; Tencent Hy4 was ~462GB at 4-bit; LongCat-2.5 used **native W4A4 INT4** on Chinese chips (Sec. 5, Sec. 6). Low bits cut capacity and bandwidth needs, but quality, kernels and calibration matter.
- **Long context and architecture.** SPD/SSD offload moves KV cache from HBM toward host memory/SSD, trading latency for capacity; linear-plus-sparse attention and 1M contexts (Qwen4-35B-A3B, Ling-3.2-flash) raise that pressure. Hybrid Mamba (Nemotron 3 Ultra) and looped designs (Inkling-2-Mini, 26.4B / 3.4B) cut sequence or depth cost (Sec. 7.3); quantisation can hurt agentic reliability.

| Model | Shape | Footprint / signal |
|---|---|---|
| DeepSeek V4.1-Flash | ~550B MoE | ~$0.86/task; MIT |
| Qwen4-35B-A3B | 35B / ~3B active | ~24GB; native 1M context |
| LongCat-2.5 | 1.6T / ~48B | Native W4A4 INT4 on Chinese chips |
| Tencent Hy4 | large MoE | ~462GB at 4-bit |
| Inkling-2-Mini | 26.4B / 3.4B looped | Laptop-class architecture efficiency |
| Nemotron 3 Ultra | 550B / 55B hybrid | Weights + data + recipes |

### 11.3 Accelerators and supply: GPUs, ASICs and the memory wall

- **The benchmark unit.** **8x H100/H200 nodes became the unit of frontier-agent benchmarks** (Sec. 5): a convention, not a standard. It flattens H100/H200 HBM, interconnect, batch and utilisation, and is a reproducibility floor, not a production plan.
- **Nvidia set the tempo.** Blackwell Ultra shipped into 2026 while Rubin ramped in H2 (vendor roadmap, reported), both reliant on TSMC leading-edge logic, CoWoS packaging and HBM; Nvidia's GPU, networking and CUDA breadth kept it the default.
- **ASICs took stable workloads.** Google TPU, AWS Trainium, Meta MTIA and Broadcom/Marvell designs targeted inference and internal training; AMD MI was the merchant alternative. ASICs trade flexibility for efficiency: training still rewards GPUs, high-volume inference rewards specialists. Independent share data remained scarce.
- **Supply was tighter than the GPU.** Memory was estimated at ~30% of hyperscaler AI spend in 2026, up from ~8% in 2023–24, HBM suppliers were reported sold out for 2026, and DRAM spot prices rose roughly 8x since early 2025 (SemiAnalysis and Apollo estimates). AI was estimated at ~60% of N3 output in 2026, with utilisation above 100% in H2 (SemiAnalysis estimate). Estimates, but reports agreed on direction.
- **Implication.** Rental stayed expensive at the margin; memory and packaging became board-level constraints. "Effective compute" — delivered tokens or training throughput per dollar — mattered more than nameplate peak.

### 11.4 Datacenter buildout: capex, power, grid and water

JPMorgan estimated 2026 AI capex at ~$900B (revised from ~$736B) and ~$5.5T cumulative by 2030; Barclays put six hyperscalers at ~$767B in 2026 and over $1.3T in 2027 (reported Dec 14). Estimates, but visible in guidance, leases and debt issuance. Datacenter buildout and energy/water use remained a major constraint and policy topic (Sec. 14).

- **Power.** JPMorgan estimated US datacenters at 9–17% of electricity demand by 2030, from 3–4% today; Apollo cited 200–300GW of global datacenter demand by 2030. Forecasts, but utilities and equipment makers planned around them.
- **Lead times.** Shells take 18–30 months; grid interconnection queues exceeded five years in some US regions; gas turbines were reported sold out through 2029; transformers, switchgear and skilled labour had multi-year waits.
- **Water and local politics.** Evaporative cooling consumes water; closed-loop cuts on-site use but needs chillers and more power, shifting water to generation. Off-site water can exceed on-site use. Massachusetts communities considered moratoria, Reno planners proposed a 20MW threshold, and California required water-supply assessments (reported 2026).
- **Demand check.** A $45B West Virginia campus reportedly paused in December; an ERCOT survey found two-thirds of surveyed developers lacked an end user. Yet vacancy was ~1% and ~92% of capacity under construction pre-leased (JPMorgan Asset Management estimate): speculative shells may outrun contracted demand.

| Bottleneck | Signal / lead time | What it delays |
|---|---|---|
| Advanced logic + packaging | N3/CoWoS tight; N3 utilisation >100% (est.) | GPU/ASIC shipments |
| HBM/DRAM | Sold out 2026; DRAM spot up ~8x (est.) | Accelerator BOM and server memory |
| Generation + grid | Interconnect >5 years; turbines sold out to 2029 (reported) | Energising campuses |
| Transformers/switchgear | Multi-year equipment lead times | Power delivery |
| Water/permitting | Moratoria, 20MW thresholds, water assessments | Siting and approvals |
| Construction/labour | 18–30 months; skilled-labour shortages | Shells and fit-out |

### 11.5 Chinese domestic silicon and export controls

- **Native INT4 is the signal.** Native INT4 compute on Chinese AI chips is now used in released open models; **Meituan LongCat-2.5** (1.6T / ~48B, MIT) is the clearest example. W4A4 matters because memory bandwidth, not only TOPS, limits inference on export-constrained hardware.
- **The stack broadened.** Huawei Ascend (CANN/MindSpore), Cambricon Siyuan, Alibaba T-Head Zhenwu, Moore Threads, Biren and Iluvatar CoreX participated. Z.ai reported **GLM-Image trained entirely on Ascend** (Jan 2026); DeepSeek reportedly ran **V4.1-Flash inference on Ascend 950DT**; LongCat-2.5 used W4A4 on Chinese chips. A reported Z.ai 1GW all-domestic-chip datacenter plan was intent, not capacity.
- **Co-design, not parity.** Labs rewrote kernels and formed model-chip alliances, creating effective compute despite per-chip gaps. But CUDA, CANN and MUSA are not drop-in; frontier pre-training still leaned on Nvidia GPUs, with supply, yield and software gaps (Sec. 10).
- **Controls targeted compute access.** BIS rescinded the January 2025 AI Diffusion Rule in November 2026 and issued the Remote Access Rule (effective Nov 19): licences for remote access from centres supplying **>12M TPP** to Country Group D:5/Macau, and advanced-chip licences for **Singapore, Malaysia, Thailand, Indonesia and Brazil** (Sec. 10.4).
- **Compute became a legal threshold.** EU 10^25 FLOPs, US 10^26, SAFE AI's reported 10^26/$100M/capability triggers and BIS's 12M-TPP line made training-run accounting a compliance duty (Sec. 10.1, Sec. 10.4). Caveat: domestic-chip tokens/s are vendor-reported and do not prove cluster cost or training parity; controls created path dependence.

### 11.6 On-device and edge inference

- **Laptop class became real.** **Muse Glimmer 30B**, **Qwen4-35B** and **Inkling-2-Mini** (26.4B / 3.4B looped) fit laptops or prosumer desktops at 4-bit; Qwen4-35B-A3B runs in ~24GB, and Muse Spark Open (816B/42B) ran on an Apple M5 Ultra via MLX (Sec. 6, Sec. 17). The laptop-class trio widened local inference.
- **Distribution widened.** Apple Intelligence launched in China with Siri calling Alibaba's Qwen on **Dec 15, 2026** (Sec. 15, Sec. 23.20). Ollama, llama.cpp, MLX, vLLM and SGLang added day-one support; Qwen4-35B-A3B's unsloth GGUF hit **31.9M downloads in 30 days** (Sec. 18, Sec. 22).
- **Trade-offs and limits.** Local inference avoids per-token spend and keeps data on-device, but shifts cost to hardware and administration. Bandwidth, battery, thermals, NPU support and 4-bit quality remain binding; "runs on 24GB" is not frontier reasoning at full context (Sec. 17).

### 11.7 Bottleneck debates and implications

Arguments were less about whether compute matters than about which constraint binds first and who captures the scarcity rent.

| Debate | Evidence | Caveat / 2027 test |
|---|---|---|
| Power is binding | Grid queues >5 years; turbines sold out to 2029; water/local opposition | Chip and memory shortages bit sooner in some markets; watch energisation vs. GPU deliveries |
| Silicon/memory is binding | N3/CoWoS tight; HBM sold out for 2026; memory cost share rising (est.) | Capacity additions, HBM4 yields and efficiency; watch Rubin/Blackwell ramp |
| Efficiency deflates demand | $0.86/task; MoE, quantisation, KV offload; small models closing | Jevons effect: agents raise tokens per task; watch usage vs. cost per task |
| Capex is speculative | Paused projects; ERCOT developers without buyers; debt financing | Pre-leasing and 1% vacancy; watch revenue vs. depreciation |
| Controls keep China behind | Frontier training still Nvidia-dependent; CUDA | Domestic inference stack, W4A4/INT4 co-design; watch training vs. inference share |

- **Scarcity rents moved.** Tight GPUs favoured Nvidia and memory makers; tight power favoured utilities, equipment suppliers and interconnection holders; tight water and permits favoured local politics. Efficiency redistributed demand rather than eliminating it.
- **Capex and TCO.** Fast chip generations shorten asset lives; debt-funded shells can strand if power arrives late. Buyers should count retries, idle rental, power and compliance, not sticker price; mixing Nvidia, ASICs and Chinese silicon cuts vendor risk but raises software complexity (Sec. 3, Sec. 5, Sec. 14).

### 11.8 Caveats

- **Estimates dominate.** Capex, power-demand, memory-spend and utilisation figures are analyst or vendor estimates with different definitions; "sold out" and "lead time" are point-in-time and product-specific.
- **Vendor-reported performance.** Blackwell/Rubin/TPU/MTIA/Ascend claims use vendor-selected workloads and omit networking, utilisation or software overhead; domestic-chip tokens/s claims are hard to verify (Sec. 1, Sec. 10).
- **Benchmark hardware is not production hardware.** "8x H100/H200" flattens H100/H200 memory, interconnect, batch and power; a score is not a capacity plan and does not describe frontier pre-training (Sec. 3, Sec. 5).
- **Boundaries and portability.** Closed-loop cooling can cut on-site water while raising electricity and off-site water; $0.86/task depends on index, effort, harness and rates (Sec. 3, Sec. 14). Policy remained unsettled after the Nov 19 rule (Sec. 10).
- **Watch into 2027:** whether capacity, grid, water or local opposition slows training/inference more than chip supply (Sec. 25.3); HBM4 and packaging yields; datacenter utilisation and debt; independent efficiency checks.

<a id="s12"></a>
## 12. Generative media (image, video, audio, speech)

2026's media story was not "a better image model" but the absorption of media into the model stack: multimodal generation moved from text-only to image, video, audio, and speech, and media understanding became a default input path. Generation, perception and action converged — NVIDIA Cosmos 3 unifies vision reasoning, multimodal generation, and action prediction — bringing cheaper creator iteration, new synthetic training data, and unresolved licensing questions (Sec. 8.4, Sec. 8.5, Sec. 10.6).

### 12.1 From text-only to native multimodal systems

- **The direction of travel.** Frontier multimodal models (Qwen4-35B-A3B image+video, Kimi K3.1 Pro, LongCat-2.5) now accept multiple modalities as input by default, replacing separate per-modality task heads (Sec. 8.4, Sec. 23).
- **How it works.** Encoders project inputs into a shared token space; diffusion/flow heads generate pixels or waveforms; autoregressive models predict media tokens; "native" signals earlier fusion, not quality (Sec. 7.3.8, Sec. 8.4). GPT-6.3 Astra added native audio/video understanding with a `video_read` frame/audio sampler, and Gemini Omni/Audio did likewise (Sec. 23.1, Sec. 23.3).
- **Caveat.** Multimodal systems still hallucinate on charts, small text, medical images and long video, and evaluation rewards fluent description over grounded reference; plumbing improved faster than reliability (Sec. 8.4).

### 12.2 Image: editing, control and typography displaced novelty

- **Google's cadence.** **Nano Banana 2.1** (Oct 6) added 1:4–8:1 wide/panoramic ratios and 4K; **Nano Banana 3** (Dec 8) added object-level editing, layer splitting, layered SVG with editable text, cutouts, colour/font control and style galleries (Sec. 23.3).
- **Other frontier releases.** OpenAI **Images 2.6** (Nov 4), Microsoft **MAI Image 2.7**, xAI **Grok Imagine**, ByteDance's **Seedream** line and Google's **Google Pics** (Sec. 23).
- **Open and specialist work.** **Ideogram 4.6** (custom licence) was a top-trending Hugging Face image repo; **Kandinsky-ImageSR-2.0** (MIT) covered super-resolution; Baidu's **Unlimited-SVG** (MIT) generated vector graphics (Sec. 22, Sec. 23.21).
- **Open image leadership shifted.** Stability released no new open image model after SD 3.5 (Oct 2024); its 2026 repos were hardware ports (AMD NPU, TensorRT), and FLUX and others took the open-image lead as Stability pivoted to enterprise and audio (Sec. 23.11).
- **Quality and licensing.** Control — exact text, editable layers, transparent assets and references — displaced novelty; permissive (MIT) and custom licences coexisted, while frontier image stayed API-only (Sec. 5, Sec. 22).

### 12.3 Video, interactive worlds and simulation

- **Original point.** Video generation and interactive/generated worlds matured enough to be used for simulation and synthetic training data, extending media from content production into robotics and evaluation (Sec. 8.5).
- **Gemini Omni.** Gemini Omni Flash (Aug 27) → Omni 1.1 → **Omni 1.2 Flash** (Nov 5, GA): up to 15 s, conversational editing, 1–10 s first/last-frame interpolation, extension to ~30 s, 6 references, **$12 per 1M video tokens** (vendor-reported; Sec. 23.3).
- **Open and viral video.** **LTX-2.5** (Lightricks, image-to-video, custom licence) was the top video entry, with 15.8K likes and 3.3M 30-day downloads on Hugging Face; Seedance and Seedream filled the hosted side (Sec. 22).
- **World models.** NVIDIA **Cosmos 3** is an open "omnimodel" unifying vision reasoning, multimodal generation and action prediction for robotics, autonomous vehicles, industrial automation and synthetic data (Sec. 8.5, Sec. 23.8).
- **How it works and its boundary.** Video models denoise spatio-temporal latents conditioned on text, first/last frames or references. A world model is a simulator, not an agent: it supports training, planning and evaluation but does not choose goals or notice a wrong prediction without perception and supervision around it (Sec. 8.5).
- **Caveat.** Video understanding degrades with length and timing; synthetic-data loops inherit generator bias (Sec. 8.4).

### 12.4 Speech, ASR and real-time voice

- **Original point.** Audio/speech progressed strongly — e.g., Tencent Hy ASR 3.0 covering 9 major Chinese dialect regions (Dec 14). Dialect coverage was notable rather than routine because audio performance remained uneven across languages and dialects (Sec. 8.4).
- **Google.** Gemini 3.x Audio (Live/Flash TTS), **Gemini 4 Audio / Live / Live Translate** (Dec 2), **Gemini Transcribe 1 + Transcribe Live 1** (Dec 10), **Gemini Live 1 / Live Duplex 1** (Dec 16) (Sec. 23.3).
- **Others.** OpenAI native audio (GPT-6.3 Astra); Microsoft MAI Realtime 1/Transcribe 2; Amazon Nova 2/2.5 Sonic; Mistral **Voxtral 3** and **Voice Agents** (Oct 20); Alibaba **qwen-audio-3.1-understanding**; Tencent **LIVoice-Simul-4B** (Dec 14, real-time audio-to-audio) (Sec. 23).
- **Open releases.** Cohere **cohere-transcribe-2.0** (2.15B, Apache-2.0), Google **magenta-realtime-3** (audio-to-audio, CC-BY-4.0), fishaudio **realtime1-mini-thinker** (36.2B, custom licence) and Shanghai AI Lab's **Sage-Interaction** (9B full-duplex omni, Apache-2.0) (Sec. 22, Sec. 23).
- **How it works and caveats.** ASR pairs an audio encoder with a language model; TTS and speech-to-speech models synthesise waveforms with growing full-duplex turn-taking. whisper.cpp, Voxtral and small Apache/CC-BY models put this on owned hardware, but latency, accents and voice-cloning consent remain limits that open weights make harder to police (Sec. 9, Sec. 10.6, Sec. 23.29).

### 12.5 Music and sound

- **Google Lyria.** Lyria 3 (Mar 25) → Lyria 3.5 (Sep 3) → **Lyria 4** (Dec 15): 48 kHz stereo songs, audio references, stem replacement, lyric rewrite, SynthID + C2PA, shipping via Flow Music, YouTube Dream Track, Gemini app/API and AI Studio (Sec. 23.3).
- **Stable Audio 3** (May 20): Small (568M), Small SFX and Medium (2.3B) open under the Community Licence, Large hosted-only; up to 6 min 20 s, continuation and licensed-data training (Sec. 23.11).
- **ByteDance Seed Audio 1.5** (Nov 30): video-referenced audio up to 6 minutes, multi-track, dubbing in 30+ languages (Sec. 23.22).
- **Open/viral music.** **ACE-Music-V1-Flash** (text-to-audio, custom licence) was #7 in the Dec 16 Hugging Face trending table; magenta-realtime-3 covered real-time audio-to-audio (Sec. 22).
- **How it works and licensing.** Music models generate latent audio via diffusion/flow or autoregressive tokens conditioned on text, melody, audio or video; stems and lyric controls mattered. Stability advertised licensed-data training and Google attached SynthID + C2PA to Lyria 4; music was a major slice of the year's opaque AI data deals — 88 tracked (Oct 2022–Nov 14, 2026), including 45 news and 12 music, 68 prices undisclosed (Sec. 10.6).

### 12.6 Licensing, provenance and product integration

| Modality | 2026 exemplars | Access / licence signal |
|---|---|---|
| Image | Nano Banana 3, Images 2.6, Ideogram 4.6 | Frontier API-only; open work specialist |
| Video | Gemini Omni 1.2 Flash, LTX-2.5, Grok Imagine | Hosted + custom open licence |
| Speech | Hy ASR 3.0, Gemini 4 Audio, cohere-transcribe-2.0 | Mixed: Apache-2.0/CC-BY-4.0 + APIs |
| Music / audio | Lyria 4, Stable Audio 3, Seed Audio 1.5 | Community/custom; provenance tagging |

- **Regulation touched media first.** EU Article 50 (from Aug 2, 2026; marking transition to Dec 2) requires providers to machine-mark synthetic audio, image, video and text, and deployers to disclose deepfakes and AI-generated public-interest text (Sec. 10.6).
- **Provenance is technical, not legal.** C2PA and SynthID are layers, not law; labels can be stripped and AI-text detection is unreliable (Sec. 10.6, Sec. 23.3).
- **Product integration.** Media landed in assistants: ChatGPT Images 2.6 and native audio/video, Gemini app/Flow Music/Translate, Grok Imagine, Doubao/Seedance on Volcano Engine, Tencent Yuanbao/WeChat (Sec. 15, Sec. 23).

### 12.7 Local and creative ecosystems

- **Open studio stacks.** Comfy builds of Ideogram 4.6, the local engine LocalAI (LLMs, image and audio), and `Open-Generative-AI` (400+ models, 14 studios, unrestricted) made local media workflows common (Sec. 18, Sec. 24.6).
- **Voice tooling.** `VoiceStudio` (~129k stars) offered a local ElevenLabs alternative — cloning, dubbing, audiobooks in 646 languages; `GPT-SoVITS` (~65k) cloned from ~1 minute; `chatterbox` (MIT, ~28k), `F5-TTS` (~16k), `fish-speech` (~34k) and `Luna-Translator` (~8.4k, interpreting) rounded out open TTS (Sec. 24.6).
- **Video production became agentic.** `hyperframes` (~105k, HTML/CSS animation to MP4), `OpenMontage` (~89k pipeline), `MoneyPrinterTurbo` (~147k topic-to-short), `video-shotcraft` (Remotion shot recipes) and `rea-video` (~19k, remake plans) show creators orchestrating code, TTS and models rather than prompting one video model (Sec. 24.6).

### 12.8 Implications and caveats

- **Vendor-reported performance.** Clip lengths, dialect coverage and token prices are vendor announcements, not independently reproduced (Sec. 23.29); "$12 per 1M video tokens" is one list price at launch, not the cost of a finished video.
- **Cost comparisons are awkward.** Image has no shared unit; video is priced in tokens; speech in minutes or tokens; music by subscription and rights. Headline prices mislead, and retries and editing dominate real bills (Sec. 14).
- **Synthetic data is not free ground truth.** Generated video and worlds supplied simulation and training data but inherit generator errors and can create feedback loops without independent evaluation (Sec. 8.5, Sec. 9).
- **Rights and consent are unresolved.** Licensed-data training, SynthID/C2PA and EU labelling moved ahead of copyright law; voice cloning and deepfake disclosure remained legal and ethical fault lines (Sec. 7.2.6, Sec. 10.6).

<a id="s13"></a>
## 13. AI for science

2026 turned AI-for-science into a portfolio: mathematics, biology, medicine, chemistry, materials, climate and scientific reasoning, each with its own systems, benchmarks and failure modes. The pattern was **breadth before depth** — models became useful at well-scoped, machine-checkable steps (proposing candidates, formalising a proof, running an assay loop), while genuine discovery, problem selection and knowing when a result is real lagged. Section 8.5 tracks the physical-lab side, Section 2 research agents, and this section the science.

### The domains in 2026 at a glance

| Domain | Representative 2026 work | What improved | Main limit |
|---|---|---|---|
| Mathematics | OpenAI repo claims (Dec); Anthropic Fermat formalisation | Conjecture generation, formal proof | Unverified; peer-review lag |
| Biology & medicine | MedGemma 2, CellGemma (Dec); MedChemBench (Nov 20) | Structure, cell-response, cheminformatics | Wet-lab/clinical validation |
| Chemistry & materials | Self-driving labs; generative inverse design | Closed-loop optimisation | Open-world reliability |
| Scientific reasoning | CritPt v2, HLE-Diamond, fake universes | Hypothesis/experiment design | Synthetic ground truth |

### Mathematics: claims, formalisation and proof culture

- **The repository claim.** OpenAI's public math repository (Dec 2026) added manuscripts claiming Beal's conjecture and a new Fermat proof from an unnamed internal model — a sign of AI-assisted mathematical research (Sec. 23.1). The manuscripts are the claim, not a referee's verdict, and the model behind them was not named.
- **The formalisation claim.** Anthropic reported that Fable 5.2 formalised Fermat's Last Theorem in 30 h, and separately reported designing working electronic devices and progress on black-hole physics (Sec. 23.2). These are vendor-reported demonstrations, not independently reproduced results.
- **Three different achievements.** A *conjecture statement*, a *new proof* and a *formalisation of a known theorem* are different; the headlines blurred them.
- **Methods and caveats.** Gains came from RLVR on proof tasks (Sec. 7.5), long test-time compute and effort dials (Sec. 7.6), proof assistants as verifiers, and harnesses orchestrating hundreds to 1,000+ subagents over multi-day runs (Sec. 23.2). Manuscripts are not peer-reviewed, an unnamed model cannot be probed, and formalising a known theorem says little about choosing an open problem. Treat every 2026 mathematics claim as **unverified until reproduced** (Sec. 1, Sec. 2).

### Scientific reasoning benchmarks: CritPt v2, HLE-Diamond and fake universes

- **CritPt v2** probes hypothesis generation and experiment design rather than recall; **HLE-Diamond** measures knowledge at the edge of human expertise (Sec. 8.7).
- **The "fake universe" tests.** At **NeurIPS 2026 (Dec 10–16)**, science-reasoning tests sourced to the **Simons Foundation** placed models in simulated scientific worlds to propose hypotheses, design experiments and revise theories (Sec. 3, Sec. 9.4). **Claude Fable 5** and **Opus 5.5** solved about **75% of simulated worlds** but struggled with extra dimensions or dark-matter physics (Sec. 3, Sec. 13).
- **What the 75% means.** A simulated universe has a designer and unambiguous ground truth, so success measures experiment design under clean feedback, not choosing real problems or tolerating messy data (Sec. 3). Models also showed **confirmation bias**, persisting with wrong assumptions rather than pivoting — matching Mini-Frontier-Lab agents that repeated their first approach roughly **5× more often than they pivoted** (Sec. 2, Sec. 9.4).

### Biology and medicine

- **MedGemma 2 and CellGemma (Dec 2026).** Google's open-weight medical and biology models continued the Gemma lineage into the science tier (Sec. 23.3, Sec. 22.1). **CellGemma predicts cell responses to drugs**, a perturbation-prediction task between benchmark and wet-lab experiment. **AlphaFold-lineage work** became infrastructure — a starting point for complexes, binding and downstream design — with 2026 adding accumulation rather than a single new capability.
- **Adjacent tools.** OpenAI shipped **MedChemBench** (Nov 20) and **ChatGPT for Clinicians** (Nov 16) (Sec. 23.1); Shanghai AI Lab's **Sage S2.1** (Oct 23) and **S2.1 Flash** (Nov 16) is a 321B scientific multimodal agent reading molecules, crystals and proteins via **Sage SciPerception**, vendor-reported at **90.3 on MLE-bench Lite** (Sec. 23.28). **Sage-Med-Preview** (Nov 27) added a 35B / 3B-active medical MoE.
- **Methods and caveats.** Cell-response models, multimodal scientific perception, virtual screening and structure-based design benefited from multimodal backbones, long context and agent tool loops. Open weights make these models easy to test but easy to misuse; bio-safety gating split Anthropic's Mythos 5.2 to verified life-sciences organisations (Sec. 4). Scores are vendor-reported; none substitutes for prospective wet-lab or clinical validation.

### Chemistry, materials and self-driving laboratories

- **The closed loop.** A self-driving lab proposes an experiment, executes it with robotic liquid handling, measures the result and updates the next hypothesis (Sec. 8.5). The 2026 evidence supports **bounded feasibility**: closed, well-instrumented loops in defined domains work; unattended open-world reliability does not.
- **Methods.** Generative inverse design proposes candidates against a target property; surrogate models replace expensive simulation; robotic synthesis closes the loop; Bayesian and agentic optimisers choose the next experiment. The gain is throughput, not autonomous scientific taste.
- **Device layer and caveats.** Anthropic's **Model Hardware Standard (MHS)**, previewed in **August 2026**, proposes a model-agnostic driver layer through which an agent can discover and operate programmable devices (Sec. 8.5) — both plumbing and a safety boundary, since commands can dispense a reagent or open a valve. A lab can constrain lighting and task scope; a road or home cannot, so calibration, error recovery and safety interlocks remain the gap.

### Climate, earth and physics

- **Climate and earth observation.** Foundation models on weather and earth-observation data matured as forecast surrogates and downscaling tools, valued for speed and cost against numerical models.
- **Physics and caveat.** The year's visible physics claim was Anthropic's reported black-hole-physics progress alongside device design (Sec. 23.2); "fake universe" tests added simulated physics, where extra dimensions and dark matter were where top models struggled (Sec. 3). Simulation rewards fitting a known simulator; it does not show a model can discover new physics.

### Agents, harnesses and the discovery loop

- **Research agents run the loop:** they read the literature, form a hypothesis, write and run code, inspect results and revise inside harnesses such as Claude Code, Codex and Grok Bot (Sec. 2, Sec. 23).
- **What worked.** Agents were strong at well-scoped optimisation, data pipelines, ablation loops and engineer-style iteration where success is machine-checkable (Sec. 2) — why FantasticML beat human SOTA on **45 of 48** tasks.
- **What did not.** Open-ended problem selection, knowing when a result is real rather than an artefact, and sustained multi-day programmes remained weak; FantasticML flagged headroom on **37 of the 48** tasks on depth (Sec. 2, Sec. 13). Mini-Frontier-Lab's best agent, Fable 5.2 in Claude Code, reached the expert bar in only **3.4% of trials** (Sec. 2). Harness and effort settings matter enough that a claim without them is incomplete (Sec. 3).

### What was validated versus what was claimed

| Claim | Source | Status | Why it matters |
|---|---|---|---|
| Beal's conjecture, new Fermat proof | OpenAI math repository, Dec 2026 | Unverified | A manuscript is not a proof |
| Fermat's Last Theorem formalised in 30 h | Anthropic | Vendor-reported | Known theorem; tests proof engineering |
| ~75% of simulated worlds solved | NeurIPS 2026 / Simons Foundation | Reported at workshop | Synthetic; not independently reproduced |
| MedGemma 2 / CellGemma | Google | Open weights; vendor benchmarks | No wet-lab or clinical validation |
| FantasticML 45/48 SOTA | Multi-institution consortium | Peer benchmark preprint | Depth headroom on 37/48 |

### Implications

- **Productivity, not autonomy.** The evidence supports tool-amplified productivity — agents need a human-set goal, a verifiable objective and a harness — not autonomous discovery or recursive self-improvement (Sec. 2, Sec. 7.6).
- **Access widened.** Open-weight science models (MedGemma 2, CellGemma, Sage) lowered the barrier to AI-assisted biology and medicine, while gated life-sciences releases showed the dual-use tension (Sec. 4).
- **Evaluation is the bottleneck.** Benchmark success is not discovery; the 2027 prediction is independent, contamination-checked evaluation as a service — "auditing-as-a-service" (Sec. 3, Sec. 25.3).

### Caveats

- **Benchmark success != genuine discovery.** A high score on a simulated world or scoped benchmark is not a scientific result.
- **Depth lags breadth.** FantasticML showed strong progress but headroom on **37/48** tasks; breadth can mask shallow understanding (Sec. 2).
- **Vendor-reported and slow to check.** Mathematics, biology and device claims were self-reported and not independently reproduced at launch (Sec. 1, Sec. 23); benchmarks age into training corpora, simulated universes have a designer, and claims arrived faster than journals or trials could check them.

<a id="s14"></a>
## 14. Economics & market

2026's economics were **cheap tokens, expensive capacity**: cost-per-task fell while datacenter, memory and power commitments rose faster than revenue, shifting the question from "which model is best?" to "which is best per dollar — paid for by whom?" (Sec. 3, Sec. 5, Sec. 11). Figures are analyst, vendor, press or filing-based.

### 14.1 Price competition and the cost-per-task turn
- **Price competition**: open models dramatically lowered cost-per-task (DeepSeek ~$0.86 vs $3-4 for some peers), pressuring closed-API pricing.
- **The anchor.** DeepSeek V4.1-Flash reached ~$0.86 per Artificial Analysis Intelligence Index task — about a quarter of peers at $3-4 — while ranking near the top open models; MIT licensing and a ~550B MoE made it self-hostable (Sec. 1, Sec. 3, Sec. 11).
- **The levers.** Sparse MoE, FP8/4-bit serving, attention/KV-cache savings, batching, caching and effort settings cut cost faster than list prices (Sec. 5, Sec. 11).
- **Closed APIs still priced at the frontier** (vendor list, per Mtok): GPT-6.3 Astra $8/$40 ($0.40 cached, `low`–`max` effort), Fable 5.2 $8/$40, Opus 5.5 $4/$20 (~40% below Opus 5), Sonnet 5.5 $2/$10, Haiku 5.5 from $0.10/$0.50, Hy4 $0.834/$2.501 (permissive ~770B; US-only inference at 1.1×).
- **Price is not the bill.** Fully loaded cost includes cached and reasoning tokens, tools, retries and harness compute; $0.86 is one index/effort/harness point, vendor-reported and not reproduced at launch (Sec. 3, Sec. 11).

### 14.2 Adoption: from pilots to production budgets
- **Adoption**: "agentic" systems moved from prototypes to production pilots; enterprises focused on governance, cost controls, and tool integration.
- **Agents multiplied the denominator.** Longer runs and tool calls raised tokens per task even as unit prices fell. OpenAI's CFO said ~90% of its 1.2B weekly active users did not pay (reported); Menlo's survey put Anthropic at 55% and OpenAI at 31% of enterprise spend. Anthropic's filing reportedly showed 79% usage, 21% subscription revenue.
- **Procurement tightened.** Governance, data residency, indemnities, licence review and evaluation became purchase gates, alongside demands for cost-per-task evidence (Sec. 3, Sec. 10).

### 14.3 Investment, revenue and valuations
- **Investment**: massive datacenter/GPU capex and lab valuations continued; a "scaling vs efficiency" debate intensified.
- **Valuations bifurcated.** OpenAI was reportedly raising up to $20B at $1.25T (down from $1.4T), only $11B closed by early November. Anthropic listed Nov 19 at $83, closed its first session at $97.17 and traded near $116 by Dec 10 — above $1T, with reports ranging ~$1.3–1.5T on shares outstanding to ~$1.75–2.1T fully diluted (reported).
- **Revenue grew, but plans slipped.** OpenAI's annualised revenue reached ~$50B by late November, reportedly flat for two months and ~20% below internal targets; Anthropic reported $33.2B for the first nine months (about 13× a year earlier) and $17.0B in Q3. Its Q3 net loss was $23.3B (mostly a $21.9B non-cash charge), with an adjusted operating margin near +15% against a small GAAP operating loss (reported; definitions differ). Efficiency vs scaling ran through every number (Sec. 5, Sec. 11).

### 14.4 Compute deals: commitments, guarantees and circularity
- **Capex estimates kept rising.** JPMorgan estimated 2026 AI capex at ~$900B and ~$5.5T cumulative by 2030; Barclays put six hyperscalers at ~$767B in 2026 and >$1.3T in 2027 (reported Dec 14; estimates).
- **Labs signed multi-year take-or-pay commitments:**

| Buyer | Counterparty / capacity | Stated value | Terms (reported) |
|---|---|---|---|
| OpenAI | Oracle (Stargate) | >$300B, ~5 years, 4.5 GW | Filings omit buyer |
| Anthropic | Google Cloud TPU | at least $121.3B | Take-or-pay; non-cancelable except breach |
| Anthropic | SpaceX/xAI Colossus | up to $120.5B | ~$3.1B/month at full delivery |
| Anthropic | Amazon AWS | at least $110B, up to 5 GW | Trainium; 10-year term |

- **The balance sheet became contractual.** Anthropic's filing reportedly showed ~$900.9B committed spend, ~$70.7B due within 12 months and ~$186B conditional, plus ~$150–175B unfixed (reported).
- **Circular financing drew scrutiny.** The IMF reportedly counted 14 circular AI deals since 2023 (~$300B equity, ~$650B debt, ~$1.4T future revenue commitments); Nvidia's $30B OpenAI investment and Amazon's partly IPO-conditioned $50B were examples.
- **Commitments are not cash.** Many figures are maximums, include unenergised capacity or are cancellable; the December pause of a $45B West Virginia campus showed plans can slip (Sec. 11).

### 14.5 Winners and losers
| Group | 2026 evidence | Pressure |
|---|---|---|
| Nvidia and chips | Quarterly revenue $115.8B in the quarter ended Oct 25 (+103% y/y, reported); $130B guidance | Customer concentration, circularity scrutiny, export controls |
| Memory and packaging | HBM reported sold out for 2026; DRAM spot estimated up ~8× since early 2025; ~30% of hyperscaler AI spend (est.) | Capacity additions, HBM4 yields, cyclicality |
| Hyperscalers | Cloud growth; ~92% of capacity under construction pre-leased (JPMAM est.) | Capex exceeding cash flow at several; debt and depreciation |
| Neoclouds and frontier labs | CoreWeave backlog ~$132.3B; Anthropic's $33B nine-month revenue; OpenAI's ~$50B run-rate | Debt; OpenAI's funding gap and revenue miss; fixed commitments; losses |
| Open-weight labs | Volume, low prices, self-hosting/API resale | Small absolute revenue; licence and compliance costs |

- **Oracle was the concentration case.** It reportedly burned ~$24.4B cash in a quarter, saw backlog slip to ~$638B from ~$664B, and faced higher credit spreads. Yet ERCOT found two-thirds of surveyed developers lacked an end user, though vacancy was ~1% and ~92% pre-leased (JPMAM estimate — Sec. 11).

### 14.6 Open-weight economics and licence review
- **Open-weight economics**: permissive weights on smaller models kept self-hosting viable, while flagship license tightening pushed enterprises toward license review.
- **The permissive tier stayed cheap and capable.** Qwen4-35B-A3B (Apache 2.0, ~24GB) was the most viral open model — 31.9M GGUF downloads in 30 days; GLM-5.3-Flash (MIT), Step 3.7 Flash (Apache 2.0) and DeepSeek V4.1-Flash (MIT) stayed permissive (Sec. 1, Sec. 6, Sec. 11).
- **Self-hosting TCO is not zero.** Kimi K3.1 Pro (2.8T / 104B active) and Hy4 (~462GB at 4-bit) implied serious hardware; self-hosting trades per-token spend for GPUs, power, ops and quantisation risk (Sec. 11, Sec. 17).
- **Licences became a procurement line item.** Kimi needs a separate deal above $20M hosted revenue; GLM-5.3 has a security-review clause; MiniMax uses a community licence; Step 5 a commercial deal; DeepSeek may withhold future frontier weights (Dec 3). Legal review decided deployability; API-first preserved revenue, telemetry and rate limits before irreversible release (Sec. 4, Sec. 6, Sec. 10).

### 14.7 Bubble debates and 2027 tests
- **The bear case is financing, not utility.** AI-related debt issuance reportedly passed $680B by October 2026 (Fed staff estimate), hyperscaler borrowing reached ~$214B vs ~$83B in 2025, and AI-linked commitments/exposures were estimated at ~$2.4–4T+ (Fed, ECB, OECD; definitions differ).
- **The bull case is that revenue and capacity are real.** Anthropic's revenue, Nvidia's recognised +103% quarterly growth, cloud growth and contracted backlogs were results, not projections; ~92% pre-leasing and ~1% vacancy suggested scarce capacity, and central banks flagged risks without calling a bubble (reported). Debate cooled from "is AI a bubble?" to "which parts are over-financed?"
- **Watch into 2027:** lab revenue vs fixed commitments; neocloud refinancing; whether ~$186B of conditional Anthropic capacity is called; HBM4 yields; Jevons expansion vs pricing collapse (Sec. 11, Sec. 25).

### 14.8 Implications and caveats
- **For buyers and labs:** compare cost-per-task with full token accounting, keep multi-vendor options, and budget licence review; usage revenue scales with inference, not seats, while take-or-pay turns forecasts into obligations. Anthropic's compute/infrastructure reportedly rose to ~58% of Q3 revenue from ~48% in Q2 (analyst estimate).
- **For investors and caveats.** Commitments, guarantees and equity stakes differ, and many are maximums or conditional. Valuations differ on dilution and revenue on gross vs net recognition; $0.86/task is index- and harness-specific; run-rates are not forecasts. Regulation adds compliance cost, but capability got cheaper per task while capacity got costlier to finance (Sec. 10, Sec. 11, Sec. 25).

<a id="s15"></a>
## 15. Consumer products

2026's consumer story was a stack of surfaces — an OS assistant, a paid chatbot app, a coding agent and local models — not one chatbot. Labs sold **portfolios**, so consumers got more choice but a widening gap between demos and what ordinary users could run (Sec. 1, Sec. 23.29).

### 15.1 Assistants moved into the operating system

- **Apple Intelligence in China.** Apple Intelligence launched in China with Siri able to call Alibaba's Qwen (Dec 15, 2026), delivered via the iOS/iPadOS/macOS 27.3 update in the Dec 14–16 window (Sec. 23.17). Caveats: Qwen4 Max was proprietary and API-only at launch (Nov 16), so it is a hosted-API deal, not an open-weight handset model; the launch was region-specific and near year-end, and no Siri–Qwen benchmark was independently reproduced (Sec. 1, Sec. 3, Sec. 6).
- **Google's stack.** The Gemini app plus ambient features: Gemini Live, **Gemini 4 Audio / Live / Live Translate** (Dec 2), **Live Duplex 1** (Dec 16), Search Live, Chrome auto-browse and Translate/Meet translation (Sec. 23.3).
- **Other assistants.** **Alexa+** ran on Nova; Microsoft pushed **Copilot** and Dragon Copilot Transcribe; xAI shipped the **Grok app**; Tencent put assistants in **Yuanbao and WeChat**; ByteDance's **Doubao** fronted Seedream/Seedance; Xiaomi's **MiMo-V2-Pro** was tied to phones and IoT (Sec. 23).

### 15.2 Chatbots, apps and subscription packaging

- **Frontier models integrated via APIs, subscription tiers, and coding agents** (Claude Code, Codex, Antigravity, Grok Build). The chatbot became a thin client over an API portfolio (Sec. 1, Sec. 23). Anthropic sold Claude across **Free/Pro/Max/Ultra/Team/Enterprise**; Google sold **AI Ultra** plans; GPT-6.3 Astra was vendor-reported at **3× usage** versus 6.2 on **Plus/Pro/Business** (Sec. 23.1–23.3).
- **The paid-conversion problem.** OpenAI's CFO said roughly **90% of its 1.2B weekly active users did not pay** (reported); Anthropic's filing reportedly showed **79% usage, 21% subscription revenue** (Sec. 14.2) — hence usage caps, enterprise seats and API resale. OpenAI also gave free access to **200K academic researchers** and shipped **ChatGPT for Clinicians** (Nov 16) (Sec. 23.1).
- **List prices are not bills.** Vendor-listed per-Mtok: **GPT-6.3 Astra $8/$40** ($0.40 cached, `low`–`max` effort), **Fable 5.2 $8/$40**, **Opus 5.5 $4/$20**, **Sonnet 5.5 $2/$10**, **Haiku 5.5 from $0.10/$0.50**, **Hy4 $0.834/$2.501** (Sec. 14.1). Caching, batch discounts, reasoning and retries decide the bill (Sec. 3, Sec. 5).

### 15.3 Coding assistants: the "killer app"

- **Agentic coding tools became the primary "killer app,"** with benchmarks (**Terminal-Bench, FantasticML, Mini-Frontier-Lab**) measuring real repo-level work. Claude Code, Codex, Antigravity and Grok Build turned the model into a harness with tools, permissions, subagents and cost tracking (Sec. 8.7, Sec. 23.29, Sec. 25.2).
- **What the harness added.** Persistent sessions (OpenAI's **persistent mode** in Codex and the Responses API, up to **24 h**), subagent orchestration (hundreds to **1,000+** over multi-day runs) and fast modes such as Claude Code's **2.5×** switch (Sec. 2, Sec. 23.1–2, Sec. 25.2).
- **Benchmarks measured the system, not the checkpoint.** Terminal-Bench scored tool use, error recovery and persistence in a real command line; FantasticML's agents beat human SOTA on **45 of 48** ML research tasks but flagged headroom on **37 of 48** on depth; Mini-Frontier-Lab's best agent — **Fable 5.2 in Claude Code** — reached the human-expert bar in only **3.4% of trials** (Sec. 2, Sec. 8.7).
- **Adoption and caveats.** Octoverse 2026 reported agents starting **more than 40% of pull requests in September**, up from 17% in March (Sec. 24). But agentic runs are stochastic, benchmark success is not deployment success, and browser/shell access is the main prompt-injection surface (Sec. 3, Sec. 25.3).

### 15.4 Hardware: laptop-class models and the local tier

- **Local-capable small models and laptop/desktop assistants grew with permissive small checkpoints.** **Qwen4-35B-A3B** (Apache 2.0, ~24GB, native 1M context, multimodal), **Muse Glimmer** (30B dense, laptop-class) and **Inkling-2-Mini** (26.4B / 3.4B active looped transformer) made "runs at home" concrete; Meta's **Muse Spark Open** (816B / 42B) ran on an **Apple M5 Ultra via MLX**, and AI2's **Molmo 3** (4B / 8B) ran on a Mac via Ollama (Sec. 1, Sec. 6, Sec. 17, Sec. 23.4, Sec. 23.13).
- **Tooling and caveats.** Ollama, llama.cpp, MLX, vLLM, SGLang and Unsloth added day-one support; Qwen4-35B-A3B's unsloth GGUF hit **31.9M downloads in 30 days** (an outlier by ~3×) and the model spawned **15+ of Hugging Face's top 40** (Sec. 6, Sec. 22). But local is not frontier: a 35B-A3B at 4-bit is not comparable to a frontier reasoner on hard science, quantisation can hurt agentic reliability, and permissive weights stayed small while flagships remained API-first or restricted (Kimi K3.1 Pro at 2.8T, Hy4 at ~462GB in 4-bit) (Sec. 5, Sec. 6, Sec. 11). "Uncensored"/"abliterated" derivatives raised misuse questions (Sec. 22.3).

### 15.5 Media, voice and creation inside consumer apps

- **Media and voice landed in the assistant.** ChatGPT shipped **Images 2.6** plus native audio/video; Gemini carried Flow Music, Pics and Translate; Grok shipped **Grok Imagine**; Doubao/Seedance ran on Volcano Engine; Tencent put media into Yuanbao/WeChat (Sec. 12.6, Sec. 23). Real-time voice became a feature: Gemini Live/Duplex, Nova Sonic, MAI Realtime, Mistral **Voice Agents**, Tencent **LIVoice-Simul-4B** (Sec. 12.4).
- **Local creation and labelling.** `VoiceStudio` (~129k stars) and `GPT-SoVITS` gave local ElevenLabs-style cloning and 646-language dubbing; Comfy builds and LocalAI made local workflows common (Sec. 12.7). EU **Article 50** (from Aug 2, marking transition to Dec 2) required synthetic-media marking and deepfake disclosure, though labels can be stripped; "AI slop" became a design criterion (Sec. 10.6, Sec. 12.6, Sec. 25.2).

### 15.6 What shipped — and what fell short

- **Shipped:** the Apple–Qwen China integration (Dec 15); subscription portfolios; coding agents; persistent multi-hour sessions; real-time voice; laptop-class local models with day-one tooling.
- **Gated frontier never reached consumers.** **Gemini Titanium** was cyber-only and limited to a vetted partner tier; **Claude Mythos 5.2** went only to verified Cyber/Life Sciences organisations, so consumers got mainstream **Fable 5.2** (Sec. 4, Sec. 23.3).
- **Open weights did not reach mainstream devices.** The permissive tier stayed small (Qwen4-35B-A3B, GLM-5.3-Flash, Step 3.7 Flash) while flagships were API-first or restricted; 2.8T and ~462GB models are not consumer hardware (Sec. 5, Sec. 6, Sec. 17).
- **Short-lived and retreating products.** Gemini **Argon** (Oct 13) was retired Dec 15; Stability released no new open image model after SD 3.5 (Oct 2024) and pivoted to enterprise/audio; Meta kept stronger Muse models closed (Sec. 12.2, Sec. 23.3, Sec. 23.4, Sec. 23.11).
- **No breakout gadget.** Coverage shows models absorbed into phones, laptops and OS assistants; no dedicated AI device became a mass-market category (Sec. 17, Sec. 23.26); treat this as coverage, not a market measurement.

### 15.7 Platform shifts, privacy and trust

- **Distribution became the moat.** Apple–Qwen put a Chinese lab inside a Western OS; labs shipped on multiple clouds; **US-only inference at 1.1×** pricing turned geography into a consumer SKU (Sec. 14.1, Sec. 23.29).
- **Reliability is still the blocker.** Hallucination and grounding stayed unsolved in the weights and were patched with RAG, tools and verification; agents showed confirmation bias, repeating their first approach roughly **5× more often than they pivoted** (Sec. 2, Sec. 16).
- **Privacy cuts both ways.** Local inference keeps data on owned hardware — a genuine benefit — while hosted assistants centralise context. Prompt injection and agent hijacking became the main security failure class once agents had browsers, shells and email (Sec. 25.2); voice cloning and deepfake disclosure remained fault lines (Sec. 10.6, Sec. 12.8).

### 15.8 Implications and caveats

- **The consumer market bifurcated** into a free/cheap assistant tier, a paid pro subscription and a local open-model tier; the paid middle is squeezed by ~90% non-payment on one side and capable free local models on the other (Sec. 14.2, Sec. 17).
- **Usage-based packaging is fragile.** When inference, not seats, drives cost, unlimited plans are hard to sustain; effort dials and caching are as much margin controls as user features (Sec. 3, Sec. 14). Apple, Amazon, Google, Microsoft and the Chinese super-apps can swap models behind an assistant, making distribution more durable than model leadership (Sec. 23.29).
- **Watch into 2027** (Sec. 25.3): a named mainstream agent-security incident and liability; memory as a platform feature; local voice and on-device assistants; and whether a dedicated AI device ships. Caveat: this maps reports, not an independent evaluation; late-2026 figures held only in the Dec 9–17 window (Sec. 25.1).

<a id="s16"></a>
## 16. Interpretability, reliability & benchmark saturation
2026 evaluation asked not only "what does the model score?" but "can we
explain it, ground it and reproduce it?" Circuit localization and
agent-assisted interpretability improved, while hallucination, calibration
and long-horizon agent reliability stayed open; old benchmarks saturated
even as newer agentic tests showed headroom.

### Mechanistic interpretability: circuits, agents and limits
- **What advanced.** Mechanistic interpretability and circuit localization
  advanced (e.g., the Circuit Localization benchmark; agents improving on
  EAP-IG+DAS), helping probe what models learn — better circuit discovery
  on specific tasks, not a full account of frontier behaviour.
- **Circuit Localization, concretely.** A FantasticML task built on the
  Mechanistic Interpretability Benchmark (MIB): given discovery examples,
  an agent must find a compact, faithful circuit of edges and hidden
  features implementing a causal variable, generalising to unseen examples.
- **The reference to beat.** The human-SOTA starter is **EAP-IG + DAS**:
  edge attribution patching with integrated gradients plus distributed
  alignment search (learned rotated subspaces for a causal variable). The
  task page reports 6 of 7 agents stood above that reference, with Claude
  Opus 5.5 strongest on the three interchange settings shown (reported).
- **Findings that complicate the story.** Arora et al. (ICML 2026) reported
  MLP neurons can be as sparse a basis as SAEs; Gao et al. (ICML 2026)
  found weight-sparse interpretable circuits but a capability–
  interpretability trade-off and scaling limits (reported).
- **Agents as interpretability assistants.** AgenticInterpBench (June 2026;
  84 semi-synthetic circuits, 163 annotations) tested a hypothesise–
  validate–explain loop: agents recovered useful explanations, but
  **reliable validation was the key obstacle**.
- **Lab-level signal.** Anthropic's priorities update (Dec 3, 2026) said
  research agents were helping behaviour-specific localization, but global
  decomposition remained hard and white-box monitoring was not yet reliable
  enough to be a primary defense (reported).
- **Dual use.** Methods that localize refusal directions also enable
  removing them: "uncensored"/"abliterated" derivatives (Huihui,
  Heretic-style tooling) remained a viral Hugging Face class (Sec. 22.3).
  Interpretability is both an audit technology and a manipulation toolkit.

### Hallucination, grounding and calibration
- **Still persistent.** Hallucination and grounding remained a persistent
  issue, addressed via RAG / agentic RAG, tool use and verification steps
  rather than solved in weights alone (Sec. 7.9.3).
- **Misgrounding is the residual failure.** Retrieval and tools reduce
  fabrication, but the model can still cite a real passage that does not
  support the claim, over-read evidence or blend sources incorrectly.
  Agentic RAG can search a biased corpus more thoroughly; every tool, retry
  and verifier adds a failure point (Sec. 8.3).
- **Hallucination is inside the headline index.** AA-Omniscience v1.1 has
  3,000 questions after saturated items were filtered out; abstention is
  not penalised, and the composite uses accuracy (10%) and
  non-hallucination (5%) as separate components of its 15% weight
  (reported). A Decision variant adds Brier-score calibration (reported).
- **Abstention caveat.** Because declining to answer improves the
  non-hallucination rate, near-silent small models can post the cleanest
  numbers; read it beside accuracy. Calibration under distribution shift
  and confidence-aware honesty remain open (Sec. 7.9.3). Multimodal models
  still hallucinate on charts, small text, medical images and long video
  (Sec. 8.4).
- **Confirmation bias / strategy blind spots.** These remained a key
  reliability gap. Mini-Frontier-Lab agents repeated their first approach
  roughly **5× more often than they pivoted**; on NeurIPS 2026 "fake
  universe" tests, Claude Fable 5 and Opus 5.5 solved about **75% of
  simulated worlds** but struggled with extra dimensions or dark-matter
  physics, persisting with early assumptions (Sec. 3, Sec. 13). The best
  Mini-Frontier-Lab agent reached the human-expert bar in only **3.4% of
  trials** (Sec. 2).
- **Honest failure, not deception.** An early hypothesis becomes the
  working frame and repetition looks like progress without an oracle (Sec.
  9.4). Mitigations are procedural — forced alternatives, checkpoints,
  escalation, independent verification — not just scale.

### Benchmark saturation and the 2026 evaluation stack
- **Old benchmarks saturated.** Older benchmarks saturated, pushing newer,
  contamination-resistant, cost-aware and agentic evaluations. Composite
  indices dropped static knowledge tests and added held-out, refreshed and
  interactive suites (Sec. 3, Sec. 8.7).
- **Artificial Analysis v5.0.2.** The Intelligence Index v5.0.2 uses nine
  evaluations in four equal categories (25% each) (reported):

| Category (25%) | Evaluation | Weight | Private? | What it probes |
|---|---|---|---|---|
| Knowledge work | AA-Briefcase v1.1 | 15% | Yes | Multi-step business tasks, Elo-graded |
| Knowledge work | AutomationBench-AA | 5% | Yes | 657 SaaS workflow tasks with guardrails |
| Knowledge work | GDP.pdf | 5% | No | Free-form answers grounded in long PDFs |
| Coding | FrontierCode-AA 2.0 | 15% | Yes | 132 changes to open-source repos |
| Coding | Terminal-Bench 4.1 | 10% | No | 66 terminal tasks, stricter verifiers |
| Science | Terminal-Bench-Science 0.1 | 15% | No | 70 research workflow tasks |
| Science | CritPt v2 (hard subset) | 10% | Yes | 40 research-level physics problems |
| General | AA-Omniscience v1.1 | 15% | Yes | Accuracy (10%) + non-hallucination (5%) |
| General | HLE-Diamond | 10% | No | 1,000 expert questions, no tools |

- **Private by weight, not immune.** Five of nine evaluations are private
  or held-out, about 60% of index weight (reported). Public sets still age
  into corpora (Sec. 7.2.6); defenses are procedural — private splits,
  refreshed questions, canaries, hard-subset filtering, simulations. These
  reduce, not eliminate, leakage risk; vendor launch scores still lacked
  independent reproduction (Sec. 1).
- **Version churn is a saturation symptom.** v5.0 (Oct 27, 2026) replaced
  HLE with HLE-Diamond, added FrontierCode 2.0 and Terminal-Bench-Science,
  and dropped GDPval-AA, SciCode and AA-LCR; v5.0.2 swapped Terminal-Bench
  4.0 for 4.1 with stricter verifiers (reported). Scores do not compare
  across versions; a ranking that moves because the ruler moved is not a
  capability jump.
- **Close, context-dependent rankings.** Reported mid-December v5.0.2
  standings put Claude Fable 5.2 at 65, GPT-6.3 Astra at 64 and Gemini 4
  Neon at 62 — gaps of one to three points across effort settings and
  harnesses (reported). With stochastic runs and effort dials moving scores
  several points, this is not a settled hierarchy (Sec. 3).
- **Saturation is benchmark-specific.** FantasticML agents beat human SOTA
  on 45 of 48 tasks but left depth headroom on 37 of 48; Mini-Frontier-Lab's
  best agent cleared the expert bar in 3.4% of trials; fake-universe success
  coexisted with failure on harder physics (Sec. 2, Sec. 3, Sec. 13).
  Benchmark success is not discovery.

### What remains unsolved, and what it means
| Open problem | State at Dec 2026 | Why it matters |
|---|---|---|
| Frontier-scale explanation | Specific behaviours localizable; global decomposition hard; neuron-vs-SAE basis unresolved | White-box monitoring is not yet a primary defense |
| Hallucination and calibration | Persistent; grounding shifts failure to misgrounding; abstention metrics reward silence | Confident wrongness is costly; calibration under shift unfinished |
| Long-horizon agent reliability | Repeat first approach ~5× more than pivoting; 3.4% expert-bar rate | Errors compound; needs harness-level oracles and checkpoints |
| Evaluation validity | Vendor claims unreproduced; version churn; judge/verifier limits; gated access restricts testing | Small score gaps and single benchmarks are weak deployment evidence |
| Interpretability dual use | Abliteration mainstream on HF; monitoring vs evasion is an arms race | Same tools audit and modify; open weights widen access to both |

- **Reliability is a system property.** It lives in the model plus tools,
  retrieval, verifiers and harness, not in a weight update alone (Sec.
  7.9, Sec. 8.8). Verification helps only when the verifier is independent
  and the agent can act on its verdict.
- **Evaluation is becoming a service.** Sec. 25.3's 2027 prediction of
  independent, contamination-checked agent evaluation as
  "auditing-as-a-service" follows from 2026's index churn and private sets.
- **Caveats.** Cutoff is Dec 17, 2026; several figures are reported by
  evaluators, labs or trackers and were not independently reproduced.
  Circuit Localization, Mini-Frontier-Lab and FantasticML are new; their
  rankings and task mixes may change. "Saturation" does not mean evaluation
  is solved: new instruments remain noisy, gameable and, for gated models,
  unevenly accessible (Sec. 1).

<a id="s17"></a>
## 17. On-device & small models

2026's on-device story was less a single gadget than a **tier of models small enough to run on owned hardware**. Sparse mixture-of-experts, aggressive quantisation and day-one runtime support turned "runs at home" from a demo into a practical default for some work, while the frontier stayed hosted (Sec. 5, Sec. 11, Sec. 15).

### 17.1 The laptop-class tier became real

- **The trio that made it concrete.** Three releases defined the tier: **Qwen4-35B-A3B** (Apache 2.0), **Muse Glimmer** (30B dense) and **Inkling-2-Mini** (26.4B / 3.4B looped transformer). All fit a laptop at 4-bit, and **Qwen4-35B-A3B runs in ~24GB** (Sec. 6, Sec. 11).
- **Why it worked in 2026.** Qwen4-35B-A3B pairs 35B total / ~3B active parameters with a 20B n-gram embedding, native 1M context and image/video input, so most capability sits in rarely-active weights (Sec. 5, Sec. 7.3). Inkling-2-Mini reuses middle layers to buy effective depth without more parameters.
- **A tier, not a device.** These models were absorbed into phones, laptops and OS assistants; **no dedicated AI device became a mass-market category** (Sec. 15.6) — a statement about coverage, not a market measurement.

### 17.2 Model families and sizes

| Model | Shape / size | Local footprint | Licence | Note |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / ~3B active MoE, 20B n-gram embedding | ~24GB at 4-bit; official FP8 | Apache 2.0 | 1M context, image + video; year's most viral open model |
| Muse Glimmer | 30B dense | Laptop-class | Meta release | Arrived August; simpler dense serving |
| Inkling-2-Mini | 26.4B / 3.4B looped transformer | Runs at home | Apache 2.0 | Reuses middle layers; base also released |
| GLM-5.3-Flash | Flash tier of GLM-5.3 | Small self-host | MIT | Stayed open while GLM-5.4 (Dec 2) went API-only proprietary |
| Tencent Hy4 | Large MoE | ~462GB at 4-bit | Fully permissive | Server-class, not consumer hardware |
| Kimi K3.1 Pro | 2.8T / 104B | Not local | Restricted above $20M hosted revenue | Top open model, not a laptop |

- **Small permissive models stayed open while flagships tightened.** The permissive small tier — **Qwen4-35B-A3B (Apache 2.0), GLM-5.3-Flash (MIT), Step 3.7 Flash (Apache 2.0)** — remained the self-hosting default while flagship weights were delayed, API-first or restricted (Sec. 5, Sec. 6). Roughly **70–80% of 2026 Chinese-lab models were open-weight** (183 release records in one tracker), concentrated in smaller models.
- **The gap is about size, not just licence.** A 35B-A3B at 4-bit is not comparable to a frontier reasoner on hard science, and 2.8T or ~462GB models are not consumer hardware (Sec. 5, Sec. 15.6).

### 17.3 Quantisation and runtimes

- **Formats are the pipeline.** FP8 builds, GGUF derivatives and 4-bit serving make a release laptop-runnable. Qwen4-35B-A3B shipped an official **FP8** build; community GGUF recipes included **GSQ-RCO** and **UD** variants; **W4A4 INT4** appeared natively on Chinese chips in LongCat-2.5 (Sec. 5, Sec. 11). Low bits cut memory but quality and calibration decide what survives.
- **Downloads as the signal.** Qwen4-35B-A3B's **unsloth GGUF hit 31.9M downloads in 30 days** — an outlier by ~3x — while AtomicChat's uncensored GGUF reached 12.1M and ISTA-DASLab's GSQ-RCO build 4.77M; the model spawned **15+ of Hugging Face's top 40** entries (Sec. 22). Trending is attention, not quality.
- **Edge tools added day-one support.** **Ollama, llama.cpp, MLX, vLLM, SGLang and Unsloth** supported new releases such as Qwen4-35B-A3B at launch (Sec. 18). Ollama (~190k stars) is the default runtime, llama.cpp (~138k; Octoverse's fastest-growing community project) the C/C++ engine, MLX the Apple-silicon path, vLLM (~99k) and SGLang the serving engines, and Unsloth (~84k) the fine-tuning tool.
- **The surrounding stack filled in.** On-device RAG (`LEANN`, reported ~97% storage saving), offline installers such as `all-uncensored-ai`, self-hosted UIs (Open WebUI) and fine-tuning tools (LlamaFactory) made local setup a workflow (Sec. 24).

### 17.4 Hardware and OS integration

- **Apple silicon and MLX.** Meta's **Muse Spark Open (816B / 42B)** ran on an **Apple M5 Ultra via MLX**, showing MLX can host very large sparse models with enough unified memory (Sec. 6, Sec. 11.6).
- **OS-level assistants used hosted models.** Apple Intelligence launched in China with Siri able to call Alibaba's Qwen on **Dec 15, 2026**, in the iOS/iPadOS/macOS 27.3 update window (Sec. 15.1, Sec. 23.17). Caveat: Qwen4 Max was proprietary and API-only at launch, so this is a **hosted-API deal, not an open-weight handset model**; it was region-specific, near year-end, and unreproduced by any independent Siri–Qwen benchmark.
- **Phones as clients and controllers.** Mobile clients such as `dsh-Go` and `t3code` show the phone as a thin client or remote control more often than a full inference host; NPU support, thermals, battery and memory bandwidth remain binding (Sec. 11.6).
- **Domestic silicon.** Native INT4 on Chinese chips (LongCat-2.5's W4A4) matters because memory bandwidth, not only TOPS, limits edge throughput on export-constrained hardware (Sec. 11.5).

### 17.5 What people actually ran locally

- **Private documents, coding and local RAG.** Chat-with-your-files setups (Open WebUI, AnythingLLM, LEANN) keep sensitive text on owned hardware; small coding models give autocomplete and repo Q&A without per-token spend (Sec. 15.7, Sec. 22.1).
- **Voice, vision and robotics.** `whisper.cpp` for local speech recognition, `VoiceStudio` (local cloning and dubbing in 646 languages) and `GPT-SoVITS` for few-shot cloning; PaddleOCR-VL for document input; Molmo 3 and small VLMs for image tagging; Dexter-1-0.8B and other small vision-language-action models for embodied agents (Sec. 12.7, Sec. 22.1, Sec. 24.6).

### 17.6 Benchmarks, limits and cost

- **"Runs on 24GB" is not frontier reasoning.** Active parameters, 4-bit weights and short effective context mean a 35B-A3B at 4-bit is not comparable to a frontier reasoner on hard science, and the 1M context is not usable at full length on 24GB (Sec. 5, Sec. 11.6). Quantisation can also hurt agentic reliability as loops amplify small errors, and quality varies by recipe (Sec. 5, Sec. 11.2).
- **Coverage, hardware and cost.** Small and looped models were less widely benchmarked; bandwidth, battery, thermals and NPU support decide real throughput (Sec. 3, Sec. 11.6). Local inference keeps prompts and voice on-device and makes marginal tokens cheap after capex — the cloud anchor was **DeepSeek V4.1-Flash at ~$0.86 per Intelligence Index task** — but a "free" model can cost more than a cheap API once idle hardware, power, admin and setup time are counted (Sec. 5, Sec. 11.1, Sec. 14, Sec. 15.7).

### 17.7 Implications and caveats

- **The market bifurcated.** A free/cheap assistant tier, a paid pro subscription and a local open-model tier now coexist; capable free local models squeeze the paid middle alongside ~90% non-payment on the hosted side (Sec. 14.2, Sec. 15.8).
- **Ecosystems and caveats.** Qwen4's Apache 2.0 base produced FP8, GGUF, distilled and fine-tuned copies, while custom terms (Kimi, GLM-5.3, Ergo) complicated redistribution; "uncensored"/"abliterated" derivatives were a recurring viral class and raised misuse questions, and policy tools such as TRACE proposed checking users on Hugging Face, GitHub, Ollama and Kaggle (Sec. 4, Sec. 6, Sec. 22.3, Sec. 10).
- **Caveat and watch list.** Figures are point-in-time (Dec 9–17, 2026), largely vendor-reported, and download counts measure attention, not quality (Sec. 25.1). Into 2027, watch local voice and on-device assistants, a dedicated AI device, and whether small open models keep closing the agentic gap (Sec. 25.3).

<a id="s18"></a>
## 18. Open-source tooling ecosystem

2026's open-source story was less about any single repository than about the layer that turned weights into a working system. Capability became a property of the assembled stack — model, runtime, harness, tools, protocols and evaluation — and the tooling ecosystem is where that assembly happened (Sec. 8). Day-one support for new checkpoints and consolidation around a few runtimes defined the year (Sec. 24).

### 18.1 The inference backbone

- **Frameworks**: Ollama, llama.cpp, vLLM, SGLang, MLX, Unsloth, Tinker
  (post-training API) and Hugging Face remain the backbone of local and
  self-hosted inference.
- **What changed:** support became day-one rather than eventual. When **Qwen4-35B-A3B** (Apache 2.0, ~24GB at 4-bit) launched, **Ollama, llama.cpp, vLLM, SGLang and MLX** supported it at release, with an official FP8 build following (Sec. 6, Sec. 17).

| Tool | ~Stars (Dec 2026) | Role in the stack |
|---|---|---|
| Ollama | ~190k | Default local runtime; one-command pulls |
| llama.cpp | ~138k | C/C++ engine; Octoverse's fastest-growing community project |
| vLLM | ~99k | High-throughput, memory-efficient serving engine |
| SGLang | — | Serving engine; on Octoverse's fastest-growing community list |
| MLX | — | Apple-silicon path; hosted Meta's 816B/42B Muse Spark Open on an M5 Ultra |
| Unsloth | ~84k | Low-memory fine-tuning; source of the year's most-downloaded GGUF |
| Hugging Face / Transformers | ~170k | Canonical model-definition library across modalities |

- **Caveat:** star counts are rounded snapshots from the 9–17 Dec 2026 window and measure attention, not reliability or deployment (Sec. 24.1, Sec. 25.1).

### 18.2 Adoption signal: the Qwen4 GGUF

- **Adoption signal**: Qwen4-35B-A3B's GGUF variant was reported as the
  fastest-growing model of all time.
- **The numbers behind it:** its **unsloth GGUF hit 31.9M downloads in 30 days**, an outlier by roughly 3x; AtomicChat's uncensored GGUF reached 12.1M and ISTA-DASLab's GSQ-RCO build 4.77M. It spawned **15+ of Hugging Face's top 40** entries — GGUF, FP8, uncensored, abliterated, distilled and fine-tuned copies (Sec. 6, Sec. 22).
- **Why it mattered:** the signal was cheap local inference, not benchmark position. A 35B total / ~3B active MoE with native 1M context and image/video input made "runs at home" a default for some work (Sec. 17).
- **Caveats:** "fastest-growing" is a reported tracker claim, not an audited measurement; downloads reward attention and conversion repos outrank originals; 4-bit weights are not frontier-science comparable (Sec. 22.3, Sec. 17.6).

### 18.3 Standards: MCP, A2A and MHS

- **Standards**: MCP (2026-07-28 update) and A2A 1.0 standardized tool
  and agent interop; Anthropic previewed a model-agnostic hardware driver
  standard (MHS).
- **In practice:** MCP made tool integration configuration, not fine-tuning; the **2026-07-28 update** let vendors' hosts, clients and servers mix. A2A 1.0 specified delegation to an opaque agent: stateful task lifecycle, artifacts, streaming, push, cancellation and authenticated continuation. **MHS**, previewed in **August 2026**, added a model-agnostic device-discovery and driver contract (Sec. 8.2, Sec. 8.5).
- **The server ecosystem:** MCP's spread created a tooling market — `awesome-mcp-servers` (~99k stars), MCP reference servers (~91k), the MCP Python SDK (~25k) and Chrome DevTools MCP (~63k) (Sec. 24.4).
- **Caveat:** protocols standardise interfaces, not trustworthy decisions; justified delegation still needs bounded authority, provenance, failure detection and recovery, and prompt injection remains the sharpest attack surface (Sec. 8.2, Sec. 9). MHS raises the stakes because a bad command can move a motor or open a valve (Sec. 8.5).

### 18.4 Agent infrastructure and the harness layer

- **Harnesses became the product.** **OpenCode** (~233k stars) led the open-source coding-agent category; **DeepSeek Harness** (~295k, "everything is a plugin") was among the year's most-starred agent projects; **Claude Code** (~159k), **Codex** (~138k) and **Gemini CLI** (~107k) held the vendor and terminal end; **Orca** (~180k) ran fleets of coding bots (Sec. 24.3).
- **Skills as the unit of distribution.** The breakout category was plain-text instruction packs: `mattpocock/skills` (~348k), `obra/superpowers` (~338k), `anthropics/skills` (~208k, the format others implement) and the `npx skills` installer (`vercel-labs/skills`, ~44k). The "product" is often how an agent should think, not new software (Sec. 24.2, Sec. 25.2).
- **Memory and context plumbing:** `claude-mem` (~123k), `mem0` (~70k), Hindsight (~73k), Headroom (~82k, 60–95% fewer tokens on JSON), LEANN (~14k, on-device RAG) and vectorless `PageIndex` (~41k) made token budget and session memory top agent problems (Sec. 24.4).
- **Gateways and app frameworks:** **LiteLLM** (~65k) put one OpenAI-compatible gateway in front of 100+ APIs; `freellmapi` (~66k) aggregated 87 providers; **LangChain** (~151k), **Dify** (~163k) and **OpenHands** (~91k) covered orchestration (Sec. 24.3, Sec. 24.5).
- **Caveat:** the meta-layer inflated faster than it matured; a one-file skill can outrank an inference engine, and licence, security and code quality were not audited (Sec. 24.1, Sec. 24.10).

### 18.5 Observability, evaluation and the operational stack

- **The production checklist grew.** Section 8.6's six-layer view — grounding, memory, planning, tools, coordination and governance — became the de facto architecture. Teams added scoped identity, sandboxes, traces with replay, evaluation in the loop and hard cost controls — a retrying agent can burn a month's budget in an afternoon (Sec. 8.6).
- **Evaluation moved into the toolchain.** The late-2026 stack paired **Terminal-Bench**, **Mini-Frontier-Lab** and **FantasticML** for agentic work, **HLE-Diamond** and **CritPt v2** for knowledge and science reasoning, and **Artificial Analysis Intelligence Index v5.0.2** for cost-per-point; `FreeHand` put the cost meter in the interface (Sec. 3, Sec. 8.7, Sec. 24.3).
- **Caveats:** agentic runs are stochastic, so small score gaps are often noise; vendor results were not independently reproduced at launch; and benchmark success is not deployment success (Sec. 3, Sec. 8.7).
- **Telemetry standardisation (OpenTelemetry GenAI).** In mid-2026, OpenTelemetry split generative-AI telemetry into `open-telemetry/semantic-conventions-genai`, standardising `gen_ai.operation.name` (`chat`, `embeddings`, `invoke_agent`, `execute_tool`), `gen_ai.provider.name`, token-usage attributes, latency histograms, and MCP/tool spans while keeping raw prompt/completion capture **opt-in** for privacy and secret protection.

### 18.6 Packaging, licensing and distribution

- **Formats are the pipeline.** FP8, GGUF and 4-bit serving make a release laptop-runnable; community recipes included GSQ-RCO and UD, and native **W4A4 INT4** appeared on Chinese chips in LongCat-2.5 (Sec. 5, Sec. 17.3).
- **A licence spectrum, not a binary.** Licences ranged from permissive (DeepSeek MIT, Hy4) and Apache 2.0 (Qwen4-35B-A3B, Step 3.7 Flash) to custom terms (GLM-5.3's security-review clause, MiniMax Community License, Ergo Open Weight License, OpenMDW-1.1) and restricted commercial use (Kimi K3.1 Pro, separate deal above $20M hosted revenue) (Sec. 5, Sec. 6).
- **Packaging is not open source.** Most releases supplied weights and inference code, not training data or recipes; Nemotron 3 Ultra and AI2's Molmo 3 were the visible exceptions that shipped data and recipes too (Sec. 6).
- **Redistribution got harder.** Custom terms complicated mirrors, quantised repacks and derivatives, while uncensored variants raised misuse questions (Sec. 22.3). **TRACE** proposed checking users on **Hugging Face, GitHub, Ollama and Kaggle** (Sec. 10).
- **Caveat:** a downloadable checkpoint can still fall short of open-source definitions; licence review became an enterprise step as flagship terms tightened (Sec. 5, Sec. 6).

### 18.7 Release cadence and community dynamics

- **Release cadence**: 183 open-weight release records in 2026 per one
  tracker (Dec 2026 snapshot), with 70-80% of Chinese-lab models open.
- **Volume versus openness:** the count stayed high while flagship-tier permissive weights shrank — Chinese labs moved API-first and released weights 10 days to ~3.5 weeks later, if at all, while smaller Apache/MIT models stayed open (Sec. 1, Sec. 5, Sec. 6).
- **GitHub's own year:** Octoverse 2026 reported **17.9B pushes and 34.3B commits** in the 12 months to Sep 30, with agents starting **more than 40% of pull requests in September** (up from 17% in March) (Sec. 24).
- **Caveats:** the 183 and 70–80% figures are one tracker's snapshot; star and download counts are gameable; and December snapshots over-weight the last quarter (Sec. 25.1).

### 18.8 Implications and what to watch

- **Inference commoditised; the moat moved up.** Runtimes and quantisation made open inference routine, shifting differentiation to harnesses, memory, protocols and ecosystems (Sec. 8, Sec. 17).
- **Standards are leverage and lock-in.** MCP and A2A lowered integration cost but concentrated influence in whoever defines the spec and registry; trust, signing and paid skills were unresolved at year end (Sec. 8.2, Sec. 25.3).
- **Into 2027, watch:** whether the skills format consolidates or splinters, whether independent memory layers become a platform feature, whether an MCP registry handles trust and signing, and whether independent, contamination-checked agent evaluation becomes a service (Sec. 25.3).

<a id="s19"></a>
## 19. Regional view (US vs China vs EU)

2026 was a division of labour, not a three-way race: the US led
closed frontier capability, capital and compute; China led open-weight volume,
cost-efficiency and domestic-silicon adoption; the EU led regulation and
research. US export controls shaped Chinese hardware, Chinese open models set
US price benchmarks, and EU rules reached global vendors; evaluation became
cross-border (Sec. 1, Sec. 6, Sec. 10, Sec. 11, Sec. 14).

### 19.1 United States: closed frontier, open-weight second act

- **Leads closed frontier models.** OpenAI (GPT-6.x Astra), Anthropic (Opus 5.5,
  Fable 5.2), Google (Gemini 4 Carbon, Titanium) and xAI (Grok 4.7) set the
  ceiling. None shipped open flagship weights; gated tiers made frontier access
  a differentiator (Sec. 1, Sec. 4).
- **First internally-built open-weight models.** **Amazon Ergo** (Dec 1,
  1.1T/55B) and **Meta Muse** (Glimmer 30B, August; Spark Open 816B/42B,
  October) led a US tier including NVIDIA's Nemotron 3 Ultra (550B/55B, weights
  plus data and recipes), Thinking Machines, AI2 and Cloudflare (Sec. 1, Sec.
  6, Sec. 23). It stayed thinner than China's; Meta kept stronger Muse models
  closed (Sec. 15.6).
- **Active policy debate on open-weight regulation.** The December **SAFE AI
  Act** draft (Dec 2; pre-release review, reported 10^26 FLOPs/$100M/capability
  triggers and fine-tune liability) and **TRACE Act** (Dec 9; KYC checks on
  users and uploaders from foreign entities of concern) targeted open weights
  directly; Nathan Lambert called them the biggest anti-open-source wave in
  years. Neither passed; EO 14409 stayed voluntary and 131 state laws formed a
  patchwork (Sec. 10.1).
- **Compute, capital and adoption.** Nvidia and CUDA set the training tempo;
  labs signed multi-year take-or-pay compute deals, and the largest valuations
  sat in US labs (Sec. 11.3, Sec. 14.3). Enterprise spend put Anthropic at 55%
  and OpenAI at 31% (reported); OpenAI gave free access to 200K researchers
  (Sec. 14.2, Sec. 15.2).
- **Leads and lags.** Leads closed capability, capital and compute; lags
  open-weight volume and local small models (Sec. 5, Sec. 6). Bills aimed at
  Chinese releases would also catch US self-hosters (Sec. 10.1).

### 19.2 China: open-weight volume and cost, moving up the stack

- **Dominant in open-weight releases and cost-efficiency.** **Kimi K3.1 Pro**
  (2.8T/104B active) topped Artificial Analysis's open ranking; **DeepSeek
  V4.1-Flash** reached about **$0.86 per Intelligence Index task** versus $3–4
  peers; **GLM-5.3** (744B/40B) topped Epoch's cyber index;
  and **LongCat-2.5** used native W4A4 INT4 (Sec. 1, Sec. 6, Sec. 11).
- **Shifting to API-first, delayed, more restrictive flagships.** MiniMax began
  with M2.7 in March; M3 (June), Kimi K3 (weights ~11 days later, July) and
  GLM-5.3 (August launch, weights in October) followed. Artificial Analysis
  (Dec 11) put the delay at roughly 10 days to 3.5 weeks, if weights came at
  all. Qwen4 Max (Nov 16), GLM-5.4 (Dec 2), Step 5 and MiniMax-M4 (Dec 4) were
  API-only or proprietary at launch; MiniMax-M4's weights were delayed for
  safety review (Sec. 1, Sec. 6).
- **Licences tightened at the top.** Z.ai MIT → GLM-5.3 License (security-review
  clause); MiniMax modified MIT → Community License; StepFun Apache 2.0 →
  commercial agreement; Kimi requires a separate deal above $20M hosted
  revenue. DeepSeek stayed MIT but its Dec 3 risk policy said it may withhold
  future frontier weights (Sec. 6, Sec. 9). Permissive small models
  (Qwen4-35B-A3B, GLM-5.3-Flash, Step 3.7 Flash) kept the open tier alive
  (Sec. 6).
- **Rising domestic chip use.** Export controls accelerated co-design with
  Huawei Ascend, Cambricon, T-Head and others: Z.ai reported GLM-Image trained
  entirely on Ascend (Jan 2026), DeepSeek reportedly ran V4.1-Flash inference on
  Ascend 950DT, and LongCat-2.5 used W4A4 on Chinese chips (Sec. 10.4, Sec.
  11.5). Caveat: frontier pre-training still leaned on Nvidia GPUs, with
  supply, yield and CUDA/CANN gaps; domestic tokens/s claims are vendor-reported
  (Sec. 11.8).
- **Regulation and distribution.** Public genAI services passed through filing
  and security assessment (6–8 months reported for LLM filing), with 1,112
  filed services counted (Sec. 10.3). Apple Intelligence launched in China
  calling Alibaba's Qwen on Dec 15 (Sec. 15.1).
- **Leads and lags.** Leads open-weight volume, cost and coding-price pressure;
  lags closed frontier capability and leading-edge compute. Watch US open-weight
  bills and whether domestic silicon reaches training (Sec. 25.3).

### 19.3 European Union: regulation-first, specialist builders

- **Regulation-first (EU AI Act).** Most rules and enforcement applied from
  **Aug 2, 2026**; the marking transition ended **Dec 2, 2026**; legacy GPAI
  models must comply by **Aug 2, 2027**; Annex III high-risk duties slipped to
  **Dec 2, 2027** under the Digital Omnibus on AI (Regulation (EU) 2026/1744)
  (Sec. 10.2). GPAI duties cover documentation, copyright policy and
  training-content summaries; models above 10^25 FLOPs face systemic-risk
  duties. Fines reach €15M or 3% of global turnover; the open-source carve-out
  skips documentation but not copyright or systemic-risk rules (Sec. 10.2).
- **Enforcement began, lightly.** The GPAI Code had 22 full signatories,
  including OpenAI, Anthropic, Google and Mistral; Meta refused and no major
  Chinese lab signed. RFIs went out from late August; no fine was published by
  Dec 15, 2026 (Sec. 10.2, Sec. 10.9).
- **Lighter on frontier labs.** No EU lab competed at the frontier or matched
  Chinese open flagships. Mistral kept Medium/Small open lines and specialised
  in audio/voice (Large 4 preview Oct 6; Voxtral 3 and Voice Agents Oct 20);
  Stability AI (UK, not EU) released Stable Audio 3, not a new open image model
  (Sec. 23.9, Sec. 23.11).
- **Research and copyright.** Europe contributed surveys, benchmarks and policy
  analysis on agentic AI and evaluation (Sec. 10, Sec. 21). Caveat: the
  document is US/China-centric, and the named 2026 agentic benchmarks
  (Mini-Frontier-Lab, FantasticML) are US-led consortia — Europe's footprint is
  likely undercounted, not absent (Sec. 2, Sec. 25.1). GEMA v OpenAI found
  memorisation and regurgitation infringed copyright and limited the TDM
  exception to analysis (appeal pending); the UK's March 18 report rejected a
  broad TDM exception after 11,520 responses (Sec. 10.5, Sec. 10.7). Compliance
  fixed costs favoured large labs and genuinely free licences (Sec. 10.8).
- **Leads and lags.** Leads regulatory structure and transparency; lags
  frontier labs, compute and open-weight scale (Sec. 10, Sec. 23.29).

### 19.4 Other regions and cross-cutting standards

- **Other regions.** Britain has no horizontal AI Act and no frontier lab;
  Canada's Cohere specialised in speech and enterprise RAG; India's IT Rules
  amendment requires labels and provenance for synthetic content; Korea's AI
  Basic Act covers high-impact AI with a one-year grace period; Japan's 2025 AI
  Promotion Act is soft-law; Singapore relies on voluntary frameworks; Brazil
  fast-tracked PL 2338/2023 without enacting it (Sec. 10.6, Sec. 10.7). None
  produced a 2026 frontier lab (Sec. 25.1).
- **Benchmarks and safety standards increasingly global.** The 2026 stack was
  cross-border: Artificial Analysis's Intelligence Index v5.0.2 for
  cost-per-point, Epoch's cyber index, the Simons Foundation's "fake universe"
  science tests at **NeurIPS 2026** (Dec 10–16; Claude Fable 5 and Opus 5.5
  solved about 75% of simulated worlds), and academic consortia —
  **Mini-Frontier-Lab** (Dec 6) and **FantasticML** (Dec 2) (Sec. 2, Sec. 3,
  Sec. 13, Sec. 21). Vendor scores were not independently reproduced at launch
  (Sec. 1).
- **Standards converge in rhetoric, not law.** The GPAI Code crossed US,
  European and specialist labs but not Meta or major Chinese labs; the US relied
  on voluntary EO 14409 and state rules; China on filing and private licences
  (Sec. 10.2, Sec. 10.8). Gated releases made independent safety testing
  uneven (Sec. 4).
- **Capital and export controls are the connective tissue.** US labs held the
  largest valuations (Anthropic near or above $1T after its Nov 19 listing;
  OpenAI reportedly raising at $1.25T), while Chinese labs led open output and
  domestic inference silicon (Sec. 14.3, Sec. 11.5). Talent flows are not
  measured directly (Sec. 25.1); US controls, Chinese weights and EU rules each
  shaped the others' choices (Sec. 10.4).

### 19.5 Implications and caveats

- **Three speeds, not three silos.** The US supplies frontier capacity and
  compute, China cheap open weights, the EU rules and research; each depends
  on the others' inputs and markets (Sec. 1, Sec. 6, Sec. 10, Sec. 14).
- **Adoption crosses blocs.** Apple Intelligence calling Qwen in China and US
  labs signing the EU GPAI Code show deployment geography differs from model
  origin (Sec. 15.1, Sec. 23.29).
- **Caveats.** "Dominant" counts releases, cost-per-task or attention, not
  quality; regional aggregates hide company variation; the EU is not wider
  Europe; several US instruments were proposals at the Dec 17 cutoff; vendor
  benchmarks remain unreproduced (Sec. 1, Sec. 10.9, Sec. 25.1).
- **Watch into 2027:** US open-weight legislation; the EU's delayed high-risk
  duties; whether Chinese flagship weights arrive; and whether domestic
  silicon reaches frontier training (Sec. 10.1, Sec. 10.2, Sec. 11.5).

<a id="s20"></a>
## 20. Timeline of key 2026 events

Chronological spine for Jan 1 – Dec 17, 2026 (Sec. 25.1); entries are dated milestones reported elsewhere in the document and cited to their source.

- **Threads:** API-first, weights later; cyber as a first-class gate; agentic, cost-aware evaluation (Sec. 1, Sec. 3, Sec. 4, Sec. 6).

### January 2026 — state rules and domestic silicon

- **Jan 1 — California SB 53:** developers above 10^26 FLOPs and $500M revenue must publish safety frameworks and report critical incidents in 15 days (Sec. 10.1).
- **January — Z.ai reports GLM-Image trained entirely on Huawei Ascend** (Sec. 10.4, Sec. 11.5).
- **Why:** compliance and supply-chain positioning; SAFE echoed the 10^26 trigger (Sec. 10.1).

### February 2026 — skills become a repository class

- **February — `mattpocock/skills` is created:** Markdown coding-agent skills, ~1,100 stars/day and ~348k stars by the December snapshot (Sec. 24.2).
- **Why:** coding-agent instruction packs became a distribution unit (Sec. 18.4).

### March 2026 — the API-first playbook appears

- **March — MiniMax begins the "API-first, weights later" pattern (M2.7)** (Sec. 1, Sec. 6, Sec. 23.19).
- **March — Xiaomi MiMo-V2-Pro:** the first proprietary Chinese flagship, tied to phones/IoT (Sec. 1, Sec. 23.26).
- **March — agents start 17% of pull requests** (Octoverse) (Sec. 18.7).
- **Why:** API-first preserved revenue and oversight before download; 17% is the baseline for September's >40% (Sec. 6, Sec. 18.7).

### April 2026 — a gap in the dated record

- **No standalone April launch, benchmark, court step or policy instrument is dated;** the month sits inside the Octoverse window ending Sep 30 and the data-deal tracker (Oct 2022–Nov 14, 2026).

### May 2026 — open audio and a Baidu flagship

- **May 9 — Baidu ERNIE 5.1** (Sec. 23.21).
- **May 17–20 — Stability SAME-L/SAME-S and Stable Audio 3:** Small 568M, Small SFX and Medium 2.3B open under the Community Licence; Large hosted-only (Sec. 23.11).
- **Why:** open audio advanced as Stability released no new open image model after SD 3.5 (Sec. 12.2).

### June 2026 — open recipes, delayed weights and a cyber review order

- **Jun 2 — Executive Order 14409:** a voluntary 30-day pre-release cyber review (Sec. 10.1).
- **June — NVIDIA Nemotron 3 Ultra (550B/55B, OpenMDW-1.1, weights + data + recipes):** hybrid Mamba-Transformer (Sec. 1, Sec. 6, Sec. 23.8).
- **June — MiniMax M3 with delayed weights** (Sec. 1, Sec. 6).
- **Why:** open recipes versus delayed weights were different kinds of "open" (Sec. 6).

### July 2026 — Kimi K3 shortens the delay; MCP updates

- **July — Moonshot Kimi K3 (weights ~11 days post-launch)** (Sec. 1, Sec. 6).
- **Jul 15 — China Order 21:** companion-AI disclosure, safeguards, minor mode, 2-hour reminders, security assessment/filing (Sec. 10.3).
- **Jul 28 — MCP updated 2026-07-28:** vendors' hosts, clients and servers could mix (Sec. 18.3).
- **Why:** weights could arrive in days; companion-AI rules ran ahead of Western agent law (Sec. 9.1).

### August 2026 — gated, delayed, multimodal; EU enforcement begins

- **August — Anthropic MHS preview:** model-agnostic driver layer for agents to discover and operate programmable devices (Sec. 8.2, Sec. 8.5).
- **August — GLM-5.3 (custom license, delayed weights):** 744B/40B, weights delayed from August to October under a security-review licence (Sec. 1, Sec. 6, Sec. 9.1).
- **August — Meta Muse Glimmer (30B dense, laptop-class)** and **Fable 5** (Sec. 23.2, Sec. 23.4).
- **Aug 2 — EU AI Act:** most rules and Article 50 apply; fines €15M or 3% of turnover; Meta refused the GPAI Code, no major Chinese lab signed (Sec. 10.2).
- **Why:** gating and delay were lab policy, the EU began enforcement, and MHS tied agents to physical safety (Sec. 8.5).

### September 2026 — the Western frontier resets

- **Sep 2 — Gemini 3.8 Flash** (Sec. 23.3).
- **Sep 3 — GPT-6 Astra, limited rollout** (Sec. 1, Sec. 23.1).
- **Sep 21 — Grok 4.7** (Sec. 1, Sec. 23.5).
- **Sep 22 — Claude Opus 5.5 (~40% below Opus 5) and GPT-6 Sol/Luna** (Sec. 1, Sec. 23.1, Sec. 23.2).
- **Sep 30 — Octoverse window ends:** agents start more than 40% of pull requests in September, up from 17% in March (Sec. 18.7, Sec. 24).
- **Why:** the closed frontier reset on pricing and tiers; no Western flagship opened weights (Sec. 1).

### October 2026 — global frontier, open cyber weights, a new index

- **Oct 7 — GPT-6 global + "Intelligent UI"** (Sec. 1, Sec. 23.1).
- **Oct 15 — Meta Muse Spark Open (816B/42B):** 1M context, runs on an Apple M5 Ultra via MLX (Sec. 1, Sec. 6, Sec. 23.4).
- **Oct 27 — Artificial Analysis Intelligence Index v5.0:** HLE replaced by HLE-Diamond, plus FrontierCode 2.0 and Terminal-Bench-Science (Sec. 16).
- **October — DeepSeek V4.1-Flash (MIT):** ~550B multimodal MoE, ~$0.86/task vs peers at $3–4; **GLM-5.3 weights** arrived after the August delay; **MiniMax M3.1 Flash** (~428B, community licence) (Sec. 1, Sec. 6, Sec. 14.1).
- **Why:** DeepSeek set the cost anchor, the leading open cyber model was licence-gated, and the index ruler moved (Sec. 3, Sec. 16).

### November 2026 — weights arrive, gating hardens, a lab lists

- **Nov 2 — Kimi K3.1 Pro weights (2.8T, top open model):** 2.8T/104B, 1M context, multimodal; MIT-style licence restricts commercial use and needs a deal above $20M hosted revenue (Sec. 1, Sec. 6).
- **Nov 4 — Tencent Hy4:** 770B, ~462GB at 4-bit, permissive (Sec. 6, Sec. 23.20).
- **Nov 9 — Fable 5.2 and Mythos 5.2:** same model; Mythos only for verified Cyber/Life Sciences organisations (Sec. 1, Sec. 4, Sec. 23.2).
- **Nov 10/12/18 — Gemini 4 Carbon GA, Hydrogen and Neon** (Sec. 1, Sec. 23.3).
- **Nov 16 — Qwen4 Max (proprietary)** (Sec. 1, Sec. 6, Sec. 23.17).
- **Nov 19 — Anthropic lists at $83**, first session $97.17, near $116 by Dec 10 (reported); **US Remote Access Rule effective** (Sec. 10.4, Sec. 14.3).
- **November — Meituan LongCat-2.5 (MIT):** 1.6T/~48B, native multimodal, W4A4 INT4 on Chinese chips; **Qwen3.8-Max base weights**; no day given for either (Sec. 6, Sec. 23.17, Sec. 23.25).
- **November — MCP/A2A ecosystem grows:** A2A 1.0 adds stateful task lifecycle and streaming (Sec. 18.3).
- **Why:** the top open Chinese flagship released weights while cyber-capable models stayed gated; a lab listed publicly (Sec. 4, Sec. 6).

### December 2026 — open-weight flood, agent benchmarks and two bills

- **Dec 1 — Amazon Ergo:** 1.1T/55B, custom Amazon Ergo Open Weight License, Amazon's first open-weight model (Sec. 1, Sec. 6, Sec. 23.7).
- **Dec 2 — GLM-5.4 API** (API-only); **FantasticML benchmark:** agents beat human SOTA on 45/48 ML tasks, headroom on 37/48 on depth (Sec. 2, Sec. 6).
- **Dec 2 — EU marking transition ends; SAFE AI Act draft.** **Dec 9 — TRACE Act (H.R. 11301) introduced, not passed** (Sec. 10.1, Sec. 10.2).
- **Dec 3 — DeepSeek risk-policy summary:** may withhold frontier weights in a risk area (Sec. 9.2).
- **Dec 4 — Qwen4-35B-A3B:** 35B/~3B active, 1M context, multimodal, Apache 2.0, ~24GB; 15+ of HF top 40; unsloth GGUF 31.9M downloads/30 days (Sec. 1, Sec. 6, Sec. 22.1).
- **Dec 4 — MiniMax-M4:** 2.74T/66B, proprietary, weights delayed for safety review, cyber restricted (Sec. 1, Sec. 4, Sec. 23.19).
- **Dec 6 — Mini-Frontier-Lab:** best agent (Fable 5.2 in Claude Code) reached the human-expert bar in 3.4% of trials; repeated its first approach ~5× more often than pivoted (Sec. 2).
- **Dec 7 — Ling-3.2-flash** (560B/25B, MIT, 1M context, native multimodal) (Sec. 6, Sec. 23.24).
- **Dec 10–16 — NeurIPS 2026 fake-universe science benchmark:** Fable 5 and Opus 5.5 solved ~75% of simulated worlds, struggled with extra dimensions or dark matter (Sec. 3, Sec. 13).
- **Dec 11 — GPT-6.3 Astra:** ~1.05M context, May 2026 cutoff, `low`–`max` effort, $8/$0.40/$40, native audio/video, 24-hour persistent mode; vendor-reported (Sec. 1, Sec. 23.1).
- **Dec 11 — Artificial Analysis open-weights report:** flagship weights arrive 10 days–3.5 weeks after launch, if at all (Sec. 1).
- **Dec 12/14 — DeepSeek V4.1-Flash-1214** (Dec 14 here; Dec 12 in Sec. 1 and Sec. 23.15): 550B MoE, MIT, ~$0.86/task, #1 HF trending (Sec. 6, Sec. 22.1, Sec. 23.15).
- **Dec 15 — Apple Intelligence + Qwen in China:** Siri calls Qwen via iOS/iPadOS/macOS 27.3 in the Dec 14–16 window; a hosted-API deal, not an open-weight handset model (Sec. 15.1, Sec. 23.17).
- **Dec 16 — Gemini Titanium:** cyber-only, vetted partner tier reported as Fairwind Beacon; vendor-reported cyber benchmark scores and 16% fewer tokens than Neon (Sec. 4, Sec. 23.3).
- **Dec 17 — cutoff:** no named catastrophic frontier-model incident; no AI Act fine by Dec 15; SAFE and TRACE still proposals (Sec. 9.5, Sec. 10.9, Sec. 25.1).
- **Why:** the open-weight flood, opposing research benchmarks, two US bills and the final gated model arrived together; proposals were not law (Sec. 2, Sec. 10.1).

### What the timeline shows

- **API-first and gating:** MiniMax M2.7 (March) began it; M3 (June), GLM-5.3 (August launch, October weights), Kimi K3 (July, ~11 days), K3.1 Pro (Nov 2), Qwen4 Max (Nov 16), GLM-5.4 (Dec 2) and MiniMax-M4 (Dec 4) followed; delays ran 10 days–3.5 weeks, if at all. Cyber gating ran through Titanium, Mythos 5.2, MAI Cyber 2 Flash, MiniMax-M4 and GLM-5.3's licence (Sec. 1, Sec. 4, Sec. 6, Sec. 9.1).
- **Openness bifurcated:** Qwen4-35B-A3B (Apache 2.0), GLM-5.3-Flash (MIT), Step 3.7 Flash (Apache 2.0) and DeepSeek (MIT) held the permissive tier while Kimi, GLM-5.3, Ergo and MiniMax used custom terms; one tracker counted 183 open-weight records, with 70–80% of Chinese-lab models open (Sec. 5, Sec. 6, Sec. 18.7).
- **Evaluation, agents and policy:** FantasticML's 45/48 win contrasted with Mini-Frontier-Lab's 3.4% expert-bar rate; neither equaled discovery; agents rose from 17% of pull requests (March) to >40% (September); CA SB 53, EO 14409, China Order 21, EU enforcement, the Remote Access Rule, SAFE and TRACE trace the policy year (Sec. 2, Sec. 3, Sec. 10, Sec. 16, Sec. 24).
- **Markets and incidents:** Anthropic's Nov 19 listing and the Dec 14 capex estimates shaped what could ship; no named catastrophic frontier-model incident appeared, and prompt-injection/rogue-action risks were flagged for 2027 (Sec. 9.5, Sec. 14.3–14.5).

### Caveats on date precision and coverage

- **Dates and coverage:** announcement or effective dates, not build dates. April has no standalone dated event, February is thin, and December is dense because snapshots (9–17 Dec) and year-end benchmarks cluster there (Sec. 25.1).
- **Conflicts flagged:** DeepSeek V4.1-Flash-1214 is Dec 14 here but Dec 12 in Sec. 1 and Sec. 23.15; Hy4 is second on Epoch's October cyber index in Sec. 1/6 but dated Nov 4 in Sec. 23.20; GLM-5.3 launches in August and releases weights in October.
- **Windows and snapshots:** NeurIPS is Dec 10–16, Apple's launch sits in the Dec 14–16 window, and HF/GitHub counts, valuations and capex held only in the 9–17 Dec window (Sec. 22.3, Sec. 24.1, Sec. 25.1).
- **Proposals and claims:** SAFE was a Dec 2 draft, TRACE was introduced Dec 9 but not passed, EO 14409 was voluntary, no AI Act fine was published by Dec 15, and benchmark/safety numbers were not independently reproduced at launch (Sec. 1, Sec. 3, Sec. 4, Sec. 10.9).
- **Absence of an incident is not a clean bill of health;** cutoff: Dec 17, 2026 (Sec. 9.5, Sec. 25.1).

<a id="s21"></a>
## 21. Sources

Provenance map: what each source is, its strengths and limits, and how claims were checked. Coverage runs Jan 1 – Dec 17, 2026 (Sec. 25.1); entries are grouped by type, not ranked, and all are used. This is a *map of what was reported*, not an independent lab evaluation.

### 21.1 How to read this section

- **Grouping:** primary/research, vendor, press/newsletters, trackers, surveys; one source can serve two groups — a launch post is primary for date and terms, vendor for a score.
- **Shorthand:** "Sec. N" is internal; arXiv IDs, tracker names and dates are identifiers, not links; no URL inferred.
- **No reproduction:** no benchmark rerun and no vendor claim re-measured; vendor-reported figures stay labelled.

### 21.2 Reliability tiers

| Tier | What sits here | Examples | Good for | Main limits |
|---|---|---|---|---|
| 1. Primary / hard to fake | Preprints, launch posts, licences, regulator/repo records | Mini-Frontier-Lab; FantasticML; arXiv:2609.04894; Titanium post | Dates, method, terms | Preprints not peer-reviewed; self-reported |
| 2. Independent evaluators | Indices, ledgers, consortium benchmarks | Artificial Analysis; AI Adoption; BlockWest; Simons/NeurIPS | Cross-vendor comparison, weights timing | Weighting is a choice; snapshots; gaps |
| 3. Vendor-reported | First-party benchmark, speed, efficiency, safety claims | Titanium post; AWS Builder Center | Scope, positioning | Advertising; gating blocks checks |
| 4. Press and newsletters | Reporting, roundups, policy commentary | The Decoder; Interconnects AI (Nathan Lambert) | Context, timing, synthesis | Secondary; selection bias |
| 5. Surveys and conceptual papers | Reviews, taxonomy, framing | Springer surveys; arXiv:2609.04894 | Definitions, history, framing | Publication lag; not a 2026 log |

- **Tier overlap:** a launch post is tier 1 for the announcement, tier 3 for "it scores X"; read the claim, not the publication.

### 21.3 Primary and research sources

- **Artificial Analysis — Intelligence Index v5.0.2; open-weights tracking (Dec 11, 2026).** Independent index/tracker for cost-per-point (Sec. 3, Sec. 16) and release lag/ranking (Sec. 1, Sec. 6).
  - **Good:** Chinese flagship weights roughly 10 days to 3.5 weeks post-launch, if at all; Kimi K3.1 Pro top open model.
  - **Limits:** fixed-weight composite (Sec. 16); Dec 11 snapshot misses Titanium (Dec 16); open-only; capability per cost, not safety.

- **Meta FAIR / Stanford / UC Berkeley / Princeton / UW — "Mini-Frontier-Lab" (Dec 2026, arXiv:2612.17333).** Multi-institution benchmark for open-ended AI-research versus a human-expert bar, not an answer key; released Dec 6, 2026 (Sec. 2).
  - **Good:** expert-bar framing; Fable 5.2 in Claude Code reached the bar in only 3.4% of trials; agents repeated their first approach ~5× more than they pivoted.
  - **Limits:** 3.4% is trial-level, not a task pass rate (Sec. 2); harness and effort matter; measures harnessed research work, not autonomous discovery.

- **FantasticML consortium — arXiv:2612.03329 (Dec 2, 2026).** Multi-institution benchmark, 48 ML research tasks (Sec. 2).
  - **Good:** breadth versus depth: 45 of 48 tasks at SOTA, but headroom flagged on 37 of 48 on depth and reliability.
  - **Limits:** scoped, machine-checkable tasks; SOTA is not durable novel research; breadth can mask shallow understanding (Sec. 13).

- **arXiv:2609.04894 — "From Language Models to World-Acting Systems" (Sep 4, 2026).** Conceptual paper on models that act in and on the world, not just chat.
  - **Good:** framing for agents, tool use and world-acting systems; definitions and motivation.
  - **Limits:** not a product record or measurement; not evidence for 2026 events.

- **Simons Foundation / NeurIPS 2026 fake-universe science benchmark.** Science-reasoning tests at NeurIPS 2026 (Dec 10–16), sourced to the Simons Foundation: simulated scientific worlds where models propose hypotheses, design experiments and revise theories (Sec. 3, Sec. 9.4).
  - **Good:** confirmation-bias evidence; Fable 5 and Opus 5.5 solved about 75% of simulated worlds; struggled with extra dimensions and dark-matter physics.
  - **Limits:** designed worlds with unambiguous ground truth: success measures clean-feedback experiment design, not real problem choice or messy data; workshop-reported, unreproduced (Sec. 13).

- **Springer surveys on agentic AI (2026): Discover AI; Cognitive Computation; Archives of Computational Methods in Engineering.** Peer-reviewed survey literature across three venues.
  - **Good:** definitions, taxonomy, historical framing.
  - **Limits:** publication lag — a 2026 survey may describe 2024–25 systems; broad, not vendor-specific; framing, not this year's events.

### 21.4 Vendor and first-party sources

- **Google Gemini Titanium launch post (Dec 16, 2026).** First-party announcement for a cyber-only frontier model, not mainstream Gemini, restricted to a vetted partner tier reported as Fairwind Beacon (Sec. 4, Sec. 23.3).
  - **Good:** date, access model, scope and vendor-reported cyber-benchmark figures (Sec. 23.3).
  - **Limits:** figures are vendor-reported; the partner tier limits independent testing; gating complicates comparison with open weights (Sec. 3).

- **AWS Builder Center — "The AI Shift of 2026: From Chatbots to Intelligent Systems" (Sep 29, 2026).** Practitioner-oriented post on the shift from chat interfaces to agentic systems.
  - **Good:** adoption narrative and enterprise framing; a September 2026 marker.
  - **Limits:** platform-vendor perspective; not a measurement of adoption or capability.

### 21.5 Press and newsletters

- **The Decoder — MiniMax M4 (Dec 5, 2026).** Press report. **Good:** timing and context; the timeline lists MiniMax-M4 on Dec 4 (Sec. 20), a one-day launch-versus-coverage gap to verify against primary material. **Limits:** secondary; may lean on vendor materials; thin technical detail.
- **Interconnects AI — Nathan Lambert, open-model roundup (Dec 2026).** Expert newsletter; also cited Dec 14 calling the December US open-weight proposals the biggest anti-open-source regulatory wave in years (Sec. 10.1, Sec. 19.1). **Good:** orientation, synthesis, policy framing, what to check next. **Limits:** analysis and opinion, not primary data; open-model selection focus; verify dates and numbers.

### 21.6 Trackers and ledgers

- **AI Adoption open-weight release tracker (aiadoption.org).** **Good:** release dates, licence changes and whether weights actually shipped; useful against announcements that promise weights later. **Limits:** "open-weight" definitions vary (weights-only versus weights plus data and recipes); coverage can miss gated or delayed releases; snapshot date matters.
- **BlockWest open-weight ledger (Dec 14, 2026).** Fixed-date ledger snapshot. **Good:** cross-checking release timing and licence terms against the tracker. **Limits:** excludes later December items; records what it recorded, not why a lab delayed weights.
- **Tracker method:** reconcile rows against vendor posts and model cards; prefer the primary page; record discrepancies.

### 21.7 How claims were cross-checked

- **Date-window triage:** every item is checked against Jan 1 – Dec 17, 2026; late figures hold only in the 9–17 Dec snapshot (Sec. 25.1).
- **Primary-first:** dates, licences and access tiers go to launch posts, model cards, preprints or regulator texts; trackers and press corroborate.
- **Two-source rule:** benchmark and price claims are triangulated where possible (index, vendor post, ledger or preprint), read with model, effort, harness, pass@k or trial count, cost budget and date (Sec. 3), and labelled vendor-reported when only the vendor exists.
- **Conflict handling:** disagreements stay caveats — e.g. Dec 4 timeline versus Dec 5 MiniMax M4 coverage (Sec. 20); gated access makes benchmarks non-reproducible (Sec. 3).
- **No silent upgrades:** press is not promoted to primary without a first-party check; vendor figures are not called verified.

### 21.8 Date windows and snapshot caveat

- **Cutoff:** Dec 17, 2026; later versions of preprints, licences or tracker rows are outside.
- **Snapshot dates differ:** Artificial Analysis Dec 11; BlockWest Dec 14; The Decoder Dec 5; Google Titanium Dec 16; FantasticML Dec 2; Mini-Frontier-Lab Dec 6 (Sec. 2); AWS Sep 29; arXiv:2609.04894 Sep 4.
- **Late-December numbers move fastest:** stars, downloads, prices and rankings are 9–17 Dec snapshots (Sec. 25.1): attention at a date, not a steady state.
- **Source lag:** surveys trail the frontier; trackers and posts change; do not compare a Dec 11 index snapshot with a Dec 16 launch as if simultaneous.

### 21.9 How to verify a claim

1. [**Find the claim** and note its section and attached date.](#s1)
2. [**Go primary:** launch post or model card for facts and terms, preprint for method, regulator text for legal facts.](#s2)
3. [**Check benchmark context:** model, effort, harness, pass@k or trial count, cost budget and date (Sec. 3).](#s3)
4. [**Check weights:** licence, repository and actual availability; separate weights-only from weights plus data and recipes.](#s4)
5. [**Cross-read one independent source:** Artificial Analysis, a ledger or consortium preprint; note disagreements rather than resolving by preference.](#s5)
6. [**Confirm window and downgrade:** sources after Dec 17 or after their snapshot are later updates; press-only numbers are secondary, vendor-only "vendor-reported".](#s6)

### 21.10 Coverage limits and biases

- **Geography:** English-language and US/China-centric; EU, India, Japan, Korea, LatAm and Africa are thinner (Sec. 19).
- **Release-note and attention bias:** announcements over-represent quiet use, failures and maintenance (Sec. 25.1); stars and "top" lists measure attention, not quality or deployment (Sec. 22, Sec. 24).
- **Gated access:** Titanium's partner tier, Mythos 5.2's verified-organisation access and delayed MiniMax weights made benchmarking unequal (Sec. 3, Sec. 4).
- **No source is an audit:** triangulation reduces error; it does not make a compilation an independent evaluation.

- **Bottom line:** use tier 1 for facts and terms, tier 2 for comparison, tier 3 for what a vendor claims, tier 4 for orientation, tier 5 for framing. Where they disagree, keep the disagreement visible and label the source.

<a id="s22"></a>
## 22. Top 50+ things that exploded or went viral on Hugging Face

Hugging Face ranks repositories by a **trending score** that rewards recent
likes and downloads. It is a measure of *attention*, not quality: a
quantised copy of a popular model often outranks the original. The table
below is the **top 40** from HF's trending list on **2026-12-16 07:04 UTC**
(30-day downloads and likes as reported then), followed by ~13 more that
went viral around it (late Nov – mid Dec 2026).

Hugging Face was the year's de facto distribution layer for open-weight
models. A release could have a paper, a licence and a vendor blog, but it
"existed" for most local users only when it appeared as a repository with a
downloadable checkpoint, a task tag and a model card. Trending was the
discovery surface for that layer: the first place labs, quantisers,
fine-tuners, runtime maintainers and hobbyists looked to see what was moving.
That made the trending list a useful but biased census of the open ecosystem
— it captured what people clicked, liked and pulled, not what they benchmarked,
audited or deployed at scale (Sec. 1, Sec. 5, Sec. 6, Sec. 17).

This section does four things:

- **Records the snapshot.** It reproduces the top 40 in HF's order with the
  likes, 30-day download counts and licence labels as reported at
  2026-12-16 07:04 UTC, then preserves the ~13 nearby viral releases.
- **Explains the counts.** It sets out what trending, likes, 30-day downloads,
  task tags and licence metadata each measure, and the ways each can be
  distorted.
- **Explains the families.** It shows how one Apache-2.0 model,
  **Qwen4-35B-A3B**, generated most of the table through GGUF, FP8,
  "uncensored", abliterated, distilled and fine-tuned derivatives, and how
  DeepSeek V4.1-Flash, Ideogram 4.6, LTX-2.5 and the smaller multimodal,
  audio, robotics, SVG and 3D entries fitted alongside it.
- **Adds reading rules.** It compares HF with GitHub stars (Sec. 24) and API
  releases, and gives caveats for anyone tempted to treat a download count as
  a quality or adoption score.

### How Hugging Face counts: trending, likes and downloads

Hugging Face exposes several public signals per model repository. They are
often quoted as if they were interchangeable; they are not.

| Signal | What it is | Window | What it rewards | Main distortion |
|---|---|---|---|---|
| Trending score | A ranking derived from recent likes and downloads, with recency favoured | Rolling, days | Velocity and burstiness | A new quant of a hot base can outrank the original; a single viral post can dominate |
| Likes | One-click appreciation | Cumulative | Excitement, trust in the author, bookmarking | Cheap to give; can run far ahead of actual use |
| Downloads | Repository pulls as counted by HF | 30-day rolling in the snapshot | Utility, automation, repeated local runs | CI, bots, mirrors, retries and multi-file quant repos inflate it |
| Pipeline tag | The task label attached by the uploader (e.g. `image-text-to-text`) | Repo metadata | Discoverability and filtering | Can be stale, broad or mismatched to what the repo actually does |
| Licence label | The licence string in repo metadata | Repo metadata | Legal signal | "custom" and "not stated" need a model-card read; metadata is not a legal audit |
| Author | The org or user namespace | Repo metadata | Trust and provenance | Mirrors, re-uploads and unattributed derivatives reuse famous base names |

The mechanics behind the score matter more than the exact formula, which HF
does not keep fixed. Trending is **velocity-weighted**: a repo that gains
likes and downloads quickly ranks above a repo with a larger historical total
but a flat week. That is why an "uncensored" GGUF uploaded days after a base
model can sit above the base, why a Comfy-formatted image model can beat its
unwrapped sibling, and why a model can top the list one week and vanish the
next. The list is a pulse, not a league table.

Three habits make the numbers easier to read correctly:

- **Treat likes as intent and downloads as pulls, not users.** A like is one
  click on the model page. A download can be a person, an automated pipeline,
  a runtime checking for updates, a mirror, a benchmark harness or a retry.
  Neither maps one-to-one to active users, and neither measures answer
  quality.
- **Compare like with like.** A 30-day download figure for a 30B-A3B model at
  4-bit is not comparable to the same figure for a 1T-parameter checkpoint,
  a gated model or an API-only release that has no HF repository at all.
  Size, gating and modality all change who can pull it and how often.
- **Read the licence string, then the card.** `Apache-2.0` and `MIT` are
  standard signals; `custom` can range from permissive research to
  non-commercial or acceptable-use; `not stated` means exactly that. Labels
  are shown as reported, not as a legal conclusion (Sec. 4, Sec. 6).

HF also holds back repositories with **more than 100 likes but fewer than one
download per 10 likes after three days** — a guard against like-farming and
pure hype. It filters obvious gaming but does not turn likes into usage or
stop automated pull inflation. Snapshot times also differ: Sec. 23.15 quotes
3.3K likes and 44.5K downloads for DeepSeek V4.1-Flash "within days" against
the table's 2,960/22K. Date and source matter as much as the number.

### 22.1 Top 40 trending models (HF order, Dec 16, 2026)

| # | Model | Author | Task | Likes | 30-day DL | Licence |
|---|-------|--------|------|-------|-----------|---------|
| 1 | DeepSeek-V4.1-Flash-1214 | deepseek-ai | image-text-to-text | 2,960 | 22K | MIT |
| 2 | Qwen4-35B-A3B | Qwen | image-text-to-text | 9,997 | 332K | Apache-2.0 |
| 3 | Qwen4-35B-A3B-Uncensored-GGUF | AtomicChat | image-text-to-text | 3,892 | 12.1M | Apache-2.0 |
| 4 | Ideogram-4.6-dev | ideogram-ai | image-to-image | 1,238 | 7,989 | custom |
| 5 | Qwen4-35B-A3B-GSQ-RCO-GGUF | ISTA-DASLab | image-text-to-text | 2,301 | 4.77M | Apache-2.0 |
| 6 | Qwen4-35B-A3B-GGUF | unsloth | image-text-to-text | 4,062 | 31.9M | Apache-2.0 |
| 7 | ACE-Music-V1-Flash | ACE-Music | text-to-audio | 898 | 6,745 | custom |
| 8 | Nanbeige4.3-3B | Nanbeige | text-generation | 1,610 | 14.8K | Apache-2.0 |
| 9 | Ideogram-4.6-dev-Comfy | ideogram-ai | image-to-image | 1,067 | 384K | custom |
| 10 | Swift-Qwen4-35B-A3B | ukisai | image-text-to-text | 590 | 4,050 | Apache-2.0 |
| 11 | Dexter-1-0.8B | SteelmanLabs | robotics (VLA, computer use) | 511 | 1,572 | Apache-2.0 |
| 12 | Inkling-2-Mini-Base | thinkingmachines | image-text-to-text | 466 | 5,783 | Apache-2.0 |
| 13 | LTX-2.5 | Lightricks | image-to-video | 15.8K | 3.3M | custom |
| 14 | clef-2 | Cloudflare | image-text-to-text (decision model) | 420 | 2,170 | Apache-2.0 |
| 15 | cohere-transcribe-2.0 | CohereLabs | speech recognition | 1,110 | 33.3K | Apache-2.0 |
| 16 | magenta-realtime-3 | google | audio-to-audio | 601 | 19.5K | CC-BY-4.0 |
| 17 | Bilge-9B-base | BILGEM-AI | text-generation | 558 | 5,710 | custom |
| 18 | universal-brain-base | facebook | (no task tag) | 505 | 44.5K | CC-BY-NC-4.0 |
| 19 | Qwen4-35B-A3B-abliterated-UD-GGUF | SC117 | image-text-to-text | 1,332 | 6.74M | Apache-2.0 |
| 20 | Unlimited-SVG | baidu | image-text-to-text (SVG gen) | 3,386 | 44.1K | MIT |
| 21 | grog3d | facebook | image-to-3d | 422 | 746 | FAIR non-commercial |
| 22 | Qwen4-35B-A3B-Cyber-GGUF | sergiogmn | image-text-to-text | 607 | 1.24M | Apache-2.0 |
| 23 | DeepSeek-V4.1-Flash-1214-GGUF | unsloth | image-text-to-text | 282 | 32.5K | MIT |
| 24 | Qwen4-35B-A3B-Strata | strata-engine | text-generation | 1,154 | 2.02M | Apache-2.0 |
| 25 | DeepSeek-V4.1-Flash-1214-Uncensored | OpenUncensored | image-text-to-text (763B) | 410 | 1,966 | MIT |
| 26 | Inkling-2-Mini | thinkingmachines | image-text-to-text (26.4B) | 4,522 | 5K | Apache-2.0 |
| 27 | Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB | shinmegamiboson | text-generation (10.6GB quant) | 422 | 108K | not stated |
| 28 | Qwen4-35B-A3B-Basalt | jesdga | (no task tag) | 881 | 4.16M | Apache-2.0 |
| 29 | Huihui-Qwen4-35B-A3B-abliterated-GGUF | huihui-ai | image-text-to-text | 487 | 1.66M | Apache-2.0 |
| 30 | DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | AtomicChat | text-generation | 359 | 20.8K | MIT |
| 31 | Ergo | Amazon-FMR | text-generation (1.1T/55B, 1106B) | 3,278 | 58.7K | custom |
| 32 | Nanbeige4.3-3B-GGUF | Nanbeige | text-generation | 381 | 151K | Apache-2.0 |
| 33 | realtime1-mini-thinker | fishaudio | audio-text-to-text (36.2B) | 218 | 638 | custom |
| 34 | sam3 | facebook | mask generation (86M) | 8,804 | 1.18M | custom |
| 35 | Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | ukisai | image-text-to-text | 265 | 253K | Apache-2.0 |
| 36 | Qwen4-35B-A3B-abliterated-GGUF | orcarouter | text-generation | 1,767 | 467K | Apache-2.0 |
| 37 | theta-3B | weightspacelabs | other | 540 | 4,381 | MIT |
| 38 | Direct3D-v3 | Comfy-Org | image-to-3d | 283 | 35K | MIT |
| 39 | Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | banyohavlusu23 | text-generation | 274 | 15K | Apache-2.0 |
| 40 | Gemma-4-31B-Persona-Voice-GGUF | ego-ai | text-generation | 266 | 106K | Apache-2.0 |

#### 22.1.1 The snapshot at a glance

A few properties of the table are worth naming before reading row by row:

- **One family dominates the download column.** Summing the rounded 30-day
  download figures gives roughly **71M** pulls across the 40 rows; repositories
  whose names contain **Qwen4-35B-A3B** account for roughly **66M**, or about
  **92%** of that total. The unsloth GGUF alone (31.9M) plus AtomicChat's
  uncensored GGUF (12.1M) are about 44M, well over half the table's pulls.
- **The likes column tells a different story.** Qwen4-35B-A3B itself leads
  the text/multimodal chat rows with 9,997 likes, though LTX-2.5 (15.8K),
  sam3 (8,804) and Inkling-2-Mini (4,522) show high liking outside chat,
  and several far more downloaded Qwen derivatives have fewer likes. Likes
  follow page visits and community interest; downloads follow local-running
  utility.
- **Derivatives outnumber originals.** Of the 40 rows, only a handful are
  first-party checkpoints from the lab that made the base model (DeepSeek,
  Qwen base, Ideogram, Nanbeige, LTX, Cohere, Google, Cloudflare, Baidu, Meta,
  Amazon); the rest are quantisations, "uncensored"/abliterated variants,
  fine-tunes or repackagings.
- **Modalities are broad.** `image-text-to-text` is the largest tag because
  multimodal chat models dominate, but the list also includes image editing,
  video, audio, music, speech, 3D, robotics, SVG, mask generation and a
  no-task-tag "universal brain".
- **Licences are mostly permissive, but not uniformly.** The labels split
  roughly as follows:

| Licence label in the top 40 | Rows | Examples | What it signalled |
|---|---|---|---|
| Apache-2.0 | 21 | Qwen4 base and most GGUF derivatives; Nanbeige; Inkling; cohere-transcribe; clef-2 | Permissive base; derivatives can keep the label, but the base terms still apply |
| MIT | 7 | DeepSeek V4.1-Flash; Unlimited-SVG; theta-3B; Direct3D-v3 | Permissive, including DeepSeek's flagship exception |
| custom | 8 | Ideogram 4.6 dev/Comfy; ACE-Music; LTX-2.5; Bilge-9B; Ergo; realtime1; sam3 | Needs a model-card read; may be research, revenue-gated or use-restricted |
| CC-BY-4.0 | 1 | magenta-realtime-3 | Attribution required; permissive for most use |
| CC-BY-NC-4.0 | 1 | universal-brain-base | Non-commercial restriction |
| FAIR non-commercial | 1 | grog3d | Meta research/non-commercial terms |
| not stated | 1 | LookAtMyQuant quant | No usable licence signal in metadata; provenance gap |

#### 22.1.2 Extended notes on the top 40

The table below adds class, provenance and reading notes to each row. "Metadata
only" means the snapshot gives the author, task tag, likes, downloads and
licence but no independent model-card detail in this document's source set;
it is a signal to verify before use, not a claim that nothing else is known.

| # | Entry | Class | Notes on why it is here and how to read it |
|---|---|---|---|
| 1 | DeepSeek-V4.1-Flash-1214 | Flagship checkpoint (MIT) | Mid-Dec checkpoint of the year's permissive flagship MoE, top of HF trending shortly after release; the company section quotes 3.3K likes and 44.5K downloads "within days", the snapshot shows 2,960/22K because counters and snapshot times differ (Sec. 23.15) |
| 2 | Qwen4-35B-A3B | Official base model | The year's most viral open model; 35B total / ~3B active, 20B n-gram embedding, native 1M context, multimodal, ~24GB at 4-bit; the 9,997 likes are the table's highest for a base LLM, while 332K downloads are modest next to its own derivatives (Sec. 6, Sec. 17) |
| 3 | Qwen4-35B-A3B-Uncensored-GGUF | Community uncensored GGUF | 12.1M downloads make it the second-largest pull count in the table; "Uncensored" is a repo label, not a verified safety property, and Apache-2.0 metadata does not erase the base licence's terms (Sec. 22.8) |
| 4 | Ideogram-4.6-dev | Image editing, dev release | 1,238 likes but only 7,989 downloads: high interest, low local pull relative to packaged builds; custom licence rather than OSI (Sec. 12.2) |
| 5 | Qwen4-35B-A3B-GSQ-RCO-GGUF | Quantised GGUF (ISTA-DASLab) | 4.77M downloads; GSQ-RCO is a community/research quantisation recipe label; popularity shows how quantification recipes themselves become a discovery surface (Sec. 17.3) |
| 6 | Qwen4-35B-A3B-GGUF | Quantised GGUF (unsloth) | 31.9M downloads in 30 days, an outlier by ~3x; the single clearest example of a derivative outrunning the official checkpoint (Sec. 5, Sec. 17) |
| 7 | ACE-Music-V1-Flash | Text-to-audio / music | 898 likes, 6,745 downloads; custom licence; part of the broad modality spread (Sec. 12.5) |
| 8 | Nanbeige4.3-3B | Small text model | Apache-2.0 3B with 1,610 likes; original pattern list identifies it as a looped-Transformer design and a small/novel-architecture traction case (Sec. 22.3) |
| 9 | Ideogram-4.6-dev-Comfy | Comfy-packaged image model | 384K downloads versus 7,989 for the dev repo: packaging for a local workflow can multiply pulls by ~48x without more likes (1,067 vs 1,238) (Sec. 12.7) |
| 10 | Swift-Qwen4-35B-A3B | Qwen4 fine-tune (ukisai) | 590 likes, 4,050 downloads; small but indicative of the long tail of named Qwen4 variants |
| 11 | Dexter-1-0.8B | Robotics VLA / computer use | Sub-1B vision-language-action model, Apache-2.0; 511 likes but only 1,572 downloads — niche hardware and a small absolute pull count (Sec. 17.5) |
| 12 | Inkling-2-Mini-Base | Looped-transformer base | Thinking Machines' base checkpoint, 466 likes, 5,783 downloads; the Base repo and the tuned Mini repo both trend, showing demand for inspectable pretraining artifacts (Sec. 7.3.7) |
| 13 | LTX-2.5 | Image-to-video | Top video entry: 15.8K likes and 3.3M downloads; custom licence; likes-per-download ratio is far lower than a local LLM's because video runs are heavier and often hosted or demonstrated (Sec. 12.3) |
| 14 | clef-2 | Decision model (Cloudflare) | Qwen4-MoE-based edge/agent-routing "decision model", Apache-2.0; 420 likes, 2,170 downloads; a new entrant whose framing (decision, not chat) is notable (Sec. 23.14) |
| 15 | cohere-transcribe-2.0 | Speech recognition | 2.15B, Apache-2.0, 1,110 likes and 33.3K downloads/30d; one of the top trending speech repos and a rare permissive enterprise-lab release (Sec. 23.10) |
| 16 | magenta-realtime-3 | Audio-to-audio (Google) | 601 likes, 19.5K downloads, CC-BY-4.0; real-time audio transformation, openly licensed despite Google's hosted frontier (Sec. 12.4) |
| 17 | Bilge-9B-base | Text base (custom) | 558 likes, 5,710 downloads; custom licence; metadata-only details beyond the table |
| 18 | universal-brain-base | Tiny model (Meta) | ~13M parameters per Sec. 23.4, no task tag, CC-BY-NC-4.0; 505 likes but 44.5K downloads — a tiny research artifact that is cheap to pull and may be used in experiments/CI (Sec. 23.4) |
| 19 | Qwen4-35B-A3B-abliterated-UD-GGUF | Abliterated quant | 6.74M downloads; "abliterated" signals refusal-direction removal and "UD" a community quant label; metadata says Apache-2.0 but the variant's behaviour and safety are not audited here (Sec. 22.8) |
| 20 | Unlimited-SVG | Image-to-SVG (Baidu) | 3,386 likes, 44.1K downloads, MIT; vector-graphics generation is a narrow task that still drew broad liking (Sec. 23.21) |
| 21 | grog3d | Image-to-3D (Meta) | 422 likes, 746 downloads, FAIR non-commercial; small pull count reflects 3D tooling and licence limits (Sec. 23.4) |
| 22 | Qwen4-35B-A3B-Cyber-GGUF | Cyber-oriented quant | 607 likes, 1.24M downloads; "Cyber" is a repo positioning/fine-tune label; dual-use security variants were a 2026 theme but this document does not benchmark it (Sec. 4) |
| 23 | DeepSeek-V4.1-Flash-1214-GGUF | Quantised flagship (unsloth) | 32.5K downloads, only ~1.5x the base's 22K, unlike Qwen's 96x; larger MoE and newer release mean less day-one local conversion in this window |
| 24 | Qwen4-35B-A3B-Strata | Community variant (strata-engine) | 1,154 likes, 2.02M downloads; tagged text-generation though the base is multimodal — task tags drift in derivatives |
| 25 | DeepSeek-V4.1-Flash-1214-Uncensored | Uncensored derivative | OpenUncensored labels it 763B; the base is documented as ~550B MoE (Sec. 6), so the parameter label is repo-reported and may include additional components or be stale — verify before sizing hardware |
| 26 | Inkling-2-Mini | Looped multimodal model | 26.4B total / 3.4B active looped transformer per Sec. 6; 4,522 likes but only 5K downloads: strong likes-to-download ratio, plausibly because laptop users pull a quantised build or wait for runtime support |
| 27 | Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB | Quantised Qwen4 | A 10.6GB quant build; 422 likes, 108K downloads; licence "not stated" — the clearest metadata gap in the table |
| 28 | Qwen4-35B-A3B-Basalt | Community variant (jesdga) | 881 likes, 4.16M downloads; no task tag, another example of tags not keeping up with derivative naming |
| 29 | Huihui-Qwen4-35B-A3B-abliterated-GGUF | Abliterated GGUF (huihui-ai) | 487 likes, 1.66M downloads; huihui-ai became a recognisable brand for abliterated releases across model families |
| 30 | DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | Uncensored quant (AtomicChat) | 359 likes, 20.8K downloads; combines two derivative labels (uncensored + GSQ-RCO) and is tagged text-generation, not image-text-to-text |
| 31 | Ergo | Amazon's first open-weight model | 1.1T / 55B, labelled 1106B in the HF metadata; 3,278 likes, 58.7K downloads, custom Amazon Ergo Open Weight License; strong launch attention but not a local-laptop pull (Sec. 6, Sec. 23.7) |
| 32 | Nanbeige4.3-3B-GGUF | Quantised Nanbeige | 381 likes but 151K downloads — ~10x the base's 14.8K; a compact model plus GGUF is exactly the local-use pattern |
| 33 | realtime1-mini-thinker | Audio-text-to-text (fishaudio) | 36.2B, custom licence, 218 likes, 638 downloads; specialist real-time audio reasoning, low absolute pull |
| 34 | sam3 | Mask generation (Meta) | 86M SAM 3 segmentation model, custom licence; 8,804 likes and 1.18M downloads — a vision utility with broad pipeline use (Sec. 23.4) |
| 35 | Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | Quantised Swift variant | 265 likes, 253K downloads; combining a community fine-tune with a quant recovers local use |
| 36 | Qwen4-35B-A3B-abliterated-GGUF | Abliterated GGUF (orcarouter) | 1,767 likes, 467K downloads; one of several abliterated repos with different author brands and quant recipes |
| 37 | theta-3B | Novel/small model (MIT) | 540 likes, 4,381 downloads, "other" task tag; original pattern list groups it with small/loop/novel architectures (Sec. 22.3) |
| 38 | Direct3D-v3 | Image-to-3D (Comfy-Org) | 283 likes, 35K downloads, MIT; Comfy packaging again lifts local pulls for a 3D tool |
| 39 | Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | Distilled/coding GGUF | 274 likes, 15K downloads; name signals distillation from the "Fable 5" coding line into a Qwen4 student, a cross-lab derivative pattern |
| 40 | Gemma-4-31B-Persona-Voice-GGUF | Persona/voice GGUF | 266 likes, 106K downloads, Apache-2.0; shows Gemma still supplying a local derivative base alongside Qwen4 |

### 22.2 Also exploded / went viral (late Nov – mid Dec 2026)

| # | Model | Author | Why it went viral |
|---|-------|--------|-------------------|
| 41 | Kimi K3.1 Pro | Moonshot AI | 2.8T total / 104B active, 1M ctx, multimodal; top open model on Artificial Analysis; weights shipped Nov 2 after API-first launch |
| 42 | GLM-5.3 | Z.ai | 744B / 40B; top open model on Epoch cyber index; custom MIT-like license with security-review clause |
| 43 | MiniMax-M3.1-Flash | MiniMax | ~428B multimodal; community-licensed; flagship weights delayed for safety review |
| 44 | LongCat-2.5 | Meituan | 1.6T / ~48B, MIT, native multimodal for agents; W4A4 INT4 on Chinese chips |
| 45 | Ling-3.2-flash | Ant inclusionAI | 560B / 25B, MIT, 1M context, native multimodal |
| 46 | Qwen4-35B-A3B-FP8 | Qwen | official FP8 build of the year's most-hyped open model |
| 47 | Nemotron 3 Ultra | NVIDIA | 550B / 55B, OpenMDW-1.1; weights + training data + recipes released; hybrid Mamba-Transformer |
| 48 | Muse Spark Open / Muse Glimmer | Meta | 816B/42B and 30B dense (laptop-class); Meta's stronger Muse models stay closed |
| 49 | PaddleOCR-VL-1.8 | PaddlePaddle | Apache-2.0 OCR/VL model with ~63K monthly downloads; steady trending |
| 50 | Kandinsky-ImageSR-2.0 | kandinskylab | MIT image super-resolution; ~14K monthly downloads, 1.5K likes |
| 51 | MedGemma 2 / CellGemma | Google | open-weight medical/biology models; CellGemma predicts cell responses to drugs |
| 52 | ETA0-27B | Shanghai Innovation Institute | open-weight embodied-agent model (Dec 13) |
| 53 | Molmo 3 (4B / 8B) | Ai2 | weights + data + code released; runs on a Mac via Ollama |

### 22.3 Patterns in what went viral

- **One model dominated:** Qwen4-35B-A3B spawned 15+ of the top 40 entries
  (GGUF, FP8, uncensored, abliterated, distilled, quantised, fine-tunes).
  Its unsloth GGUF hit **31.9M downloads in 30 days** — an outlier by ~3x.
- **Quantised copies trend as hard as originals:** GGUF repos by unsloth,
  ISTA-DASLab, AtomicChat, etc. drive huge download counts because they are
  what people actually run locally.
- **"Uncensored"/"abliterated" derivatives** are a recurring viral class
  (Qwen4 and DeepSeek variants).
- **Diversity of modalities:** image editing (Ideogram 4.6), music
  (ACE-Music), video (LTX-2.5), 3D (grog3d, Direct3D-v3), robotics
  (Dexter-1), speech (cohere-transcribe, magenta-realtime), SVG (Baidu
  Unlimited-SVG), and a 13M-parameter "universal brain" (facebook).
- **Small/loop/novel architectures** got traction: Nanbeige4.3-3B (Looped
  Transformer), Inkling-2-Mini (26.4B/3.4B looped), theta-3B.
- **New entrants:** Amazon's Ergo (first Amazon open-weight model),
  Cloudflare's clef-2 (a Qwen4-MoE-based decision model), and
  Thinking Machines' Inkling.
- **Caveat from the tracker:** trending ≠ quality — conversion repos
  outrank originals, API-only models look quieter, and likes can outpace
  actual use (the site holds back repos with >100 likes but <1 download
  per 10 likes after 3 days).

Seven further patterns explain the same table without relying on quality
judgements:

- **Packaging is a multiplier.** The clearest controlled comparison is
  Ideogram 4.6: the dev repo drew 7,989 pulls, the Comfy-packaged repo 384K,
  with almost the same likes (1,238 vs 1,067). A model does not have to be
  better to trend; it has to be easier to load. GGUF does the same for LLMs:
  Nanbeige4.3-3B's base got 14.8K pulls and its GGUF 151K (about 10x).
- **Quantiser reputation acts as a brand.** `unsloth`, `ISTA-DASLab`,
  `AtomicChat`, `huihui-ai`, `orcarouter`, `SC117` and `sergiogmn` appear as
  authors on rows where the base lab does not. Users follow a known author's
  quant recipe, not only the base model's name; a trusted quantiser can
  out-pull the official checkpoint in the first weeks.
- **Size decides who can pull.** Qwen4-35B-A3B runs in ~24GB and Nanbeige is
  3B, so their GGUF repos fit consumer hardware. Ergo (1.1T / 55B) and DeepSeek
  V4.1-Flash (~550B) trend on likes and institutional/server pulls but cannot
  follow the same consumer-GGUF curve; DeepSeek's quant pulls are ~1.5x its
  base, versus ~96x for Qwen4's unsloth GGUF.
- **Permissive licences widen the funnel.** Apache-2.0 and MIT bases can be
  mirrored, quantised and fine-tuned without a negotiation, and derivative
  authors can label the repo with the same licence. Custom licences
  (Ideogram, LTX-2.5, ACE-Music, Ergo) still trend, but their derivatives are
  thinner because each repackager has to read the terms (Sec. 4, Sec. 6).
- **Timing compresses the table.** The snapshot is mid-December, after
  DeepSeek's Dec 12 checkpoint and Qwen4's early-December release, and before
  year-end retrospectives. A 30-day window therefore blends launch-week spikes
  with steady local use; the ranking would look different at a November
  snapshot or a January one.

Hugging Face trending maps **distribution work** — licence, local footprint,
runtime support, packaging, quantiser trust and timing — more than model
capability, which is why a base can vanish while its GGUF sits near the top.

### 22.4 The Qwen4-35B-A3B derivative economy

Qwen4-35B-A3B is the cleanest case study in the document. It is the first open
Qwen4, a 35B-total / ~3B-active sparse MoE with a 20B n-gram embedding, native
1M context and image/video input, Apache-2.0, runnable in ~24GB at 4-bit, with
day-one support from Ollama, llama.cpp, vLLM, SGLang and MLX (Sec. 1, Sec. 6,
Sec. 17). Those properties made it both a good model and a good **substrate**:
small enough to quantise many ways, permissive enough to redistribute, and
multimodal enough to attract use cases beyond chat.

The table below isolates every Qwen4-35B-A3B row in the top 40 plus the
official FP8 build just outside it. Download-per-like is computed from the
rounded snapshot and is useful only as an order-of-magnitude reading.

| Row | Repo | Type | Likes | 30-day DL | DL per like | Licence | What the variant is for |
|---|---|---|---|---|---|---|---|
| 2 | Qwen4-35B-A3B | Official base | 9,997 | 332K | ~33 | Apache-2.0 | The reference checkpoint; high likes, moderate pulls relative to derivatives |
| 3 | Qwen4-35B-A3B-Uncensored-GGUF | Uncensored GGUF | 3,892 | 12.1M | ~3,109 | Apache-2.0 | Removes/avoids refusals and ships local format; second-largest pull count |
| 5 | Qwen4-35B-A3B-GSQ-RCO-GGUF | Quantised GGUF | 2,301 | 4.77M | ~2,073 | Apache-2.0 | A named research quantisation recipe from ISTA-DASLab |
| 6 | Qwen4-35B-A3B-GGUF | Quantised GGUF | 4,062 | 31.9M | ~7,853 | Apache-2.0 | unsloth's local quant; the table's download outlier (~3x the next LLM GGUF) |
| 10 | Swift-Qwen4-35B-A3B | Community fine-tune | 590 | 4,050 | ~7 | Apache-2.0 | Small fine-tune with weak pull-through; likes and DL both minimal |
| 19 | Qwen4-35B-A3B-abliterated-UD-GGUF | Abliterated GGUF | 1,332 | 6.74M | ~5,060 | Apache-2.0 | Abliteration plus UD quant label; huge pull count despite modest likes |
| 22 | Qwen4-35B-A3B-Cyber-GGUF | Cyber-oriented GGUF | 607 | 1.24M | ~2,043 | Apache-2.0 | Security/cyber positioning; shows specialist variants can still hit millions |
| 24 | Qwen4-35B-A3B-Strata | Community variant | 1,154 | 2.02M | ~1,750 | Apache-2.0 | "Strata" variant, tagged text-generation despite multimodal base |
| 27 | Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB | 10.6GB quant | 422 | 108K | ~256 | not stated | Explicit footprint in the name; licence metadata missing |
| 28 | Qwen4-35B-A3B-Basalt | Community variant | 881 | 4.16M | ~4,722 | Apache-2.0 | No task tag; large pull count shows tag gaps do not stop use |
| 29 | Huihui-Qwen4-35B-A3B-abliterated-GGUF | Abliterated GGUF | 487 | 1.66M | ~3,409 | Apache-2.0 | Huihui's abliterated line, a recognisable brand across families |
| 35 | Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | Quantised fine-tune | 265 | 253K | ~955 | Apache-2.0 | Re-quantising a community fine-tune makes it locally runnable |
| 36 | Qwen4-35B-A3B-abliterated-GGUF | Abliterated GGUF | 1,767 | 467K | ~264 | Apache-2.0 | Another abliterated recipe; lower pull-through than the largest 2-3 |
| 39 | Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | Distilled coding GGUF | 274 | 15K | ~55 | Apache-2.0 | Cross-lab distillation into a local coding model |
| 46 | Qwen4-35B-A3B-FP8 | Official FP8 build | n/a in snapshot | n/a in snapshot | — | Apache-2.0 | First-party low-precision build, showing Qwen responding to the quant demand |

Four things stand out from the table:

- **The derivative tail is long and varied.** "Uncensored", "abliterated",
  "UD", "GSQ-RCO", "Strata", "Basalt", "Cyber", "Swift", "Fable-5-Coding-
  Distilled", "LookAtMyQuant-3.5-10.6GB" and "FP8" are different kinds of
  labels — safety modification, quantisation recipe, community name, domain
  focus, distillation, memory target and official precision. A user who wanted
  "a 10.6GB Qwen4" or "an abliterated Qwen4" had a named repo within days.
- **Pull counts vary by three orders of magnitude.** Row 6 (31.9M) versus row
  10 (4,050) is roughly 7,800x. The difference is not base capability — both
  descend from the same model — but packaging, author trust, quant format and
  discoverability. Being first with a well-known recipe mattered more than
  being official.
- **The official checkpoint is not the default local download.** At 332K
  pulls, the base is small next to six of its derivatives. That is rational:
  most local users want a quantised, frequently updated runtime-ready artifact,
  not the raw weights. The base repo still collects the most likes (9,997) as
  the canonical page, and its licence governs the family.
- **Metadata quality falls with derivative distance.** The base is clearly
  attributed and Apache-2.0; a 10.6GB quant has no licence stated, another
  derivative carries no task tag, and DeepSeek's uncensored repo advertises a
  parameter count (763B) that does not match the base's ~550B description
  (Sec. 6). Derivative popularity is real; derivative provenance needs checking.

The Qwen4 case shows how a permissive licence compounds: Apache-2.0 let
quantisers compete openly, raising the family's total attention while
fragmenting it across repos, so no single page reflects its use and summing
counts double-counts users who try several quants. The "15+ of the top 40"
headline in Sec. 5 and Sec. 6 measures ecosystem breadth, not 15+ independent
models.

### 22.5 DeepSeek-V4.1-Flash-1214: the MIT flagship and its perimeter

DeepSeek was the permissive exception of 2026: a Chinese frontier lab that
shipped its flagship line under MIT while peers delayed, restricted or
withheld weights (Sec. 1, Sec. 5, Sec. 6). The December checkpoint followed
V4.1-Flash (October) and V4.1-Flash-1017, and arrived as a ~550B multimodal
MoE on Dec 12, 2026, with roughly $0.86 per Artificial Analysis Intelligence
Index task (Sec. 5, Sec. 23.15). The company section records 3.3K likes and
44.5K downloads "within days" and #1 trending; the 07:04 UTC snapshot shows
2,960 likes and 22K 30-day downloads. Both can be true at different moments:
counters move, snapshots differ and "within days" is not a fixed window.

| Row | Repo | Type | Likes | 30-day DL | Licence | Reading |
|---|---|---|---|---|---|---|
| 1 | DeepSeek-V4.1-Flash-1214 | Official checkpoint | 2,960 | 22K | MIT | Flagship attention: top of trending, MIT, but large for consumer local use |
| 23 | DeepSeek-V4.1-Flash-1214-GGUF | Quantised GGUF (unsloth) | 282 | 32.5K | MIT | Only ~1.5x the base's pulls in this window; a 550B-class MoE is server/prosumer, not a 24GB laptop model |
| 25 | DeepSeek-V4.1-Flash-1214-Uncensored | Uncensored variant | 410 | 1,966 | MIT | Low pulls; the "763B" parameter label is repo-reported and differs from the ~550B base description (Sec. 6) |
| 30 | DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | Uncensored quant | 359 | 20.8K | MIT | Combines two community labels; tagged text-generation rather than image-text-to-text |

- **Why it trended anyway.** MIT on a frontier-class multimodal model was the
  story. Labs and agent builders could inspect, self-host and fine-tune a
  550B-class checkpoint without a commercial negotiation, which is why MIT
  was repeatedly called the year's open-weight exception (Sec. 5, Sec. 6).
- **Why derivatives stayed smaller.** Size and recency limited the GGUF wave.
  Qwen4-35B-A3B fits 24GB and had a week of runtime optimisation; V4.1-Flash-
  1214 is a 550B-class release from Dec 12, so day-one quantisation was a
  server exercise. The unsloth GGUF's 32.5K pulls are respectable but nowhere
  near 31.9M.
- **The licence has a caveat.** DeepSeek's risk-policy summary (Dec 3) says it
  may withhold frontier weights in a risk area, so MIT on released checkpoints
  is not a promise for the next release (Sec. 4, Sec. 9). That policy risk is
  part of the model's provenance, not a contradiction of its MIT label.
DeepSeek shows open-weight virality's other face: the base draws likes and
strategic attention, but derivatives stay shallow because 550B-class weights
are too large for mass local use. Openness and runnability are separate
multipliers.

### 22.6 Image, video, audio, 3D, robotics, speech and SVG entries

The top 40 is not an LLM list: outside chat it spans image editing, video,
music, speech, 3D, robotics, SVG, segmentation and a tiny "universal brain".
Most drew far fewer pulls than the Qwen GGUF cluster, but they show where else
open weights mattered.

| Row | Repo | Modality | Likes | 30-day DL | Licence | Why it is notable |
|---|---|---|---|---|---|---|
| 4 | Ideogram-4.6-dev | Image-to-image | 1,238 | 7,989 | custom | Developer release of a leading image editor; high likes, low pulls before packaging |
| 9 | Ideogram-4.6-dev-Comfy | Image-to-image | 1,067 | 384K | custom | Same model packaged for Comfy; ~48x pulls with slightly fewer likes |
| 13 | LTX-2.5 | Image-to-video | 15.8K | 3.3M | custom | Top video entry; huge likes and pulls, but custom licence and heavy inference (Sec. 12.3) |
| 7 | ACE-Music-V1-Flash | Text-to-audio | 898 | 6,745 | custom | Music generation had a strong open/viral slot alongside hosted Lyria and Seed Audio (Sec. 12.5) |
| 15 | cohere-transcribe-2.0 | Speech recognition | 1,110 | 33.3K | Apache-2.0 | 2.15B ASR model; a rare permissive enterprise-lab speech release (Sec. 23.10) |
| 16 | magenta-realtime-3 | Audio-to-audio | 601 | 19.5K | CC-BY-4.0 | Real-time audio transformation from Google, openly licensed (Sec. 12.4) |
| 33 | realtime1-mini-thinker | Audio-text-to-text | 218 | 638 | custom | 36.2B specialist real-time audio reasoner; low pulls, high specificity |
| 21 | grog3d | Image-to-3D | 422 | 746 | FAIR non-commercial | Meta 3D research artifact; non-commercial licence and limited tooling cap pulls |
| 38 | Direct3D-v3 | Image-to-3D | 283 | 35K | MIT | Comfy-packaged 3D model, MIT; packaging again produces the larger pull count |
| 11 | Dexter-1-0.8B | Robotics (VLA, computer use) | 511 | 1,572 | Apache-2.0 | Sub-1B vision-language-action model for embodied/computer-use work (Sec. 17.5) |
| 20 | Unlimited-SVG | Image-to-SVG | 3,386 | 44.1K | MIT | Baidu's vector-graphics model; a narrow task with strong likes (Sec. 23.21) |
| 34 | sam3 | Mask generation | 8,804 | 1.18M | custom | 86M Meta SAM 3; 8.8K likes and 1.18M pulls show vision utilities have broad pipelines (Sec. 23.4) |
| 18 | universal-brain-base | No task tag | 505 | 44.5K | CC-BY-NC-4.0 | ~13M-parameter Meta research model, non-commercial; cheap to pull, many pulls (Sec. 23.4) |
| 14 | clef-2 | Decision model | 420 | 2,170 | Apache-2.0 | Cloudflare's Qwen4-MoE-based edge decision model; small numbers, new entrant (Sec. 23.14) |

Cross-cutting notes:

- **Packaging and licences set the ceiling.** Ideogram 4.6's dev repo drew
  7,989 pulls and its Comfy build 384K with nearly the same likes; custom terms
  and workflow fit, not benchmark scores, explain the gap (Sec. 12.2,
  Sec. 12.7). Video (LTX-2.5), 3D and robotics (grog3d, Direct3D-v3,
  Dexter-1) show the same pattern at smaller scale: demo interest is broad,
  but heavy inference, niche tooling and non-commercial or custom licences
  limit pulls (Sec. 12, Sec. 17).
- **Utilities and tiny research artifacts count.** Unlimited-SVG and sam3 drew
  thousands of likes or a million pulls without being chat models, and
  universal-brain-base (~13M parameters, no task tag, CC-BY-NC-4.0) got 44.5K
  pulls. "Model" does not imply "LLM scale", and small artifacts are cheap to
  pull into experiments.

### 22.7 Small, looped, new-entrant and off-table releases

The top 40 captures the peak of the 30-day window; 41–53 captures releases
that trended around it. Together they show HF virality was not only a Qwen /
DeepSeek story: small models, looped architectures, first-time labs and
specialist vision/medical models all found audiences.

- **Small and looped.** Nanbeige4.3-3B (Apache-2.0) drew 1,610 likes and 14.8K
  pulls, and its GGUF 151K; the original pattern list identifies it as a
  Looped Transformer. Thinking Machines' Inkling-2-Mini is a 26.4B-total /
  3.4B-active looped transformer that reuses middle layers to buy effective
  depth without more parameters; the Base repo and the tuned Mini both trend
  (Sec. 7.3.7, Sec. 17). theta-3B (MIT) and Bilge-9B-base (custom) round out
  the small/novel long tail, where low pulls still signal a real research
  audience.
- **New entrants.** Amazon's Ergo (1.1T / 55B, custom Amazon Ergo Open Weight
  License) was its first open-weight model and drew 3,278 likes / 58.7K pulls.
  Cloudflare's clef-2 is a Qwen4-MoE-based "decision model" aimed at edge and
  agent-routing workloads, Apache-2.0, with small but noticeable pulls.
  Thinking Machines' Inkling was the clearest new research-shop entry.
- **Modality breadth beyond chat.** The off-table list adds medical and
  biology models (MedGemma 2 / CellGemma), OCR (PaddleOCR-VL-1.8), image
  super-resolution (Kandinsky-ImageSR-2.0), embodied agents (ETA0-27B) and
  fully open vision-language work (Molmo 3).

| # | Release | Author | Why it trended / what to know |
|---|---|---|---|
| 41 | Kimi K3.1 Pro | Moonshot AI | 2.8T / 104B, 1M ctx, multimodal; top open model on Artificial Analysis; weights Nov 2 after API-first launch; restricted MIT-style terms with a separate deal above $20M hosted revenue (Sec. 1, Sec. 6) |
| 42 | GLM-5.3 | Z.ai | 744B / 40B; top open model on Epoch's cyber index in October; custom MIT-like licence with a security-review clause; weights arrived in Oct after an Aug delay (Sec. 6) |
| 43 | MiniMax-M3.1-Flash | MiniMax | ~428B multimodal; community licence; the flagship MiniMax-M4 (Dec 4) had weights delayed for safety review and cyber restricted (Sec. 6, Sec. 23.19) |
| 44 | LongCat-2.5 | Meituan | 1.6T / ~48B active, MIT, native multimodal for agents; notable for W4A4 INT4 inference on Chinese chips (Sec. 5, Sec. 11) |
| 45 | Ling-3.2-flash | Ant inclusionAI | 560B / 25B, MIT, 1M context, native multimodal; company section records 5.8K downloads and 340 likes (Sec. 23.24) |
| 46 | Qwen4-35B-A3B-FP8 | Qwen | Official FP8 build of the year's most-hyped open model; the first-party answer to community quant demand (Sec. 6, Sec. 17) |
| 47 | Nemotron 3 Ultra | NVIDIA | 550B / 55B, OpenMDW-1.1; weights + training data + recipes released; hybrid Mamba-Transformer (Sec. 5, Sec. 6) |
| 48 | Muse Spark Open / Muse Glimmer | Meta | Spark Open 816B / 42B, 1M ctx and ran on an Apple M5 Ultra via MLX; Glimmer 30B dense is laptop-class; stronger Muse models stayed closed (Sec. 6, Sec. 23.4) |
| 49 | PaddleOCR-VL-1.8 | PaddlePaddle | Apache-2.0 OCR/VL model with ~63K monthly downloads; steady trending rather than a launch spike (Sec. 23.21) |
| 50 | Kandinsky-ImageSR-2.0 | kandinskylab | MIT image super-resolution; ~14K monthly downloads and 1.5K likes; utility task with a steady audience (Sec. 12.2) |
| 51 | MedGemma 2 / CellGemma | Google | Open-weight medical/biology models; CellGemma predicts cell responses to drugs; domain-specific open releases alongside API-only flagships (Sec. 23.3) |
| 52 | ETA0-27B | Shanghai Innovation Institute | Open-weight embodied-agent model released Dec 13; late arrival in the window (Sec. 23) |
| 53 | Molmo 3 (4B / 8B) | Ai2 | Weights + data + code released; runs on a Mac via Ollama; a rare fully open vision-language family (Sec. 5, Sec. 6, Sec. 23.13) |

### 22.8 Derivative, quantisation and "uncensored" dynamics

The table is best read as a set of **derivative classes**, not 53 unrelated
models. Each class has different economics, risks and licence obligations.

| Class | Examples in this section | Why it spreads | What to check |
|---|---|---|---|
| Official checkpoint | Qwen4-35B-A3B, DeepSeek-V4.1-Flash-1214, Ideogram-4.6-dev, Ergo | Canonical page, most likes, lab support | Licence, gating, actual model card, precision |
| Official low-precision | Qwen4-35B-A3B-FP8, Nanbeige4.3-3B-GGUF | Lab acknowledges local/serving demand | Whether FP8 matches the base quality; hardware support |
| Community quantisation | unsloth, ISTA-DASLab GSQ-RCO, UD, LookAtMyQuant, Comfy packaging | Makes the model fit owned hardware and existing workflows | Quant recipe, calibration, file format, provenance to base, licence inheritance |
| "Uncensored" / abliterated | AtomicChat Uncensored, SC117 abliterated-UD, huihui-ai, orcarouter, OpenUncensored | Removes or suppresses refusal behaviour for users who want fewer guardrails | Capability degradation, safety/misuse risk, base licence still applies, no guarantee of "uncensored" behaviour |
| Task fine-tune / distillation | Cyber-GGUF, Fable-5-Coding-Distilled, Gemma Persona-Voice, Swift, Strata, Basalt | Turning a general base into a local specialist | Provenance of training data, whether the base licence permits it, benchmark-free claims |
| Branded repackage / mirror | Various GGUF, "Basalt", "Strata" | Discoverability and convenience | Attribution, stale base version, unstated licence, mismatched task tag |

- **Abliteration is a modification, not a quality upgrade.** The technique
  generally removes or projects away a refusal direction in activation space;
  it does not add capability and can degrade the model on unrelated tasks. In
  this table, abliterated repos range from 467K to 6.74M pulls, so demand is
  real, but "uncensored" is a repo label and behaviour is not independently
  audited here. Apache-2.0 or MIT metadata on the derivative does not
  automatically settle how the base terms, safety policy or downstream misuse
  apply (Sec. 4).
- **Quantisation labels are not standardised.** "GSQ-RCO", "UD", "3.5-10.6GB"
  and plain "GGUF" are community/research recipe labels; quality is unverified
  here, and quant levels can change agentic reliability and long-context
  behaviour (Sec. 5, Sec. 17.6). Treat a quant as a distinct artifact.
- **Metadata degrades down the derivative chain.** Derivative repos can drop
  task tags, inherit the wrong pipeline tag, advertise parameter counts that
  differ from the base (DeepSeek's "763B" label), or omit a licence (row 27).
  A viral quant is not evidence of provenance; check the model card, base
  model link, files and checksum before running.
- **Security is part of provenance.** Prefer `safetensors` and reviewed
  runtimes over pickle checkpoints, be careful with `trust_remote_code`, and
  treat unknown authors and lookalike mirrors as supply-chain risk.

### 22.9 Licences, provenance, and comparisons to GitHub and API releases

- **The top-40 licence mix is permissive but not uniform.** 21 rows are
  Apache-2.0, 7 MIT, 8 custom, and one each CC-BY-4.0, CC-BY-NC-4.0, FAIR
  non-commercial and "not stated". Apache-2.0 and MIT let quantisers and
  fine-tuners redistribute; custom and non-commercial terms do not, and "not
  stated" is a provenance gap, not permission.
- **Open weights are not open source.** Most releases shipped weights and
  inference code, not data or recipes; Nemotron 3 Ultra (weights, training
  data, recipes, OpenMDW-1.1) and Molmo 3 (weights, data, code) were the
  visible exceptions (Sec. 5, Sec. 6). Licence strings are metadata, not a
  legal audit: custom terms can carry security-review, acceptable-use or
  revenue thresholds (GLM-5.3, Kimi K3.1 Pro, Ergo), and gated repos require
  acceptance before download.
- **Provenance chain.** Check the base link, licence file, parameter count,
  task tag, format and author history. A quant with no licence (row 27), a
  mismatched parameter label (row 25) or a lookalike mirror is unverified;
  attribution and redistribution obligations still run to the base.
- **Against GitHub.** Section 24's GitHub picture is also attention-based:
  Octoverse 2026 reported 17.9B pushes and 34.3B commits in the year to Sep 30,
  with agents starting more than 40% of pull requests in September (up from
  17% in March), and star leaders included agent skills and coding agents
  (`morluto/rea` ~500k stars). Stars are one-click bookmarks; HF downloads are
  pulls that may be automated or repeated across quant files. Neither proves
  production use, and model weights hosted on HF are deliberately not counted
  in the GitHub list (Sec. 24.1).
- **Against API releases.** API-only flagships are invisible here: GPT-6.x,
  Claude Opus 5.5 / Fable 5.2, Gemini 4 Carbon, Grok 4.7, Qwen4 Max, GLM-5.4,
  MiniMax-M4 and Step 5 had no open checkpoint to trend (Sec. 1, Sec. 6).
  Kimi K3.1 Pro's weights arrived Nov 2 after an API-first launch; MiniMax-M4's
  were delayed for safety review. Apple Intelligence's Siri–Qwen integration
  in China was a hosted-API deal, not an open-weight handset model (Sec. 17.4).
  HF trending is therefore a census of open artifacts, not of the whole market.

| Surface | Public signal | What it roughly measures | Blind spots |
|---|---|---|---|
| Hugging Face | Trending, likes, 30-day downloads | Attention to downloadable artifacts | API-only models, gated repos, bots/CI, multi-file inflation |
| GitHub | Stars, forks, star velocity | Developer attention | Actual use, model weights, abandoned repos |
| API | Tokens, spend, usage (not public) | Inference actually consumed | Closed models, vendor-reported figures, inaccessible |
| Model card / licence | Terms and provenance | Legal/permitted use signal | Not a legal audit; can be missing or stale |

### 22.10 How to read download counts, caveats and what to watch

- **Downloads are pulls, not people.** Counts are 30-day rolling, rounded to
  K/M, and per repository; one user may pull several quants, and CI, mirrors
  and runtimes pull repeatedly. A derivative can out-pull its base because it
  is smaller or packaged, not because it is better (Sec. 17.3, Sec. 25.1).
- **Likes and downloads measure different things.** Likes are cumulative and
  cheap; downloads are effortful and utility-linked. High DL/like indicates a
  local-workhorse artifact; low DL/like indicates demo interest, heavy
  inference or a niche/licence-limited tool. Likes can even exceed pulls
  (Inkling-2-Mini: 4,522 likes vs 5K downloads), which is why the site's
  holdback rule for >100 likes with <1 download per 10 likes after 3 days
  exists — it reduces hype, not all gaming.
- **Ratios are a reading aid, not a score.** From the rounded snapshot:

| Repo | Likes | 30-day DL | DL per like | Typical reading |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (unsloth) | 4,062 | 31.9M | ~7,853 | Local workhorse; automation and mass quant use likely |
| Qwen4-35B-A3B-Uncensored-GGUF (AtomicChat) | 3,892 | 12.1M | ~3,109 | High-demand uncensored local variant |
| Qwen4-35B-A3B (official) | 9,997 | 332K | ~33 | Canonical page; most likes, fewest relative pulls |
| Ideogram-4.6-dev-Comfy | 1,067 | 384K | ~360 | Packaging multiplies pulls |
| cohere-transcribe-2.0 | 1,110 | 33.3K | ~30 | Practical ASR utility |
| LTX-2.5 | 15.8K | 3.3M | ~209 | Video attention; heavy inference, custom licence |
| Inkling-2-Mini | 4,522 | 5K | ~1.1 | Likes far ahead of pulls; runtime/quant gap or pure interest |
| grog3d | 422 | 746 | ~1.8 | Niche 3D tool with non-commercial terms |

- **Snapshot caveats.** All figures are point-in-time (2026-12-16 07:04 UTC),
  vendor/repo-reported, not benchmarked and not licence-audited here; counts
  move daily and the 30-day window changes composition (Sec. 25.1). A high
  rank says nothing about reasoning, safety or job fit; test and read the card.
- **What to watch into 2027.** Official FP8/quant builds, custom licences and
  gating spreading to small models, policy proposals aimed at HF/GitHub/
  Ollama/Kaggle (Sec. 10, Sec. 17.7), and local pulls rather than likes
  becoming the clearer adoption signal.

_Data source: Hugging Face public API via trendingai.today snapshot
2026-12-16 07:04 UTC; supplementary items from Dec 2026 release trackers
(AI Adoption, BlockWest, Interconnects, Note/HF trending recaps)._

<a id="s23"></a>
## 23. What each major LLM company did in 2026

2026 was the year labs stopped shipping "one chatbot model" and started
shipping **portfolios**: a flagship reasoning model, fast/efficient tiers,
specialist models (audio, video, image, speech, coding, cybersecurity,
medicine, robotics), and the products and APIs that wrap them. This section
goes company by company through model ranges, specialisation and launches.
All dates are 2026 unless noted.

### How to read this section

- **Scope.** Twenty-nine company and research-lab entries (23.1–23.28) and a
  cross-company synthesis (23.29). The entries cover the Western frontier
  labs, the large Chinese platform labs, and the smaller open-weight
  specialists that shaped Hugging Face and local inference (Sec. 5, Sec. 6,
  Sec. 22).
- **What counts as a launch.** A dated announcement, API opening, GA release
  or weight release. Limited and staged rollouts are marked; previews are
  distinguished from generally available models where the source did.
- **Dates.** Announcement or effective dates, not build dates. Where the
  document's sources conflict (for example DeepSeek-V4.1-Flash-1214 dated
  Dec 12 in Sec. 1 and 23.15 but Dec 14 in Sec. 20), the conflict is noted
  rather than resolved (Sec. 20).
- **Prices.** Vendor list prices in US dollars per million tokens (Mtok)
  unless stated; they are list, not bills. Caching, batch discounts,
  reasoning tokens, retries and harness compute change the effective cost
  (Sec. 3, Sec. 14).
- **Access labels.** *Closed* means API/app-only with no downloadable
  weights; *open* means a downloadable checkpoint under some licence; *gated*
  means access is limited by verification, vetting or a staged rollout.
  "Open" is a spectrum, not a binary (Sec. 6).
- **Claims.** Benchmark and capability figures are **vendor-reported** unless
  a neutral evaluator is named; none were independently reproduced for this
  document (Sec. 1, Sec. 3, Sec. 21). Where the document flags a claim as
  unverified (OpenAI's math repository, Anthropic's science demos) it is
  labelled again here.
- **Per-company tables.** Each entry ends with a compact table of the
  company's main 2026 models, dates and access posture so the narrative can be
  scanned.
- **Cross-references.** "Sec. N" points to the matching section of the full
  document: Sec. 1 frontier race, Sec. 4 safety and gating, Sec. 6 open
  weights, Sec. 10 regulation, Sec. 12 media, Sec. 14 economics, Sec. 22
  Hugging Face, Sec. 24 GitHub, Sec. 25 outlook.

### 23.1 OpenAI

- **Strategy.** OpenAI ran the year as a two-surface company: ChatGPT and the
  API for broad distribution, and Codex plus the Responses/Agents API for
  agentic work. The frontier stayed closed and API-only, with the portfolio
  split into an expensive reasoning line (Astra), a cheaper high-intelligence
  line (Sol), a computer-use line (Terra) and a lightweight line (Luna). The
  strategy was to hold the capability ceiling while pushing cost per task down
  through tiers, caching, faster serving and usage allowances rather than
  through open weights (Sec. 1, Sec. 14).
- **Flagship range (GPT-6 family):** GPT-6 Astra (Sep 3, limited rollout),
  global GPT-6 + "Intelligent UI" (Oct 7), GPT-6 Sol and Luna (Sep 22),
  GPT-6.1 Sol (Sep 29), GPT-6.1 Terra for computer use (Oct 26),
  GPT-6.2 Astra and Sol (Nov 17), and **GPT-6.3 Astra** (Dec 11).
  Astra is the frontier line; Sol is the cheaper high-intelligence tier;
  Terra targets computer use; Luna is the lightweight one.
- **Cadence.** The family moved in roughly three-month steps: limited
  frontier access in early September, tier expansion in late September,
  global availability and a new interface in October, a computer-use variant
  in late October, a point release of the top two tiers in mid-November, and
  the year-end 6.3 flagship on Dec 11. Each step was incremental on the same
  base rather than a new architecture family, and each shipped with
  vendor-reported benchmark claims (Sec. 1).
- **GPT-6.3 Astra:** ~1.05M-token context (922K input / 128K output),
  May 2026 cutoff, `low`–`max` reasoning effort, $8 input / $0.40 cached /
  $40 output per Mtok; 25% faster serving and **3× usage** vs 6.2 on
  Plus/Pro/Business.
- **What the price and context mean.** The $8/$40 list is at the top of the
  Western closed range and matches Anthropic's Fable 5.2 list; the $0.40
  cached-input line is a tenth of input price, which rewards long,
  re-read-heavy agent sessions. "3× usage" is a plan allowance change, not a
  price cut, and 25% faster serving is a serving claim, not a benchmark (Sec.
  3, Sec. 14).
- **Reasoning effort.** The `low`–`max` dial made effort a user-facing
  purchase decision. A score quoted without an effort label is incomplete,
  because the same checkpoint can move several points between low and maximum
  effort while cost rises non-linearly (Sec. 3, Sec. 7.6).
- **New modalities:** first native **audio and video understanding** in
  ChatGPT/Codex and the API (send audio directly; `video_read` tool lets
  the model choose which frames/audio to sample). **Persistent mode** in
  Codex and the Responses API lets Astra work on one request for hours,
  up to 24 h, revisiting assumptions.
- **Why native audio/video mattered.** Sending audio directly removed the
  separate transcription-then-reason pipeline, and `video_read` turned video
  into a sampling decision rather than a fixed frame grid. That made media
  understanding an input path rather than a bolted-on product. Video
  understanding still degrades with length and timing, and evaluation
  rewards fluent description over grounded reference (Sec. 8.4, Sec. 12.1).
- **Persistent mode and long-horizon work.** Up to 24 hours on a single
  request, with assumption revisiting, was the OpenAI answer to Anthropic's
  multi-day Fable runs and the year's "hours-to-days" agent race (Sec. 2,
  Sec. 23.2, Sec. 23.29). It moved the unit of work from a chat turn to a
  job, and made retries, checkpoints and cost budgets part of the product.
  Persistent runs also lengthen the token bill and the blast radius of a
  wrong assumption, which is why the year's agent-safety discussion focused
  on overconfident persistence (Sec. 2, Sec. 9).
- **Specialisation:** Codex (desktop + CLI) for coding and computer use;
  Images 2.6 (Nov 4: faster generation, GIFs, precise editing); design/
  3D/finance analysis; ChatGPT for Clinicians (Nov 16); free access for
  200K academic researchers (Nov 16); MedChemBench benchmark (Nov 20).
  An OpenAI math repository reportedly claimed work on Beal's conjecture
  and Fermat's Last Theorem (unverified, treat as a claim).
- **Codex and computer use.** Codex shipped as both desktop and CLI, and the
  Terra tier (Oct 26) was explicitly aimed at computer use. Together they put
  OpenAI in the same harness race as Claude Code, Grok Build and Gemini
  Antigravity: the model plus the loop that reads, edits, runs and retries
  (Sec. 18, Sec. 23.29).
- **Images.** Images 2.6 (Nov 4) was pitched on speed, GIFs and precise
  editing rather than novelty. It arrived two days after Google's Nano Banana
  2.1 (Oct 6) and a month before Nano Banana 3 (Dec 8), so the image race
  shifted from generation quality to control, layers and editable text (Sec.
  12.2).
- **Science and medicine.** ChatGPT for Clinicians (Nov 16) and the
  MedChemBench benchmark (Nov 20) were the health-facing pair; free access
  for 200K academic researchers (Nov 16) was a distribution and goodwill
  move aimed at the research market. Neither is a clinical product in the
  regulatory sense, and the benchmark is vendor-run (Sec. 13).
- **The math claim.** The repository claim around Beal's conjecture and
  Fermat's Last Theorem was not peer-reviewed and did not name the model
  behind it. A conjecture statement, a new proof and a formalisation of a
  known theorem are different achievements; the document treats all of this
  as **unverified** (Sec. 2, Sec. 13).
- **Products:** ChatGPT (chat + Work), Codex, Responses API / Agents API,
  persistent mode, Intelligent UI, `gpt-6.3-astra`.
- **ChatGPT Work and Intelligent UI.** ChatGPT expanded from chat into
  "Work", and the Oct 7 "Intelligent UI" release changed the interface
  alongside the model. Both are product moves that make the model a tool
  surface, and they matter commercially because OpenAI's consumer base is its
  distribution advantage (Sec. 15).
- **Distribution and economics.** OpenAI's CFO reportedly said about 90% of
  its 1.2B weekly active users did not pay, while annualised revenue reached
  around $50B by late November, reportedly flat for two months and roughly
  20% below internal targets. Menlo's survey put OpenAI at 31% of enterprise
  spend against Anthropic's 55% (reported; Sec. 14.2–14.3).
- **Compute and capital.** OpenAI signed an Oracle/Stargate commitment of
  more than $300B over about five years for ~4.5 GW, received a $30B Nvidia
  investment, and was reportedly raising up to $20B at a $1.25T valuation
  (down from $1.4T), with only $11B closed by early November. Commitments
  are maximums, not cash (reported; Sec. 14.3–14.4).
- **Open weights:** none. Frontier is API-only.
- **Incidents and scrutiny.** No named catastrophic frontier-model incident
  was reported for OpenAI in the year (Sec. 9.5). The live questions were
  commercial and governance ones: the funding gap and revenue miss, the free
  versus paid mix, the unreproduced math claim, and compliance with the EU
  GPAI Code (which OpenAI signed) and California SB 53 reporting duties
  (Sec. 10, Sec. 14, Sec. 19).
- **Competitive position.** OpenAI held the consumer-distribution lead and a
  frontier line that matched Google and Anthropic on headline capability.
  It was weaker on enterprise share (31% vs Anthropic's 55% in Menlo's
  survey), weaker on open weights (none, while Chinese labs and even Meta,
  NVIDIA and Amazon shipped), and exposed to a revenue mix where most weekly
  users do not pay (reported; Sec. 14).
- **Outlook.** The 2027 test is whether the agentic surfaces — Codex,
  persistent mode, computer-use Terra — convert consumer reach into paid
  enterprise and API revenue, and whether the compute commitments behind
  them can be covered. The 6.x naming cadence suggests point releases keep
  coming; there is no signal of open weights (Sec. 14.7, Sec. 25).

| OpenAI 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| GPT-6 Astra | Sep 3 | Closed, limited rollout | Frontier line, staged |
| GPT-6 Sol / Luna | Sep 22 | Closed, API/apps | Cheaper high-intelligence / lightweight tiers |
| GPT-6.1 Sol | Sep 29 | Closed, API/apps | Point update to Sol |
| GPT-6 + Intelligent UI | Oct 7 | Closed, global | Interface plus model release |
| GPT-6.1 Terra | Oct 26 | Closed, API/apps | Computer use |
| GPT-6.2 Astra / Sol | Nov 17 | Closed, API/apps | Mid-cycle refresh |
| GPT-6.3 Astra | Dec 11 | Closed, API/apps | ~1.05M ctx, $8/$0.40/$40, audio+video, 24 h persistent |
| Images 2.6 | Nov 4 | Closed, API/apps | Faster generation, GIFs, editing |
| ChatGPT for Clinicians | Nov 16 | Closed | Clinical use case |
| MedChemBench | Nov 20 | Benchmark release | Vendor-run |
| Free researcher access | Nov 16 | Programme | 200K academic researchers |

### 23.2 Anthropic

- **Strategy.** Anthropic sold capability and safety together: a premium
  frontier line (Fable/Opus), a split of the same model into safeguarded
  general access (Fable) and verified specialist access (Mythos), and an
  agentic-coding franchise (Claude Code) that became its enterprise wedge.
  The commercial year ended with a public listing and a large contracted
  compute base, so its strategy was to hold the top of the capability range
  while making access itself a controlled product (Sec. 1, Sec. 4, Sec. 14).
- **Flagship range:** **Claude 5.5 family** — Opus 5.5 (Sep 22, first of
  the family; Fable-5.1-level at ~40% lower cost than Opus 5), Sonnet 5.5,
  Haiku 5.5; plus Fable 5 (Aug) and **Fable 5.2 + Mythos 5.2** (Nov 9).
  Fable and Mythos are the same underlying model: Fable has cyber/bio
  safeguards, Mythos is released only to organisations verified through
  the Cyber and Life Sciences programmes.
- **Two-tier naming.** The year had two parallel ladders: the Claude
  numbered family (Opus/Sonnet/Haiku 5.5) and the Fable/Mythos line (Fable
  5 in August, Fable 5.2 and Mythos 5.2 in November). Opus 5.5 was positioned
  at Fable-5.1 level for about 40% less than Opus 5, which let Anthropic
  serve price-sensitive work without dropping to Sonnet. Fable and Mythos
  are not two models; they are one model with two access regimes (Sec. 4).
- **Gating as product.** Mythos 5.2's restriction to organisations verified
  through the Cyber and Life Sciences programmes made verification a
  distribution channel. The sibling Fable 5.2 shipped to general customers
  with cyber/bio safeguards. This was the clearest example of the year's
  "capability-gated release" pattern alongside Gemini Titanium and MAI Cyber
  2 Flash (Sec. 4, Sec. 23.29).
- **Specs:** all current Claude models 1M ctx, 128K output, adaptive
  thinking (always on for Fable/Opus), Jun 2026 cutoff, text+image input.
  API per Mtok: Fable 5.2 $8/$40, Opus 5.5 $4/$20, Sonnet 5.5 $2/$10,
  Haiku 5.5 from $0.10/$0.50. Fable 5.2 is up to 30% faster than 5.1.
- **Pricing ladder.** The $8/$40, $4/$20, $2/$10 and $0.10/$0.50 ladder gave
  Anthropic four price points on a common 1M-context spec. Fable 5.2 sits at
  the same list as OpenAI's GPT-6.3 Astra, while Opus 5.5 at half that price
  is the volume tier; Haiku 5.5's "from" price signals a tiered entry rather
  than one flat rate. List prices are not bills (Sec. 3, Sec. 14).
- **Modality limit.** Claude stayed **text+image only**. That was the notable
  gap as OpenAI added native audio/video and Google added Gemini 4 Audio,
  Live, Live Translate, Duplex and Transcribe. Anthropic's bet was that
  coding, knowledge work and science, not media, were the paying markets
  (Sec. 12.4, Sec. 23.29).
- **Adaptive thinking.** "Always on" for Fable and Opus meant no separate
  non-reasoning mode at the top of the line: the model decides when to think.
  The trade-off is less user control than OpenAI's explicit `low`–`max` dial,
  and a different cost profile for short tasks (Sec. 3, Sec. 7.6).
- **Agentic coding & science:** Claude Code with fast mode (2.5×),
  `/model` switching and gateways; Fable 5.2 can orchestrate hundreds to
  1,000+ subagents over multi-day runs. Anthropic reported formalising
  Fermat's Last Theorem in 30 h, designing working electronic devices and
  progress on black-hole physics.
- **Claude Code as the franchise.** Fast mode (2.5×), `/model` switching and
  gateways made Claude Code a multi-model harness rather than a single-model
  product. It was also the best-performing harness in Meta's
  Mini-Frontier-Lab benchmark, where Fable 5.2 reached the human-expert bar
  in only 3.4% of trials — a vendor-neutral result that cut both ways (Sec.
  2).
- **Subagent orchestration.** Hundreds to 1,000+ subagents over multi-day
  runs was the year's most aggressive long-horizon claim. It is
  vendor-reported and was not reproduced; Mini-Frontier-Lab's agent, in the
  same harness, still mostly failed the expert bar and repeated its first
  approach roughly 5× more often than it pivoted (Sec. 2, Sec. 9).
- **Science demos and how to read them.** The 30-hour Fermat formalisation,
  the working electronic devices and the black-hole-physics progress are
  vendor-reported demonstrations, not peer-reviewed results. Formalising a
  known theorem is not the same as a new proof; the document treats them as
  claims (Sec. 13). Separate "fake universe" tests at NeurIPS 2026 found
  Claude Fable 5 and Opus 5.5 solving about 75% of simulated worlds but
  struggling with extra dimensions or dark-matter physics (Sec. 3, Sec. 13).
- **Safety:** Constitutional AI; automated behavioural audits; pre-release
  testing by external evaluators (Frontier Design, METR); Dario Amodei's
  "pacing the frontier" agenda; MHS preview.
- **Safety apparatus.** Constitutional AI plus automated behavioural audits
  were the internal stack; Frontier Design and METR were the named external
  pre-release evaluators. The "pacing the frontier" agenda and the August
  MHS preview (a model-agnostic driver layer for agents to operate
  programmable devices) tied safety to release timing and to physical-world
  action (Sec. 4, Sec. 8.5, Sec. 13).
- **Products:** Claude apps (Free/Pro/Max/Ultra/Team/Enterprise), Claude
  Code, Claude Platform (native, AWS, Google Cloud, Microsoft Foundry),
  US-only inference at 1.1× pricing.
- **Multi-cloud and residency.** Claude Platform ran native, on AWS, Google
  Cloud and Microsoft Foundry, and US-only inference carried a 1.1× price.
  Multi-cloud distribution matched the year's norm of every major lab being
  on multiple clouds; the 1.1× residency premium was an explicit price for
  data location (Sec. 1, Sec. 14, Sec. 23.29).
- **Enterprise position.** Menlo's survey put Anthropic at 55% of enterprise
  spend against OpenAI's 31% (reported), and the October Octoverse window
  showed agents starting more than 40% of pull requests — the market Claude
  Code addressed (Sec. 14.2, Sec. 18.7).
- **Financials and listing.** Anthropic listed on Nov 19 at $83, closed its
  first session at $97.17 and traded near $116 by Dec 10 — above a $1T
  valuation, with reported ranges of roughly $1.3–1.5T on shares outstanding
  to $1.75–2.1T fully diluted. It reported $33.2B revenue for the first nine
  months (about 13× a year earlier) and $17.0B in Q3, with a $23.3B Q3 net
  loss mostly from a $21.9B non-cash charge and an adjusted operating margin
  near +15% (reported; definitions differ; Sec. 14.3).
- **Compute commitments.** Anthropic's signed capacity included at least
  $121.3B of Google Cloud TPU (take-or-pay), up to $120.5B with SpaceX/xAI
  Colossus (~$3.1B/month at full delivery) and at least $110B with AWS
  Trainium over up to 5 GW and 10 years. The filing reportedly showed about
  $900.9B committed spend, ~$70.7B due within 12 months and ~$186B
  conditional. These are maximums and commitments, not cash (reported; Sec.
  14.4).
- **Open weights:** none.
- **Controversies and cautions.** The gated Mythos release drew the year's
  main access-equity question: independent evaluators could not test the
  same model the verified partners could, and publication limits applied
  (Sec. 3, Sec. 4). The science and subagent claims were vendor-reported;
  the enterprise-share and revenue figures came from surveys and filings with
  differing definitions. No named catastrophic incident was reported (Sec.
  9.5).
- **Competitive position.** Anthropic held the enterprise and coding-agent
  lead, the highest price tier alongside OpenAI, and the most elaborate
  gating and external-evaluation apparatus. It had no open weights, no audio
  or video input, and a very large fixed compute base that made revenue
  growth existential rather than optional (Sec. 1, Sec. 6, Sec. 14).
- **Outlook.** The 2027 tests are whether the listing's valuation holds
  against revenue and commitments, whether Mythos-style gating scales beyond
  cyber/bio, and whether the text+image-only bet holds as media understanding
  becomes table stakes. The MHS preview points to device-level agent action
  as a next surface (Sec. 8.5, Sec. 25).

| Anthropic 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Fable 5 | Aug | Closed, API/apps | Fable line opens |
| Opus 5.5 | Sep 22 | Closed, API/apps | Fable-5.1-level, ~40% below Opus 5; $4/$20 |
| Sonnet 5.5 | 2026 | Closed, API/apps | $2/$10, 1M ctx |
| Haiku 5.5 | 2026 | Closed, API/apps | From $0.10/$0.50 |
| Fable 5.2 | Nov 9 | Closed, API/apps | $8/$40, up to 30% faster than 5.1 |
| Mythos 5.2 | Nov 9 | Gated | Same model; verified Cyber/Life Sciences only |
| Claude Code | 2026 | Product | Fast mode 2.5×, `/model` switching, gateways |
| MHS preview | Aug | Preview | Device-driver layer for agents |
| NYSE listing | Nov 19 | Public | Listed $83, first close $97.17 |
| US-only inference | 2026 | Closed | 1.1× pricing |

### 23.3 Google DeepMind

- **Strategy.** Google ran the broadest portfolio of the year: a four-tier
  Gemini 4 line, a separate gated cyber frontier model, an image/video/audio/
  music stack, and distribution through Search, Chrome, the Gemini app,
  Workspace/Meet, YouTube and Android. The bet was that owning the surfaces
  and the media stack beats owning a single model (Sec. 1, Sec. 12, Sec. 15).
- **Flagship range (Gemini 4):** Argon (Oct 13, retired Dec 15), Carbon
  (GA Nov 10, strongest), Hydrogen (Nov 12, fast coding/agent tier), Neon
  (Nov 18, complex coding/analysis/enterprise); Gemini 3.8 Flash (Sep 2,
  long-horizon SWE/agents). **Gemini Titanium** (Dec 16) is a cyber-only
  frontier model not offered as a mainstream Gemini model: SEC-bench Pro
  92.2, ExploitBench PLUS 63.5, CWE-Bench v2 76.9, SRE-Bench 99.2, with
  16% fewer tokens and 40% fewer tool calls than Neon.
- **Tier logic and retirement.** Carbon was the mainstream top tier, Hydrogen
  the fast coding/agent tier and Neon the complex coding/analysis/enterprise
  tier; Argon was the October stopgap retired on Dec 15 once Carbon, Hydrogen
  and Neon covered the range. The short life of Argon is a reminder that
  mid-cycle tiers can be withdrawn, and that "GA" dates and retirement dates
  matter for anyone pinning a model (Sec. 1, Sec. 25).
- **Gemini Titanium as a gate.** Titanium was not a mainstream Gemini model:
  it was a cyber-only frontier model behind a vetted partner tier reported as
  **Fairwind Beacon** (Sec. 4). Its benchmark table is vendor-reported and
  covers cyber/ops tasks, not general capability; the 16%-fewer-tokens and
  40%-fewer-tool-calls figures compare it with Neon (Sec. 1, Sec. 3).
- **Video:** Gemini Omni Flash (Aug 27) → Omni 1.1 → **Omni 1.2 Flash**
  (Nov 5, GA): up to 15 s generation, conversational editing, 1–10 s
  first/last-frame interpolation, extension to ~30 s, up to 6 reference
  images, $12 per 1M video tokens.
- **Video caveats.** The $12 per 1M video tokens price is one list point at
  launch, not the cost of a finished video; interpolation, extension and
  references are creative controls that multiply retries. The Omni line's
  September-to-November cadence (Flash → 1.1 → 1.2 Flash GA) was the fastest
  media iteration of any lab (Sec. 12.3).
- **Image:** **Nano Banana 2.1** (Oct 6; wide/panoramic 1:4–8:1, up to
  4K) and **Nano Banana 3** (Dec 8; object-level editing, layer splitting,
  layered SVG with live editable text, transparent cutouts, HEX colour
  and font control, custom styles gallery).
- **Image shift to control.** Nano Banana 2.1 added aspect ratios and
  resolution; Nano Banana 3 added editability (layers, SVG text, cutouts,
  colour/font control, style gallery). That moved the competitive axis from
  novelty to controllable production assets, alongside OpenAI Images 2.6 and
  Microsoft MAI Image 2.7 (Sec. 12.2).
- **Audio / speech:** Gemini 3.x Audio (Live, Live Extended Thinking,
  Flash TTS, Flash-Lite TTS), **Gemini 4 Audio / Live / Live Translate**
  (Dec 2; powers Gemini Live, Google Translate, Google Meet),
  **Gemini Live 1** and **Gemini Live Duplex 1** (Dec 16), **Gemini
  Transcribe 1 + Transcribe Live 1** (Dec 10).
- **Speech breadth.** The audio stack covered speech-to-speech (Live,
  Duplex), thinking-while-listening (Live Extended Thinking), TTS at two
  price/size points, translation (Live Translate) and transcription (Transcribe
  and Transcribe Live). It shipped into Gemini Live, Translate and Meet, so
  distribution was bundled rather than sold separately (Sec. 12.4).
- **Music:** Lyria 3 (Mar 25), Lyria 3.5 (Sep 3), **Lyria 4** (Dec 15;
  48 kHz stereo songs, audio references, stem replacement, lyric
  rewrite, SynthID + C2PA; Google Flow Music, YouTube Dream Track,
  Gemini app/API, AI Studio).
- **Music provenance.** Lyria 4 carried SynthID and C2PA, and shipped in
  Flow Music, YouTube Dream Track, the Gemini app/API and AI Studio. Stem
  replacement, audio references and lyric rewrite made it an editing tool;
  provenance tagging was attached at generation (Sec. 12.5).
- **Decision models:** Gemini Decision 2 (Dec 15; yes/no probabilities
  with confidence, no output tokens).
- **Decision models.** A yes/no probability with confidence and no output
  tokens is a routing/classification primitive priced by input, not a chat
  model. Google's Decision 2 joined Cloudflare's clef-2, Ant's
  LemonDecider-4B-preview and Shanghai AI Lab's Sage-Decision-1.5 in the
  year's "decision model" class (Sec. 23.14, Sec. 23.24, Sec. 23.28).
- **Open weights:** MedGemma 2 and CellGemma (medical/biology), Gemma-4
  family, magenta-realtime-3 (CC-BY-4.0). Flagships API-only.
- **Open posture.** Google kept the Gemma tier open and added science
  specialists (MedGemma 2, CellGemma) and an audio-to-audio model
  (magenta-realtime-3, CC-BY-4.0), while every Gemini 4 flagship stayed
  API-only. That is a two-track strategy: open small/science models, closed
  frontier and media (Sec. 5, Sec. 6).
- **Products:** Gemini app, AI Studio, Gemini for business, Gemini Live,
  Chrome auto-browse, Search Live, Translate/Meet live translation,
  Google Flow Music, Google Pics, Antigravity, Google AI Ultra plans.
- **Distribution.** Chrome auto-browse, Search Live, Translate, Meet and the
  Gemini app put Gemini in front of consumers without a separate purchase;
  AI Studio served developers; Google AI Ultra was the top subscription;
  Antigravity was the coding-agent harness competing with Codex and Claude
  Code (Sec. 15, Sec. 18).
- **Controversies and cautions.** Titanium's partner tier made evaluation
  unequal, and its cyber scores were not independently reproduced (Sec. 3,
  Sec. 4). The line-up's churn (Argon retired within two months) and the
  volume of concurrent launches made version choice a procurement problem.
  Google signed the EU GPAI Code (Sec. 10.2). No named catastrophic incident
  was reported (Sec. 9.5).
- **Competitive position.** Google had the strongest mainstream model
  (Carbon) and the widest modality coverage, plus distribution no rival
  matched. Its weaknesses were flagship openness (none), the complexity of
  picking a tier, and gated cyber capability that buyers could not self-test
  (Sec. 1, Sec. 4).
- **Outlook.** The 2027 questions are whether Titanium-style gating becomes a
  standing partner programme, whether Lyria/Omni/Nano Banana keep their
  cadence, and whether Gemini's distribution converts into enterprise API
  share against OpenAI and Anthropic (Sec. 14, Sec. 25).

| Google 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Gemini 3.8 Flash | Sep 2 | Closed | Long-horizon SWE/agents |
| Gemini Argon | Oct 13 | Closed | Retired Dec 15 |
| Gemini Carbon | GA Nov 10 | Closed | Strongest mainstream tier |
| Gemini Hydrogen | Nov 12 | Closed | Fast coding/agent tier |
| Gemini Neon | Nov 18 | Closed | Complex coding/analysis/enterprise |
| Gemini Titanium | Dec 16 | Gated | Cyber-only; Fairwind Beacon partner tier |
| Gemini Omni 1.2 Flash | Nov 5 | Closed, GA | 15 s, 30 s extension, $12/1M video tokens |
| Nano Banana 2.1 / 3 | Oct 6 / Dec 8 | Closed | 4K/wide; layered SVG, editable text |
| Gemini 4 Audio/Live/Translate | Dec 2 | Closed | Powers Live, Translate, Meet |
| Live 1 / Live Duplex 1 | Dec 16 | Closed | Real-time speech |
| Transcribe 1 / Transcribe Live 1 | Dec 10 | Closed | ASR |
| Lyria 4 | Dec 15 | Closed | 48 kHz stereo, stems, SynthID + C2PA |
| Gemini Decision 2 | Dec 15 | Closed | Probabilities, no output tokens |
| MedGemma 2, CellGemma, Gemma-4 | 2026 | Open weights | Medical/biology and Gemma families |

### 23.4 Meta (FAIR + Meta Superintelligence Labs)

- **Strategy.** Meta split its effort between open small/mid models that
  seed the ecosystem (Muse Glimmer, Muse Spark Open) and stronger Muse models
  it kept closed. After 2025's open-weight retreat, 2026 was a partial
  open-weight second act, but not a frontier-open one: the open releases were
  below the capability ceiling (Sec. 1, Sec. 6, Sec. 19).
- **Muse open range:** **Muse Spark Open** (Oct 15; 816B total / 42B
  active MoE, 1M ctx, runs on Apple M5 Ultra via MLX) and **Muse Glimmer**
  (30B dense, laptop-class). Stronger Muse models stayed closed.
- **What each model was for.** Spark Open (816B/42B, 1M context) was a
  self-host or cloud release positioned for MLX on Apple M5 Ultra hardware,
  not for laptops; Glimmer (30B dense, August) was the laptop-class model.
  Neither was the frontier Muse (Sec. 6, Sec. 17).
- **Other open artifacts:** `universal-brain-base` (facebook, ~13M
  params, CC-BY-NC-4.0), `sam3` (SAM 3 mask generation, 86M),
  `grog3d` (image-to-3D, FAIR non-commercial).
- **Hugging Face footprint.** `sam3` was the standout (8,804 likes and
  1.18M 30-day downloads in the Dec 16 snapshot), while
  `universal-brain-base` (505 likes, 44.5K downloads) and `grog3d` (422
  likes, 746 downloads) were niche. The licence labels were restrictive
  (CC-BY-NC-4.0, FAIR non-commercial), so traction was attention rather than
  permissive adoption (Sec. 22.1).
- **Research:** Mini-Frontier-Lab agents doing AI research (Sec 2).
- **Research role.** Meta FAIR co-led Mini-Frontier-Lab (Dec 6; with
  Stanford, UC Berkeley, Princeton and UW), the human-expert-bar benchmark
  where the best agent reached the bar in only 3.4% of trials. It was the
  year's main independent evidence against near-term recursive
  self-improvement (Sec. 2, Sec. 4).
- **Open weights:** yes for Spark Open / Glimmer; frontier Muse closed.
- **Cautions.** Meta refused the EU GPAI Code (no major Chinese lab signed
  either), and its open releases carried non-commercial or custom licences
  rather than Apache/MIT (Sec. 10.2, Sec. 6). The gap between open Muse and
  closed Muse means "Meta is open" was true only below the frontier.
- **Competitive position.** Meta was strongest in research and open
  mid-tier models, weaker in frontier APIs and enterprise distribution. Its
  open releases helped the US open-weight tier but did not match Chinese
  flagship openness (Sec. 1, Sec. 19).
- **Outlook.** Whether Meta ships a frontier-open Muse in 2027 is the key
  question for the Western open tier; the 2026 pattern suggests it will keep
  the top closed (Sec. 6, Sec. 25).

| Meta 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Muse Glimmer | Aug | Open weights | 30B dense, laptop-class |
| Muse Spark Open | Oct 15 | Open weights | 816B/42B MoE, 1M ctx, M5 Ultra via MLX |
| Stronger Muse models | 2026 | Closed | Not open-weight |
| sam3 | 2026 | Open, custom | 86M mask generation; 1.18M downloads/30d |
| universal-brain-base | 2026 | Open, CC-BY-NC-4.0 | ~13M params |
| grog3d | 2026 | Open, non-commercial | Image-to-3D |
| Mini-Frontier-Lab | Dec 6 | Research | 3.4% human-expert bar for best agent |

### 23.5 xAI

- **Strategy.** xAI concentrated on one frontier model plus tightly coupled
  consumer and build products (Grok app, Grok Imagine, Grok Build, Grok Bot),
  with no open-weight or specialist-model programme comparable to Google's or
  Microsoft's. Distribution and compute were tied to the X platform and the
  Colossus cluster (Sec. 1, Sec. 14).
- **Flagship:** **Grok 4.7** (Sep 21): larger base model, RL trained on
  long-horizon tasks, run through the Grok Bot harness.
- **What changed.** A larger base plus long-horizon RL and the Grok Bot
  harness put xAI in the same "model plus harness" frame as Claude Code,
  Codex and Antigravity. It shipped on Sep 21, between Google's Gemini 3.8
  Flash and OpenAI's GPT-6 Sol/Luna and Anthropic's Opus 5.5, so it was
  judged against a crowded September field (Sec. 1, Sec. 23.29).
- **Specialisation / products:** Grok Imagine (image/video), Grok Build
  (coding/build agent), Grok Bot, Grok app.
- **Product roles.** Grok Imagine covered image/video generation (Sec. 12),
  Grok Build was the coding/build agent, Grok Bot the long-horizon harness
  and the Grok app the consumer surface. Unlike Google, xAI did not ship a
  separate audio/speech or music line in the sources for this document.
- **Open weights:** none.
- **Cautions.** Grok 4.7's long-horizon and RL claims were vendor-reported;
  xAI had no neutral open-weight checkpoint for independent testing and no
  named third-party pre-release evaluator in the document's sources (Sec. 3,
  Sec. 4). The Colossus capacity relationship with Anthropic (up to $120.5B
  reported) made xAI partly an infrastructure supplier to a competitor (Sec.
  14.4).
- **Competitive position.** xAI was a one-model lab with strong consumer
  reach through X and a large compute position, but thinner on tiers,
  modalities and enterprise evidence than the other three Western labs (Sec.
  1, Sec. 14).
- **Outlook.** The 2027 test is whether Grok 4.7's harness translates into
  enterprise/coding share and whether xAI widens the range or keeps
  concentrating on one frontier model (Sec. 25).

| xAI 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Grok 4.7 | Sep 21 | Closed, API/apps | Larger base, long-horizon RL, Grok Bot harness |
| Grok Imagine | 2026 | Product | Image/video |
| Grok Build | 2026 | Product | Coding/build agent |
| Grok Bot | 2026 | Product | Agent harness |
| Grok app | 2026 | Product | Consumer surface |

### 23.6 Microsoft (MAI)

Announced at Ignite (Nov 17):
- **Specialist models:** MAI Cyber 2 Flash (security), MAI Code 2 and MAI
  Code 2 Flash (coding), MAI Image 2.7 (image), MAI Realtime 1 (speech),
  MAI Transcribe 2 (transcription).
- **Strategy.** Microsoft's own-model effort (MAI) concentrated on
  cost-efficient **specialists** rather than a frontier general model:
  security, coding, image, realtime speech and transcription, each shipped
  through Copilot and Azure AI Foundry. That kept Microsoft out of the
  frontier race while giving it defensible, low-latency models for its own
  products (Sec. 1, Sec. 19).
- **Products:** Dragon Copilot Transcribe (clinical), Copilot stack, Azure
  AI Foundry distribution.
- **Distribution over frontier.** Foundry and the Copilot stack mean MAI
  models reach buyers through the cloud and Office/GitHub surfaces rather
  than through a standalone consumer subscription. Dragon Copilot Transcribe
  was the named clinical product (Sec. 15, Sec. 12.4).
- **Gating and access.** MAI Cyber 2 Flash is the cyber specialist that fits
  the year's pattern of gated specialist release alongside Gemini Titanium
  and Claude Mythos 5.2 (Sec. 4, Sec. 23.29). The other MAI models were
  presented as product/Foundry components; no independent evaluation was
  reported in this document (Sec. 3).
- **Open weights:** none.
- **Shipped versus delayed.** All five specialists were announced at Ignite
  on Nov 17; the sources do not record a delay for the MAI line, but they
  also do not give separate GA dates or prices, so the anniversary date is
  the only firm one (Sec. 20).
- **Competitive position.** Microsoft was a distributor first and a model
  builder second: its own specialists supported Copilot, while Azure offered
  OpenAI, Anthropic (via Foundry) and others. Its weakness was the absence of
  a published frontier model and of open weights; its strength was channel
  reach (Sec. 1, Sec. 14).
- **Outlook.** Watch whether MAI moves from specialist components to a
  general flagship and whether security/coding specialists are sold
  standalone; the Foundry channel makes either plausible (Sec. 25).

| Microsoft 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| MAI Cyber 2 Flash | Nov 17 | Closed (product/Foundry) | Security specialist, gated domain |
| MAI Code 2 / Code 2 Flash | Nov 17 | Closed (product/Foundry) | Coding tiers |
| MAI Image 2.7 | Nov 17 | Closed (product/Foundry) | Image |
| MAI Realtime 1 | Nov 17 | Closed (product/Foundry) | Speech/realtime |
| MAI Transcribe 2 | Nov 17 | Closed (product/Foundry) | Transcription |
| Dragon Copilot Transcribe | 2026 | Product | Clinical transcription |
| Azure AI Foundry distribution | 2026 | Platform | Multi-vendor channel |

### 23.7 Amazon

- **Strategy.** Amazon combined a closed, cloud-served **Nova** line with
  its first internally built open-weight release (Ergo) and Bedrock as the
  multi-vendor distribution layer. The open release was targeted at coding
  and agents, not at general chat, and Alexa+ was the consumer push (Sec. 1,
  Sec. 6, Sec. 19).
- **Ergo-1.0** (Dec 1): 1.1T total / 55B active MoE, custom licence —
  Amazon's **first open-weight model** (HF `Ergo`, author Amazon-FMR).
- **Ergo details and reception.** The licence is the **Amazon Ergo Open
  Weight License**, a custom term rather than Apache/MIT. HF labels the
  repo at 1,106B parameters; it recorded **3,278 likes and 58.7K 30-day
  downloads** in the Dec 16 snapshot (31st on the trending list). Its
  agentic/coding claims were vendor-reported, and 1.1T parameters make it a
  cloud/self-host release rather than a local one (Sec. 6, Sec. 22.1).
- **Nova range:** Nova 2 Lite, Nova 2 Sonic (speech), Nova 2.5 Sonic,
  Nova Lite / Micro / Pro, Nova Multimodal Embeddings.
- **Nova roles.** Lite/Micro/Pro cover the price ladder; Sonic and 2.5 Sonic
  cover speech/realtime voice; Multimodal Embeddings covers retrieval. The
  Nova line stayed mostly API/cloud-served through Bedrock rather than open
  (Sec. 12.4, Sec. 17).
- **Products:** Bedrock, Alexa+ (Nova-powered), AWS agent stack.
- **Open weights:** Ergo open (custom licence); Nova mostly API.
- **Cautions.** The custom Ergo licence needs legal review before
  redistribution, and its size implies cloud or serious hardware; Nova's
  "mostly API" posture leaves Amazon with a thinner permissive tier than
  Alibaba or DeepSeek (Sec. 6, Sec. 14). Amazon's $50B investment in OpenAI,
  partly IPO-conditioned, was a separate reported exposure (Sec. 14.4).
- **Competitive position.** Bedrock gave Amazon distribution without needing
  to win the model race; Ergo gave it a credible open-weight story; Alexa+
  gave it a consumer surface. It lacked a frontier-tier flagship and a broad
  permissive model family (Sec. 1, Sec. 19).
- **Outlook.** Whether Ergo becomes a family (smaller permissive siblings)
  and whether Nova Sonic/2.5 keeps pace with Gemini Live and MAI Realtime
  are the 2027 tells (Sec. 23.29).

| Amazon 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Ergo-1.0 | Dec 1 | Open weights, custom | 1.1T/55B MoE, coding/agent focus |
| Nova 2 Lite | 2026 | Closed/API | Nova 2 tier |
| Nova 2 Sonic / 2.5 Sonic | 2026 | Closed/API | Speech/realtime |
| Nova Lite / Micro / Pro | 2026 | Closed/API | Price ladder |
| Nova Multimodal Embeddings | 2026 | Closed/API | Retrieval embeddings |
| Bedrock | 2026 | Platform | Multi-vendor distribution |
| Alexa+ | 2026 | Product | Nova-powered assistant |

### 23.8 NVIDIA

- **Strategy.** NVIDIA sold compute and the model layer around it: open
  checkpoints plus data and recipes (Nemotron), world foundation models for
  physical AI (Cosmos), and the NIM/NeMo/Isaac toolchain that makes NVIDIA
  hardware the easiest place to run them. The open cadence was a demand
  driver for GPUs, not a challenge to the frontier labs (Sec. 1, Sec. 6,
  Sec. 11).
- **Nemotron 3 Ultra** (550B / 55B, hybrid Mamba-Transformer,
  OpenMDW-1.1): weights + training data + recipes released.
- **Why the recipe release mattered.** Nemotron 3 Ultra was one of only two
  visible releases that shipped **data and recipes** as well as weights (with
  AI2's Molmo 3), making it the clearest counterexample to weights-only
  "open". OpenMDW-1.1 is an open-model licence, not plain Apache/MIT, and its
  benchmarks were vendor-reported (Sec. 5, Sec. 6).
- **Cosmos 3:** world foundation models for physical AI / robotics.
- **Cosmos 3 scope.** An "omnimodel" unifying vision reasoning, multimodal
  generation and action prediction for robotics, autonomous vehicles,
  industrial automation and synthetic data. It is a simulator, not an agent:
  it supports training, planning and evaluation but does not choose goals
  (Sec. 8.5, Sec. 12.3).
- **Products:** NIM microservices, NeMo, Isaac GR00T robotics stack.
- **Shipped versus delayed.** Nemotron 3 Ultra is dated June in the timeline
  (Sec. 20); the sources record no delay. Cosmos 3 and the NIM/NeMo/Isaac
  stack are product releases rather than dated model launches in this
  document.
- **Open weights:** strong open release cadence.
- **Controversies and cautions.** NVIDIA's central position in the year's
  economics — $115.8B quarterly revenue in the quarter ended Oct 25
  (+103% y/y, reported), $130B guidance, and a $30B OpenAI investment —
  drew circularity scrutiny even though it was not a model-controversy (Sec.
  14.4–14.5). Its own model benchmarks were vendor-reported (Sec. 3).
- **Competitive position.** NVIDIA had no frontier chat model, but it had the
  strongest open-weights-plus-recipes story and the default robotics stack;
  its model work reinforced the hardware moat (Sec. 11, Sec. 19).
- **Outlook.** Watch whether Nemotron 4 keeps the data/recipes policy and
  whether Cosmos-class world models show up in evaluation as well as
  synthetic data (Sec. 12.3, Sec. 25).

| NVIDIA 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Nemotron 3 Ultra | Jun | Open weights + data + recipes | 550B/55B, hybrid Mamba-Transformer, OpenMDW-1.1 |
| Cosmos 3 | 2026 | Open, world models | Physical AI/robotics, omnimodel |
| NIM microservices | 2026 | Product | Inference packaging |
| NeMo | 2026 | Product | Model training/customisation |
| Isaac GR00T | 2026 | Product | Robotics stack |

### 23.9 Mistral AI (France)

- **Strategy.** Mistral specialised rather than chased the frontier: a
  reasoning-effort flagship (Large 4), a strong audio/voice line (Voxtral,
  Voice Agents) and enterprise platform features (managed search, managed
  deployments, secrets, workflow tooling). It was the EU's visible frontier
  candidate and a GPAI Code signatory, but no 2026 Mistral open model matched
  the Chinese flagships (Sec. 6, Sec. 19).
- **Flagship:** Mistral Large 4 (Oct 6 preview; reasoning-effort controls
  added Oct 29).
- **Why effort controls matter.** Adding reasoning-effort controls on Oct 29
  put Mistral in the year's "effort is a user-facing dial" pattern alongside
  GPT-6.3's `low`–`max`. It makes cost-per-task a matter of configuration,
  not just model choice (Sec. 3, Sec. 7.6).
- **Audio / speech:** Voxtral 3 (Oct 20, audio understanding) and
  **Voice Agents** (Oct 20, real-time voice agent platform).
- **Voice positioning.** Voxtral 3 covered audio understanding and Voice
  Agents the real-time agent platform, alongside Gemini Live/Duplex, MAI
  Realtime and Nova Sonic. Mistral's edge was EU-hosted, enterprise-facing
  voice rather than consumer distribution (Sec. 12.4, Sec. 23.29).
- **Platform products:** Managed Search Index (Oct 30), Managed
  Deployments (self-hosted models), Secrets Manager, Workflow Visualizer.
- **Platform read.** Managed Search Index, Managed Deployments, Secrets
  Manager and a Workflow Visualizer made Mistral a deployment platform for
  regulated enterprises, not only a model vendor. The "Managed" naming
  signals operational control, residency and self-hosting as the pitch (Sec.
  14, Sec. 19).
- **Open weights:** Medium/Small lines continued; no 2026 frontier open
  LLM matching the Chinese open flagships.
- **Shipped versus delayed.** Large 4 previewed Oct 6 with effort controls
  added Oct 29 (a later feature, not a new model); the platform features and
  Voxtral 3/Voice Agents all date to October. No Mistral delay is recorded
  in the sources (Sec. 20).
- **Cautions.** The EU's regulatory-first position and Mistral's
  compliance-heavy pitch raise fixed cost; the firm did not ship a frontier
  open LLM, and its 2026 audio/voice claims were vendor-reported (Sec. 10,
  Sec. 19).
- **Competitive position.** Mistral led the EU in frontier-adjacent models
  and enterprise deployment, but trailed US and Chinese labs on scale,
  openness and media breadth (Sec. 19.3).
- **Outlook.** Whether Large 4 reaches GA, whether Voice Agents win EU
  enterprise deals, and whether Mistral reopens a frontier permissive line
  are the 2027 questions (Sec. 25).

| Mistral 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Mistral Large 4 | Oct 6 preview | Closed/API | Reasoning-effort controls added Oct 29 |
| Voxtral 3 | Oct 20 | Product/API | Audio understanding |
| Voice Agents | Oct 20 | Platform | Real-time voice agents |
| Managed Search Index | Oct 30 | Platform | Enterprise search |
| Managed Deployments | 2026 | Platform | Self-hosted models |
| Secrets Manager / Workflow Visualizer | 2026 | Platform | Enterprise tooling |
| Medium / Small lines | 2026 | Open weights (continued) | Not frontier-matching |

### 23.10 Cohere

- **Strategy.** Cohere stayed an enterprise/RAG and speech specialist with
  private deployments (North), rather than a frontier or consumer lab. The
  open release of the year was a speech model, not an LLM, which matched the
  company's enterprise speech and retrieval focus (Sec. 12.4, Sec. 19.4).
- **cohere-transcribe-2.0** (2.15B, Apache-2.0): speech recognition, one
  of the top trending speech models on HF (1.1K likes, 33K downloads/30d).
- **HF detail.** The Dec 16 snapshot lists 1,110 likes and 33.3K 30-day
  downloads, 15th on the trending list and the only Cohere model in the top
  40. A 2.15B Apache-2.0 ASR model with a permissive licence made it an
  easy local default (Sec. 22.1).
- **Command/enterprise RAG family continued; focus on enterprise deployment
  (North, private deployments).**
- **Product read.** Command and the RAG tooling served enterprise search and
  grounded Q&A; North was the deployment/agent surface; private deployments
  addressed data residency and procurement (Sec. 14.2, Sec. 19.4).
- **Shipped versus delayed.** The speech release is dated in the HF snapshot
  (Nov–Dec window); the sources give no separate launch date for a 2026
  Command model, so the enterprise family is recorded as "continued" rather
  than as a dated release (Sec. 20).
- **Open weights.** Apache-2.0 for the transcribe model; the enterprise
  Command line remained a hosted/private-deployment product.
- **Cautions.** Cohere is Canada's most visible model company but did not
  compete at the frontier; its HF traction (33.3K downloads) was real but
  far below Qwen4 or DeepSeek. As a speech model, it competes with Gemini
  Transcribe, MAI Transcribe 2 and open whisper.cpp-style stacks (Sec. 22,
  Sec. 12.4).
- **Competitive position and outlook.** Cohere was a specialist with a
  defensible enterprise niche; 2027 depends on whether enterprise
  deployment beats clouds that bundle ASR and RAG for free (Sec. 19.4, Sec.
  25).

| Cohere 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| cohere-transcribe-2.0 | 2026 (HF trending) | Open, Apache-2.0 | 2.15B ASR; 1,110 likes, 33.3K DL/30d |
| Command family | 2026 | Hosted/private | Enterprise RAG continued |
| North | 2026 | Product | Enterprise deployment surface |

### 23.11 Stability AI (UK)

- **Strategy.** Stability pivoted from the open image leadership it held
  through SD 3.5 (Oct 2024) to **audio** and enterprise licensing. Its 2026
  releases were audio generators and super-resolution models; its image
  repositories were hardware ports rather than new base models, and FLUX and
  others took the open-image lead (Sec. 12.2, Sec. 19.3).
- **Stable Audio 3** (May 20): Small (568M), Small SFX, Medium (2.3B)
  open under Stable Audio Community Licence; Large hosted-only. Up to
  6 min 20 s, inpainting/continuation, licensed-data training. SAME-L
  (852M) and SAME-S (108M) also released May 17.
- **What shipped versus stayed hosted.** Small, Small SFX and Medium were
  open under the Community Licence; Large was hosted-only. The line covered
  up to 6 min 20 s, inpainting/continuation and licensed-data training, and
  SAME-L/SAME-S (May 17) added a separate audio family. "Community Licence"
  is not Apache/MIT, so redistribution needs a read of the terms (Sec. 6,
  Sec. 12.5).
- **No new open image model** since SD 3.5 (Oct 2024); 2026 image repos
  are hardware ports (AMD NPU / TensorRT), e.g. SD 3.5 Medium NPU
  (Oct–Nov). Company pivoted toward enterprise and audio; FLUX and others
  took the open-image lead.
- **Cautions.** The licensed-data-training claim is a vendor statement and
  does not settle the wider music-rights disputes tracked in the data-deal
  record; Stability is UK-based, not EU, so the EU regulatory comparison
  does not apply directly (Sec. 10.6, Sec. 19.3).
- **Competitive position.** Stability remained relevant in open audio but
  ceded image; it was neither a frontier lab nor a broad platform (Sec. 19.4).
- **Outlook.** The 2027 question is whether an open audio niche survives
  Google Lyria, ByteDance Seed Audio and licensed commercial catalogues
  (Sec. 12.5, Sec. 25).

| Stability 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| SAME-L / SAME-S | May 17 | Open, community terms | 852M / 108M audio |
| Stable Audio 3 Small / Small SFX | May 20 | Open, Community Licence | 568M |
| Stable Audio 3 Medium | May 20 | Open, Community Licence | 2.3B |
| Stable Audio 3 Large | May 20 | Hosted-only | Up to 6 min 20 s, continuation |
| SD 3.5 Medium NPU | Oct–Nov | Port | AMD NPU / TensorRT port, not a new model |

### 23.12 Thinking Machines (US)

- **Strategy.** A research shop built around **looped** (recurrently reused
  middle-layer) transformers and "sequentially-adaptive" depth, releasing a
  compact open model with its base checkpoint so the architecture could be
  studied. The pitch was architectural efficiency, not frontier scale (Sec.
  5, Sec. 7.3).
- **Inkling-2-Mini** (26.4B total / 3.4B active, looped transformer) and
  Base, Apache-2.0; ~4.5K likes and top-30 trending on HF.
- **HF detail.** The Dec 16 snapshot records 4,522 likes for Inkling-2-Mini
  (26th) and 466 likes / 5,783 30-day downloads for Inkling-2-Mini-Base
  (12th). Apache-2.0 and a home-runnable footprint made it a local-research
  favourite rather than a production default (Sec. 22.1, Sec. 17).
- **Shipped versus delayed.** Mini and Base are the 2026 releases recorded
  here; the sources give no delay. The release is a research-shop checkpoint,
  not a frontier competitor, and benchmark coverage is thinner than for the
  Chinese flagships (Sec. 6).
- **Open weights.** Apache-2.0 for both Mini and Base — permissive, unlike
  the custom licences that spread across the Chinese flagship tier.
- **Cautions.** Looped architectures are promising but lightly evaluated;
  the ~4.5K likes measure attention, not quality. No named independent
  benchmark appears in the sources (Sec. 3, Sec. 22.3).
- **Competitive position and outlook.** Thinking Machines was the clearest
  Western example of an architecture-first research lab; whether looped
  designs scale into a frontier-relevant efficiency win is a 2027 question
  (Sec. 7.3, Sec. 25).

| Thinking Machines 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Inkling-2-Mini | 2026 | Open, Apache-2.0 | 26.4B/3.4B active, looped transformer; 4,522 likes |
| Inkling-2-Mini-Base | 2026 | Open, Apache-2.0 | Base checkpoint; 466 likes, 5,783 DL/30d |

### 23.13 AI2 (Allen Institute for AI)

- **Strategy.** AI2 shipped a small, fully open vision-language family with
  **weights, data and code**, aimed at reproducibility and local/education
  use rather than frontier scores. It was one of only two visible 2026
  releases that included data and recipes (with NVIDIA's Nemotron 3 Ultra)
  (Sec. 5, Sec. 6).
- **Molmo 3** (4B / 8B): weights + data + code released; runs on a Mac
  via Ollama. Fully open vision-language family.
- **Why it stood out.** At 4B/8B it runs on a Mac via Ollama, and the data
  and code release makes it testable and reproducible in a way weights-only
  models are not. It is a nonprofit research release, not a commercial
  flagship, so its benchmarks were not part of the frontier comparison (Sec.
  5, Sec. 17).
- **Shipped versus delayed.** Molmo 3 is recorded as a 2026 release with no
  delay; the sources do not give a day-level date (Sec. 20).
- **Open weights.** Yes — permissive, with data and code; "fully open" in the
  narrow sense of reproducibility, not necessarily a frontier licence (Sec.
  6).
- **Cautions.** Small parameter count and vision-language focus limit
  comparisons with reasoning flagships; the value is openness and local
  runnability (Sec. 6, Sec. 17).
- **Competitive position and outlook.** AI2 anchored the fully-open Western
  tier alongside NVIDIA, Meta and Thinking Machines; the 2027 question is
  whether small fully-open VLMs stay competitive as frontier models grow
  (Sec. 19, Sec. 25).

| AI2 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Molmo 3 4B / 8B | 2026 | Open, fully open | Weights + data + code; Mac via Ollama |

### 23.14 Cloudflare

- **Strategy.** Cloudflare entered the model layer from the edge: small
  Apache-2.0 checkpoints (`clef`) aimed at **decision**, routing and
  agent-gateway workloads where a cheap classifier-style call runs close to
  users. clef-2 was built on a Qwen4 MoE, so the play was application and
  distribution, not base-model research (Sec. 5, Sec. 17).
- **clef family:** clef (27B), clef-omni (30B MoE / 3B active),
  clef-flash (9B), and **clef-2** (Qwen4-MoE-based "decision model",
  Apache-2.0; one of the most-noticed new entrants on HF).
- **HF footprint.** clef-2 recorded 420 likes and 2,170 30-day downloads
  (14th on the Dec 16 trending list) — modest volume but high visibility for
  a new entrant (Sec. 22.1).
- **Positioned around edge/agent-routing and "decision" workloads.**
- **Why "decision" models.** A yes/no or route/probability model with no
  long output is cheap per call and fits gateways and edge policies; clef-2
  joined Gemini Decision 2, Ant's LemonDecider and Shanghai AI Lab's
  Sage-Decision-1.5 in that class (Sec. 23.3, Sec. 23.24, Sec. 23.28).
- **Shipped versus delayed.** The clef family is recorded as a 2026 release
  set with no delay; no day-level dates appear in the sources (Sec. 20).
- **Open weights.** Apache-2.0 across the clef line; clef-2's Qwen4 base
  means it is a derivative, so upstream terms still matter (Sec. 6).
- **Cautions.** Being Qwen4-MoE-based, clef-2 inherits a base it did not
  train; the "decision model" label is a product category, not a benchmark
  standard, and evaluation coverage is thin (Sec. 3, Sec. 22.3).
- **Competitive position and outlook.** Cloudflare was a new entrant with a
  distribution advantage at the edge; whether decision models become a
  standard cloud primitive is a 2027 question (Sec. 25).

| Cloudflare 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| clef | 2026 | Open weights | 27B |
| clef-omni | 2026 | Open weights | 30B MoE / 3B active |
| clef-flash | 2026 | Open weights | 9B |
| clef-2 | 2026 | Open, Apache-2.0 | Qwen4-MoE-based decision model; 420 likes, 2,170 DL/30d |

### 23.15 DeepSeek

- **Strategy.** DeepSeek stayed the permissive exception: frontier-adjacent
  open weights under MIT, multimodal and agentic, at a cost per task that set
  the year's price benchmark. It shipped rapid point revisions of one family
  and let quantised derivatives spread on Hugging Face rather than policing
  the ecosystem (Sec. 1, Sec. 6, Sec. 14).
- **V4.1-Flash** (MIT-licensed multimodal MoE) → V4.1-Flash-1017 →
  **V4.1-Flash-1214** (Dec 12; 3.3K likes and 44.5K downloads within
  days, #1 on HF trending). API IDs include `deepseek-flash` and
  `deepseek-v4-pro`; V4-Pro being phased out.
- **The 550B MoE and the price anchor.** The V4.1-Flash line is a ~550B MoE
  under MIT, vendor-tracked at roughly **$0.86 per Artificial Analysis
  Intelligence Index task** against peers at $3–4 — about a quarter of the
  cost. That made a cheap open model a default rather than a fallback (Sec.
  3, Sec. 6, Sec. 14.1).
- **Date and snapshot conflicts.** The 1214 checkpoint is dated Dec 12 here
  and in Sec. 1 but Dec 14 in Sec. 20; the "3.3K likes / 44.5K downloads
  within days" figure differs from the Dec 16 snapshot (2,960 likes, 22K
  downloads, #1). Date and source matter as much as the number (Sec. 20,
  Sec. 22).
- **Specialisation:** vision-language/agentic work (HF task tag
  image-text-to-text); unquantised and quantised derivatives dominate
  local-run rankings.
- **HF derivatives.** DeepSeek-V4.1-Flash-1214's GGUF (unsloth, 282 likes,
  32.5K DL), an "Uncensored" build (410 likes, labelled 763B) and an
  Uncensored GSQ-RCO GGUF (359 likes) sat in the top 40 alongside the
  original. The derivative class — quantised, uncensored — is where local
  users met the model (Sec. 22.1).
- **Open weights:** yes, MIT; among the most-copied families on HF.
- **Policy caveat.** DeepSeek's risk-policy summary (Dec 3) says it may
  withhold weights for models at the global frontier in a risk area, so MIT
  on released checkpoints is not a guarantee for the next release (Sec. 4,
  Sec. 9).
- **Silicon note.** DeepSeek reportedly ran V4.1-Flash inference on Huawei
  Ascend 950DT; frontier pre-training still leaned on NVIDIA GPUs, and
  domestic tokens/s claims are vendor-reported (Sec. 11.5, Sec. 19.2).
- **Competitive position.** DeepSeek led the permissive tier on cost and
  adoption and put price pressure on closed APIs, while staying behind the
  closed frontier on hard science and lacking an audio/video line (Sec. 1,
  Sec. 6).
- **Outlook.** Whether MIT continues for the next frontier release, and
  whether the $0.86/task anchor survives deeper reasoning-effort modes, are
  the 2027 tells (Sec. 14.1, Sec. 25).

| DeepSeek 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| V4.1-Flash | Oct | Open, MIT | Multimodal MoE, ~550B; ~$0.86/task |
| V4.1-Flash-1017 | 2026 | Open, MIT | Point revision |
| V4.1-Flash-1214 | Dec 12 | Open, MIT | #1 HF trending; 2,960 likes, 22K DL at snapshot |
| `deepseek-flash` API | 2026 | API | API ID |
| `deepseek-v4-pro` API | 2026 | API, being phased out | V4-Pro retirement |

### 23.16 Moonshot AI (Kimi)

- **Strategy.** Moonshot shipped an API-first flagship (Kimi K3, then K3.1
  Pro), released weights after launch, and used a restricted MIT-style
  licence with a hosted-revenue threshold. It was the strategy's clearest
  success: the only Chinese flagship of 2026 that is open-weight, and the top
  open model on Artificial Analysis (Sec. 1, Sec. 6).
- **Kimi K3**, then **Kimi K3.1 Pro** (2.8T total / 104B active, 1M ctx,
  multimodal): API-first launch, open weights shipped Nov 2; top open
  model on Artificial Analysis. The only Chinese flagship of the year
  that is open-weight.
- **The delay pattern.** Kimi K3 shipped weights roughly **11 days** after
  launch in July; K3.1 Pro's weights arrived Nov 2 after an API-first launch.
  Artificial Analysis (Dec 11) put Chinese flagship weight delays at 10 days
  to ~3.5 weeks, if at all — Moonshot was at the fast end (Sec. 6, Sec. 20).
- **Licence.** MIT-style but restrictive: commercial use is limited and a
  separate deal is required above $20M hosted revenue — a term aimed at
  inference providers rather than individual researchers (Sec. 4, Sec. 6).
- **Specs read.** 2.8T total / 104B active gives frontier-scale capacity at
  sparse active cost, and 1M context plus multimodal input matches the
  closed flagships' headline specs. Full-precision self-hosting is expensive,
  so the open checkpoint mainly helps cloud providers and quantisers (Sec.
  6, Sec. 17).
- **Shipped versus delayed.** K3 weights (July, ~11 days) and K3.1 Pro
  weights (Nov 2) both shipped; the 2.8T flagship is the only Chinese
  flagship that opened in 2026 (Sec. 1).
- **Cautions.** "Top open model" is an index claim; vendor benchmarks were
  not independently reproduced, and the licence's $20M threshold complicates
  resale. The open weights are not training data or recipes (Sec. 3, Sec.
  6).
- **Competitive position.** Moonshot paired frontier-adjacent open weights
  with a commercial licence, putting it between DeepSeek's permissive MIT
  and Qwen/Z.ai/MiniMax's closed-then-open flagships (Sec. 1, Sec. 6).
- **Outlook.** Whether K4 keeps the weights-later cadence and whether the
  $20M hosted-revenue term is tested by providers are the 2027 questions
  (Sec. 25).

| Moonshot 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Kimi K3 | Jul | Open weights | Weights ~11 days post-launch |
| Kimi K3.1 Pro | Nov 2 (weights) | Open, restricted MIT-style | 2.8T/104B, 1M ctx, multimodal; top open on AA |
| Kimi K3.1 Pro API | 2026 | API-first | Separate deal above $20M hosted revenue |

### 23.17 Alibaba (Qwen)

- **Strategy.** Alibaba ran a two-sided play: a proprietary multimodal
  flagship (Qwen4-Max) for API revenue and a permissive small/mid open model
  (Qwen4-35B-A3B) to seed the ecosystem. The open model became the year's
  most viral release and the base of Hugging Face's derivative economy (Sec.
  1, Sec. 6, Sec. 22).
- **Flagships:** **Qwen4-Max** (Nov 16, proprietary multimodal);
  **Qwen4-35B-A3B** (early Dec, Apache-2.0, native multimodal) — the
  most viral open model of the year, spawning 15+ of HF's top 40.
- **Qwen4-35B-A3B detail.** 35B total / ~3B active plus a 20B n-gram
  embedding, native 1M context, multimodal, ~24GB to run; day-one support in
  Ollama, llama.cpp, vLLM, SGLang and MLX, with an official FP8 build after.
  The unsloth GGUF alone hit **31.9M downloads in 30 days**; the base had
  9,997 likes and 332K downloads, and uncensored/abliterated/quantised copies
  filled the top 40 (Sec. 22.1).
- **Qwen3.8 range:** Qwen3.8-Max, Qwen3.8-Flash-Next, 27B, 9B etc.;
  **qwen-audio-3.1-understanding** for audio understanding.
- **Qwen3.8 role.** The 3.8 family (Max, Flash-Next, 27B, 9B) supplied the
  previous-generation line and the base for downstream work — Shanghai AI
  Lab's Sage-Decision-1.5 is fine-tuned from it, for example — while
  qwen-audio-3.1-understanding covered audio input (Sec. 23.28, Sec. 12.4).
- **Products:** Qwen app/API, ModelScope, on-device models; **Apple
  Intelligence in China runs on Qwen in Siri** (iOS/iPadOS/macOS 27.3,
  Dec 14–16).
- **Apple deal read.** Apple Intelligence in China calling Qwen was a hosted
  API deal, not an open-weight handset model; it put Alibaba in the
  distribution position Google and OpenAI held elsewhere (Sec. 15.1, Sec.
  23.29).
- **Open weights:** strong Apache-2.0 cadence (35B-A3B, FP8 builds etc.).
- **Cautions.** The flagship Qwen4-Max was proprietary, so "Qwen is open"
  described the small tier, not the top; 35B active/4-bit serving is not
  comparable to frontier science reasoning, and uncensored derivatives raised
  misuse questions (Sec. 6, Sec. 22.3).
- **Competitive position and outlook.** Qwen led open-model adoption, local
  inference and derivative volume; 2027 tests whether Qwen5 opens flagships
  and whether ModelScope/Apple deals hold against US and Chinese rivals (Sec.
  1, Sec. 25).

| Alibaba 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Qwen3.8 Max / Flash-Next / 27B / 9B | 2026 | Mixed | Max base weights in Nov |
| qwen-audio-3.1-understanding | 2026 | API/product | Audio understanding |
| Qwen4-Max | Nov 16 | Proprietary | Multimodal flagship |
| Qwen4-35B-A3B | Dec 4 | Open, Apache-2.0 | 35B/3B active, 1M ctx, ~24GB; 15+ HF top 40 |
| Apple Intelligence in China (Qwen) | Dec 14–16 | Hosted deal | Siri on iOS/iPadOS/macOS 27.3 |

### 23.18 Z.ai / Zhipu (GLM)

- **Strategy.** Z.ai shipped a strong cyber-capable open model under a
  tightened licence, then a closed point release: GLM-5.3 open in October
  after an August delay, GLM-5.4 API-only in December. It kept a permissive
  small sibling (GLM-5.3 Flash, MIT) while the flagship licence added a
  security-review clause (Sec. 4, Sec. 6).
- **GLM-5.2 base** (used by Shanghai AI Lab's Atria Dawn); **GLM-5.3**
  (744B / 40B, custom MIT-like licence with security-review clause;
  weights released Oct); GLM-5.3 Flash; **GLM-5.4** (Dec 2, API-only).
- **Cyber result.** GLM-5.3 was the top open model on **Epoch's cyber index**
  in October, with Tencent Hy4 second. That is a domain result, not general
  capability, but it made GLM-5.3 the year's clearest dual-use open release
  precisely because the licence and the cyber strength arrived together (Sec.
  1, Sec. 4, Sec. 6).
- **Delay and licence.** Launch was August; weights arrived in October under
  a custom MIT-like licence with a security-review clause — not plain MIT,
  and a gate in licence form (Sec. 20).
- **GLM-Image.** Z.ai reported GLM-Image trained entirely on Huawei Ascend
  (Jan), a domestic-silicon data point separate from GLM-5.3 itself (Sec.
  10.4, Sec. 19.2).
- **Shipped versus delayed.** GLM-5.3 weights (October) and GLM-5.4 (Dec 2,
  API-only) shipped; the GLM-5.4 open status is not recorded. GLM-5.3 Flash
  stayed MIT (Sec. 6).
- **Cautions.** The security-review clause complicates deployment; the cyber
  ranking is one index; and "open" for GLM-5.3 needed four qualifiers
  (weights not data, licence, context, footprint) (Sec. 6).
- **Competitive position and outlook.** Z.ai was the dual-use open leader
  and a top cyber vendor; whether GLM-6 opens and whether the review clause
  spreads are open questions (Sec. 4, Sec. 25).

| Z.ai 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| GLM-5.2 | 2026 | Base model | Used by Atria Dawn |
| GLM-5.3 | Aug launch, Oct weights | Open, custom | 744B/40B; top open on Epoch cyber index |
| GLM-5.3 Flash | 2026 | Open, MIT | Permissive small sibling |
| GLM-5.4 | Dec 2 | API-only | Flagship point release |
| GLM-Image | Jan | Model | Trained entirely on Huawei Ascend |

### 23.19 MiniMax

- **Strategy.** MiniMax started the year's "API-first, weights later"
  playbook with M2.7 in March, kept a small open multimodal model (M3.1
  Flash) on community terms, and launched its largest flagship (M4) closed
  with weights delayed for safety review. Its heritage is audio/speech, now
  folded into app and API products (Sec. 1, Sec. 6).
- **MiniMax-M4** (Dec 4: 2.74T total / 66B active, 1M ctx, five thinking
  levels); **M3.1 Flash** (~428B, multimodal, community licence);
  M2.7 / M3 weights delayed for safety review.
- **M4 read.** 2.74T/66B active, 1M context and five thinking levels put M4
  at the top of MiniMax's range; launching it proprietary with cyber
  abilities restricted and weights delayed made it one of the year's three
  clearest capability gates (with Titanium and Mythos) (Sec. 4).
- **Community licence.** M3.1 Flash's MiniMax Community License replaced
  modified MIT; M2.7 (March) began the delay pattern and M3 (June) followed
  with delayed weights (Sec. 6).
- **Audio / speech heritage.** Speech 02/2.5 continued in app/API products;
  the speech line was the firm's original differentiator before the
  flagship LLM push (Sec. 12.4).
- **Shipped versus delayed.** M2.7 API (March), M3 API (June with delayed
  weights), M3.1 Flash (~428B, October), M4 (Dec 4, weights delayed for
  safety review). The December flagship is the open question into 2027 (Sec.
  6, Sec. 20).
- **Cautions.** M4 is proprietary and gated; M3.1 Flash's community terms
  are not OSI-style; "five thinking levels" is a vendor framing, not a
  benchmark equivalent to effort dials elsewhere (Sec. 3, Sec. 6).
- **Competitive position and outlook.** MiniMax traded openness for revenue
  and safety oversight at the flagship end while keeping a community-licensed
  mid model; 2027 asks whether M4 weights ever arrive (Sec. 1, Sec. 25).

| MiniMax 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| M2.7 | Mar | API-first | Begins weights-later pattern |
| M3 | Jun | Delayed weights | Safety review |
| M3.1 Flash | Oct | Open-ish, Community License | ~428B, multimodal |
| MiniMax-M4 | Dec 4 | Proprietary | 2.74T/66B, 1M ctx, five thinking levels; weights delayed |
| Speech 02 / 2.5 | 2026 | App/API | Audio/speech heritage |

### 23.20 Tencent (Hunyuan → Hy)

- **Strategy.** Tencent rebranded Hunyuan to **Hy** and shipped two open
  multimodal flagships (Hy3, Hy4), then a run of audio/vision specialists.
  The distribution channel was WeChat and the Yuanbao app plus Tencent Cloud,
  which is why computer use, image understanding and e-commerce vision
  featured in the line-up (Sec. 6, Sec. 15).
- **Rebranded Hunyuan to Hy. Hy3** (295B / 21B, Apache-2.0);
  **Hy4** (Nov 4, 770B, image understanding + computer use,
  $0.834/$2.501 per Mtok).
- **Hy4 read.** 770B parameters at roughly **462GB in 4-bit**, permissive
  weights, image understanding and computer use; vendor-listed at $0.834 /
  $2.501 per Mtok. It was second on Epoch's October cyber index behind
  GLM-5.3, an odd pairing of permissive licence and cyber capability (Sec.
  1, Sec. 6).
- **A dated tension.** Hy4 is dated Nov 4 here but is described as second on
  Epoch's October cyber index in Sec. 1 and Sec. 6; the document flags the
  conflict rather than resolving it (Sec. 20).
- **Specialists:** Hy ASR 3.0 (Dec 14), LIVoice-Simul-4B (real-time
  audio-to-audio, Dec 14), WeMM-Embedding-Omni-0.9B, WeMM-Ecom-35B-A3B
  (vision-language / e-commerce).
- **Speech and vision.** Hy ASR 3.0 covered 9 major Chinese dialect regions;
  LIVoice-Simul-4B handled real-time audio-to-audio; WeMM handled omni
  embeddings and e-commerce vision. Dialect coverage was notable because
  audio performance remained uneven across languages and dialects (Sec.
  12.4).
- **Products:** Yuanbao app, Tencent Cloud, WeChat integrations.
- **Shipped versus delayed.** Hy3 and Hy4 weights shipped; the Dec 14
  specialists shipped; the sources record no Tencent delay (Sec. 20).
- **Open weights.** Hy3 (Apache-2.0) and Hy4 (permissive) were open; whether
  the WeMM/Hy ASR/LIVoice specialists are open is not stated in the sources
  (Sec. 6).
- **Cautions.** Hy4's 462GB footprint implies serious hardware and the
  permissive label covers weights, not training data; its cyber ranking is a
  domain result (Sec. 6).
- **Competitive position and outlook.** Tencent was the strongest
  permissive-scale Chinese release after DeepSeek and Qwen, with a WeChat
  distribution edge; 2027 asks whether Hy5 stays open and whether vision/
  e-commerce specialists become products (Sec. 6, Sec. 25).

| Tencent 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Hy3 | 2026 | Open, Apache-2.0 | 295B/21B |
| Hy4 | Nov 4 | Open, permissive | 770B, ~462GB at 4-bit, image + computer use, $0.834/$2.501 |
| Hy ASR 3.0 | Dec 14 | Product/API | 9 Chinese dialect regions |
| LIVoice-Simul-4B | Dec 14 | Product/API | Real-time audio-to-audio |
| WeMM-Embedding-Omni-0.9B | 2026 | Model | Omni embeddings |
| WeMM-Ecom-35B-A3B | 2026 | Model | Vision-language / e-commerce |

### 23.21 Baidu (ERNIE)

- **Strategy.** Baidu shipped an ERNIE flagship in May and a small permissive
  image-to-SVG model that trended, while keeping its main distribution in
  search (ERNIE Bot / Wenxiaoyan) and Baidu Cloud. Its open presence was
  narrow compared with Alibaba's or DeepSeek's (Sec. 6, Sec. 19).
- **ERNIE 5.1** (May 9).
- **Unlimited-SVG** (MIT, image-to-SVG generation; 3.4K likes on HF).
- **HF detail.** Unlimited-SVG recorded 3,386 likes and 44.1K 30-day
  downloads (20th on the Dec 16 list); it was Baidu's most visible 2026
  Hugging Face artifact (Sec. 22.1).
- **Products:** ERNIE Bot / Wenxiaoyan, Baidu Cloud. PaddlePaddle's
  **PaddleOCR-VL-1.8** (Apache-2.0) also trended on HF.
- **Tooling angle.** PaddleOCR-VL-1.8 (Apache-2.0) was an OCR/vision
  utility from the PaddlePaddle ecosystem, not a frontier model; it extended
  Baidu's open tooling beyond the single SVG release (Sec. 18).
- **Shipped versus delayed.** ERNIE 5.1 (May 9) and Unlimited-SVG shipped;
  the sources record no delay and no ERNIE open-weight release (Sec. 20).
- **Cautions.** The sources give little on ERNIE 5.1's specs, pricing or
  access beyond the date, so it should not be compared with the Western
  flagship tables; Unlimited-SVG's traction is attention on one task (Sec.
  22.3).
- **Competitive position and outlook.** Baidu remained a search/cloud
  incumbent with selective open releases; the 2027 question is whether
  ERNIE narrows the gap to Qwen and GLM or cedes the open field (Sec. 19,
  Sec. 25).

| Baidu 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| ERNIE 5.1 | May 9 | Closed/API | Flagship |
| Unlimited-SVG | 2026 | Open, MIT | Image-to-SVG; 3,386 likes, 44.1K DL/30d |
| PaddleOCR-VL-1.8 | 2026 | Open, Apache-2.0 | OCR/vision tooling, HF-trending |
| ERNIE Bot / Wenxiaoyan | 2026 | Product | Consumer/search assistant |
| Baidu Cloud | 2026 | Platform | Enterprise distribution |

### 23.22 ByteDance Seed

- **Strategy.** ByteDance concentrated on media generation and the Doubao
  app/Volcano Engine distribution rather than an open LLM flagship. Seed
  Audio 1.5 extended audio generation into video-referenced, multi-track,
  multilingual dubbing, close to the creator workflows Doubao and
  Seedream/Seedance already served (Sec. 12, Sec. 15).
- **Seed Audio 1.5** (Nov 30): audio generation with video references,
  up to 6 minutes, multi-track, dubbing in 30+ languages.
- **What it added.** Video references, up to 6 minutes, multiple tracks and
  dubbing in 30+ languages made it a post-production tool as much as a
  music generator, alongside Lyria 4 and Stable Audio 3 (Sec. 12.5).
- **Products:** Doubao, Seedream/Seedance media models, Volcano Engine.
- **Media stack.** Seedream covered images and Seedance video on the hosted
  side, and Doubao was the consumer app; Volcano Engine was the enterprise
  channel. Together they put ByteDance among the top hosted-media vendors
  (Sec. 12.2–12.3).
- **Shipped versus delayed.** Seed Audio 1.5 (Nov 30) shipped; the
  Seedream/Seedance lines are recorded as products without dated launches in
  the sources (Sec. 20).
- **Open weights.** Seed Audio 1.5 is recorded as an audio-generation
  release; the sources for this document do not describe it as open-weight,
  and no ByteDance open LLM flagship appears here (Sec. 6).
- **Cautions.** The audio line competes with Google Lyria and Stability on
  provenance and licensing; ByteDance's models were not part of the open
  flagship comparison (Sec. 12.6).
- **Competitive position and outlook.** ByteDance was a media and consumer
  distribution player; whether Seed Audio or a Seed LLM opens is a 2027
  question (Sec. 25).

| ByteDance 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Seed Audio 1.5 | Nov 30 | Product/API | Video references, 6 min, multi-track, 30+ languages |
| Doubao | 2026 | Product | Consumer assistant |
| Seedream / Seedance | 2026 | Hosted media | Image / video |
| Volcano Engine | 2026 | Platform | Enterprise channel |

### 23.23 StepFun

- **Strategy.** StepFun focused on efficient multimodal and agent models,
  with a closed flagship preview (Step 5) under a new licence and a small
  permissive Flash tier (Step 3.7 Flash). It is a mid-size Chinese lab that
  followed the API-first playbook rather than a platform giant (Sec. 6, Sec.
  19.2).
- **Step 5 Preview** (StepFun Model Licence 1.0); **Step 3.7 Flash**.
- **Licence shift.** StepFun moved from Apache 2.0 on earlier lines to a
  commercial agreement / StepFun Model Licence 1.0 for Step 5; Step 3.7
  Flash stayed Apache 2.0. Step 5 was API-only at launch (Sec. 1, Sec. 6).
- **Positioning.** "Efficient multimodal/agent" is the stated focus: small
  active footprints, agent/tool use and Flash-tier deployment rather than
  frontier scale (Sec. 17).
- **Shipped versus delayed.** Step 5 Preview and Step 3.7 Flash are the
  recorded 2026 releases; Step 5 is API-only at launch, and no open-weight
  Step 5 release is recorded (Sec. 20).
- **Cautions.** "Preview" is not GA, the model licence is commercial, and
  the sources give no independently reproduced benchmark for either model
  (Sec. 3).
- **Competitive position and outlook.** StepFun occupies the efficient
  Flash niche below Qwen/MiniMax/DeepSeek; whether Step 5 reaches GA and
  whether Step 4.x Flash stays Apache-2.0 are the 2027 tells (Sec. 25).

| StepFun 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Step 5 Preview | 2026 | Closed, API-only at launch | StepFun Model Licence 1.0 |
| Step 3.7 Flash | 2026 | Open, Apache-2.0 | Efficient multimodal/agent tier |

### 23.24 Ant Group (inclusionAI)

- **Strategy.** Ant's inclusionAI released large MIT-licensed multimodal
  models (Ling) plus vision and decision specialists, aiming at agentic and
  multimodal research rather than consumer distribution. The permissive
  licence on a 560B model made Ling one of the notable large-open releases
  (Sec. 1, Sec. 6).
- **Ling-3.2-flash** (560B / 25B, MIT, 1M ctx, native multimodal; 5.8K
  downloads, 340 likes on HF); **Ling-3.2-air** (124B / 5.5B, late Nov;
  308 likes); Ling-3.0-flash-VL; SingVL_S1_27B; LemonDecider-4B-preview
  (decision model).
- **Ling-3.2 details.** Ling-3.2-flash (Dec 7) is 560B/25B active, MIT, 1M
  context and native multimodal; Ling-3.2-air (124B/5.5B, late Nov) is the
  smaller sibling. Traction (5.8K downloads, 340 likes) was far below Qwen4's
  or DeepSeek's, so "less widely benchmarked" is the fair label (Sec. 6, Sec.
  22.1).
- **Decision and vision.** LemonDecider-4B-preview joined the year's
  decision-model class (with Cloudflare clef-2, Gemini Decision 2 and Sage-
  Decision-1.5); SingVL_S1_27B and Ling-3.0-flash-VL covered vision (Sec.
  23.14, Sec. 23.28).
- **Shipped versus delayed.** Ling-3.2-flash (Dec 7), Ling-3.2-air (late
  Nov) and the specialists shipped; the sources record no delay (Sec. 20).
- **Open weights.** MIT on Ling-3.2-flash; permissive terms on a 560B model
  made it one of the largest genuinely open releases of the year (Sec. 6).
- **Cautions.** Low HF traction means it was not widely evaluated; "native
  multimodal" signals earlier fusion, not quality (Sec. 12.1).
- **Competitive position and outlook.** Ant is a large-open player behind
  DeepSeek, Qwen and Tencent on adoption; 2027 asks whether Ling-4 keeps MIT
  and grows traction (Sec. 25).

| Ant 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Ling-3.2-flash | Dec 7 | Open, MIT | 560B/25B, 1M ctx, native multimodal; 340 likes |
| Ling-3.2-air | Late Nov | Open, MIT | 124B/5.5B; 308 likes |
| Ling-3.0-flash-VL | 2026 | Open | Vision-language |
| SingVL_S1_27B | 2026 | Open | Vision-language |
| LemonDecider-4B-preview | 2026 | Open | Decision model |

### 23.25 Meituan (LongCat)

- **Strategy.** Meituan shipped one very large permissive agent model
  (LongCat-2.5) with native W4A4 INT4 inference on Chinese chips. The point
  was agentic capability plus domestic-silicon deployment, not a full model
  family or a consumer app (Sec. 5, Sec. 6, Sec. 11).
- **LongCat-2.5** (1.6T / ~48B active, MIT, native multimodal for
  agents; W4A4 INT4 inference on Chinese chips).
- **Why it stood out.** 1.6T total / ~48B active under MIT made it one of
  the largest genuinely permissive releases of the year, and W4A4 INT4 on
  Chinese chips tied open weights to domestic inference silicon (Sec. 6, Sec.
  19.2).
- **Shipped versus delayed.** LongCat-2.5 shipped in November (no day given)
  with weights under MIT; the sources record no delay (Sec. 20).
- **Cautions.** Far beyond local inference; the agent focus complicates
  general-purpose comparison, and the Chinese-chip INT4 figures are
  vendor-reported (Sec. 6, Sec. 11.8).
- **Competitive position and outlook.** Meituan was a single-release
  player with a notable permissive large model; whether LongCat becomes a
  family is the 2027 question (Sec. 25).

| Meituan 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| LongCat-2.5 | Nov | Open, MIT | 1.6T/~48B, native multimodal, W4A4 INT4 on Chinese chips |

### 23.26 Xiaomi (MiMo)

- **Strategy.** Xiaomi moved from its open MiMo line to a proprietary flagship
  tied tightly to phones and IoT. It was the first Chinese proprietary
  flagship of the year (March) and reflected the device-first strategy of
  shipping a model for its own hardware and ecosystem (Sec. 1, Sec. 20).
- **MiMo-V2-Pro** (~Mar): Xiaomi's first proprietary flagship after the
  open MiMo line; tightly coupled to phones/IoT.
- **Why it mattered in March.** Before the Qwen4-Max/GLM-5.4/MiniMax-M4
  cluster in November–December, MiMo-V2-Pro was the first Chinese flagship
  launched proprietary in 2026; the timeline records it as "the first
  Chinese proprietary flagship" (Sec. 1, Sec. 20).
- **Shipped versus delayed.** MiMo-V2-Pro is dated around March; the
  sources record no delay and do not describe open weights for it (Sec. 20).
- **Open weights.** The earlier MiMo line was open; MiMo-V2-Pro is recorded
  as proprietary, so the open MiMo line and the proprietary flagship were
  separate tracks (Sec. 6).
- **Cautions.** The sources give no pricing, context or benchmark detail for
  MiMo-V2-Pro, so it should not be ranked against Western flagships; "tightly
  coupled to phones/IoT" is a distribution description (Sec. 3, Sec. 15).
- **Competitive position and outlook.** Xiaomi is a device company using
  models to defend an installed base, not an API vendor; the 2027 question is
  whether on-device MiMo returns to open weights (Sec. 17, Sec. 25).

| Xiaomi 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| MiMo-V2-Pro | ~Mar | Proprietary | First Chinese proprietary flagship; phones/IoT coupled |
| MiMo (earlier line) | pre-2026 | Open | Earlier open line |

### 23.27 SenseTime (SenseNova)

- **Strategy.** SenseTime concentrated on embodied AI, robotics and world
  models, with a multimodal agent flagship and a large image/vision line,
  and released its robotics framework and embodied model selectively
  (RoboRSI). It was a research-heavy player rather than a frontier chat
  vendor (Sec. 8.5, Sec. 19.2).
- **SenseNova 6.9 Flash** (multimodal agent); image: U1 Pro, U1.6 Lite,
  U1; vision models; **Kairos** world model; NEO, MARS, SI, Realita;
  **SenseNova-RoboRSI** open framework + 27B embodied model.
- **The line-up in three parts.** (1) SenseNova 6.9 Flash, a multimodal
  agent model; (2) the U1 image family (U1 Pro, U1.6 Lite, U1), vision
  models and Kairos, a world model; (3) NEO, MARS, SI, Realita and the
  RoboRSI framework plus its 27B embodied model (Sec. 12.3).
- **Why world models and robotics.** 2026's world-model thread (NVIDIA
  Cosmos 3, Genie-style interactive worlds) made robotics a consumer of
  generators and simulators; SenseTime put both a world model (Kairos) and an
  embodied 27B model next to it (Sec. 8.5, Sec. 12.3).
- **Open posture.** Selective: SenseNova-RoboRSI's framework and 27B
  embodied model were the open release; the flagship multimodal agent and
  image line are recorded as products, not open weights (Sec. 6).
- **Shipped versus delayed.** SenseNova 6.9 Flash, the U1 line, Kairos,
  NEO/MARS/SI/Realita and RoboRSI are recorded as 2026 releases; the
  sources give no day-level dates or delays (Sec. 20).
- **Cautions.** Embodied and world-model claims are hard to verify outside
  simulation; the sources give no independently reproduced numbers. The
  open framework is a research release, not a frontier checkpoint (Sec. 3,
  Sec. 9).
- **Competitive position and outlook.** SenseTime's bet is that embodied AI
  and world models become the next platform; 2027 tests whether RoboRSI
  attracts an ecosystem and whether the U1 line competes with Nano Banana and
  Seedream (Sec. 12.2, Sec. 25).

| SenseTime 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| SenseNova 6.9 Flash | 2026 | Product/API | Multimodal agent |
| U1 Pro / U1.6 Lite / U1 | 2026 | Product/API | Image family |
| Kairos | 2026 | Model | World model |
| NEO, MARS, SI, Realita | 2026 | Models | Vision/embodied/other |
| SenseNova-RoboRSI | 2026 | Open framework | + 27B embodied model |

### 23.28 Shanghai AI Laboratory (InternLM / Sage)

- **Strategy.** Shanghai AI Lab ran the year's broadest **all-open** science
  and agent programme. It built on other labs' bases where useful — GLM-5.2
  for Atria Dawn, MiniCPM-o 4.5 for Sage-Interaction, Intern-S2-Preview for
  Sage-Med, the Qwen3.8 family for Sage-Decision-1.5 — and released
  everything under MIT/Apache terms. The result was a portfolio covering
  agents, scientific perception, voice, medicine, decision models, evolution
  and visual diffusion rather than one flagship (Sec. 5, Sec. 6, Sec. 13).
- **Agentic flagship:** **Atria Dawn Preview** (Sep 11) and full
  **Atria Dawn** (Oct 23): 744B MoE built on GLM-5.2, MIT, 512K ctx;
  API-first then open weights.
- **Atria Dawn read.** A 744B MoE on GLM-5.2 with 512K context, API-first
  then open weights — the "weights later" pattern applied by a lab that then
  did open the checkpoint. MIT and 512K context made it one of the larger
  permissive agent models of the year (Sec. 6).
- **Science:** **Sage S2.1** (Oct 23) and **Sage S2.1 Flash** (Nov 16;
  321B scientific multimodal agent, MIT, 1M ctx, BF16+FP8; reads
  molecules/crystals/proteins via Sage SciPerception; 90.3 on
  MLE-bench Lite).
- **Sage science read.** SciPerception reads molecules, crystals and
  proteins, and 90.3 on MLE-bench Lite is vendor-reported. It joined
  MedChemBench, CellGemma and OpenAI's math claims in a year when science
  breadth ran ahead of depth: machine-checkable steps improved, prospective
  validation did not (Sec. 13).
- **Voice/interaction:** **Sage-Interaction** (Nov 23: 9B full-duplex
  omni interaction model on MiniCPM-o 4.5; real-time audio/video speech
  with agentic task delegation; Apache-2.0).
- **Interaction read.** A 9B full-duplex omni model with real-time
  audio/video and agentic delegation, Apache-2.0, was the year's most
  explicit "interaction model" release alongside Gemini Live Duplex and
  LIVoice (Sec. 12.4).
- **Medical:** **Sage-Med-Preview** (Nov 27: 35B total / 3B active
  medical multimodal MoE on Intern-S2-Preview).
- **Medical read.** 35B/3B active on Intern-S2-Preview is a preview, not a
  clinical product; it sits below Google's MedGemma 2/CellGemma in openness
  of data but adds a multimodal medical agent to the open stack (Sec. 13).
- **Decision/other:** Intern-Decision (Sep 26) → **Sage-Decision-1.5**
  (Dec 15: 0.8B–27B calibrated-probability models fine-tuned from the
  Qwen3.8 family, Apache-2.0); **Sage-Evolve-35B** (Dec 3);
  **InternLumina-U2** (16B-A1B diffusion LLM for omni-visual
  understanding, generation and editing); AdvancedMathBench-AutoVerifier.
- **Decision and diffusion roles.** Sage-Decision-1.5's 0.8B–27B
  probability models joined the decision-model class; Sage-Evolve-35B and
  InternLumina-U2 (a 16B-A1B diffusion LLM for omni-visual understanding,
  generation and editing) extended the lab into evolution and diffusion
  language models; AdvancedMathBench-AutoVerifier was an auto-verifying math
  benchmark (Sec. 3, Sec. 12.1).
- **Shipped versus delayed.** Every listed release is dated in 2026 with no
  delay; Atria Dawn was API-first then open weights (Sec. 20).
- **Open weights:** all releases open — MIT for Atria Dawn, S2.1 and
  Sage-Decision-1.5, Apache-2.0 for Sage-Interaction.
- **Cautions.** Several models are downstream of other labs' bases, so their
  licence and capability inherit upstream terms; MLE-bench Lite and
  AdvancedMathBench claims are vendor-run; a diffusion LLM is not directly
  comparable to autoregressive flagships (Sec. 3, Sec. 6).
- **Competitive position and outlook.** Shanghai AI Lab was the most
  productive open-science lab of the year and a key reason the permissive
  tier stayed alive; whether the base-model dependence continues or it trains
  from scratch is a 2027 question (Sec. 6, Sec. 19, Sec. 25).

| Shanghai AI Lab 2026 item | Date | Access | Notable terms |
|---|---|---|---|
| Atria Dawn Preview | Sep 11 | Open (preview) | 744B MoE on GLM-5.2, MIT, 512K ctx |
| Atria Dawn | Oct 23 | Open, MIT | API-first then weights |
| Sage S2.1 | Oct 23 | Open, MIT | 321B scientific multimodal, 1M ctx |
| Sage S2.1 Flash | Nov 16 | Open, MIT | BF16+FP8; 90.3 MLE-bench Lite |
| Sage-Interaction | Nov 23 | Open, Apache-2.0 | 9B full-duplex omni on MiniCPM-o 4.5 |
| Sage-Med-Preview | Nov 27 | Open | 35B/3B medical MoE on Intern-S2-Preview |
| Intern-Decision | Sep 26 | Open | Predecessor to Sage-Decision |
| Sage-Decision-1.5 | Dec 15 | Open, Apache-2.0 | 0.8B–27B calibrated probabilities, Qwen3.8 base |
| Sage-Evolve-35B | Dec 3 | Open | Evolution |
| InternLumina-U2 | 2026 | Open | 16B-A1B diffusion LLM, omni-visual |
| AdvancedMathBench-AutoVerifier | 2026 | Benchmark | Auto-verifying math |

### 23.29 Cross-company patterns

- **One model → a family.** Every frontier lab shipped fast/cheap and
  flagship tiers plus specialists; the model name is now a brand line.
- **How far the family logic went.** OpenAI split GPT-6 into Astra, Sol,
  Terra and Luna; Google split Gemini 4 into Argon, Carbon, Hydrogen and
  Neon; Anthropic split Claude into Opus/Sonnet/Haiku plus Fable/Mythos;
  xAI was the main Western holdout with one flagship (Grok 4.7). The tier
  name, not the version number, tells a buyer which price and latency point
  they are buying (Sec. 1, Sec. 14).
- **Audio/video understanding became table stakes at the top:** OpenAI
  Astra native audio+video, Gemini 4 Audio/Live/Duplex/Transcribe,
  Claude remained text+image only.
- **The exception became a strategy.** Anthropic's text+image-only line was
  the visible exception; it bet on coding, enterprise and science rather than
  media. Every other Western frontier lab and most Chinese platform labs
  added at least audio, and Google added video, music and speech (Sec. 12).
- **Gated specialist models for dangerous domains:** Gemini Titanium
  (cyber), Claude Mythos (cyber/bio), MAI Cyber 2 Flash, Anthropic's
  verification programmes — capability is shipped behind access control.
- **Gating moved from exception to instrument.** Titanium's Fairwind Beacon
  partner tier, Mythos's Cyber/Life Sciences verification, MiniMax-M4's
  delayed weights and GLM-5.3's security-review licence were four different
  mechanisms for the same goal: shipping capability without shipping
  unrestricted access (Sec. 4).
- **Open-weight leadership shifted to China:** DeepSeek, Qwen, GLM,
  Kimi, MiniMax, LongCat, Ling, Hy, InternLM/Sage; Western open releases
  came mainly from Meta, NVIDIA, Amazon, Thinking Machines, AI2 and
  Cloudflare.
- **Openness bifurcated.** China led volume while its flagship tier
  tightened: Kimi restricted commercial use above $20M hosted revenue, GLM-5.3
  added a review clause, MiniMax moved to a community licence, Step 5 to a
  commercial deal, and Qwen4-Max/GLM-5.4/MiniMax-M4 launched closed. DeepSeek
  and Tencent's Hy line stayed the permissive large exceptions, and Qwen4-
  35B-A3B, GLM-5.3-Flash and Step 3.7 Flash kept the permissive small tier
  alive (Sec. 6).
- **Europe specialised rather than chased the frontier:** Mistral on
  audio/voice agents, Cohere on speech/enterprise, Stability on audio;
  no EU open LLM matched the Chinese flagships.
- **Specialisation paid in niches, not in ceiling.** Mistral's voice and
  platform, Cohere's enterprise RAG and Stability's audio were defensible
  businesses but none produced a model in the frontier table; the UK's
  Stability and Canada's Cohere sit outside the EU frame but tell the same
  story (Sec. 19.3–19.4).
- **Product race:** coding agents (Codex, Claude Code, Grok Build, Gemini
  Antigravity), hours-to-days persistent agents (OpenAI persistent mode,
  Anthropic Fable, Claude Opus long runs), and real-time voice (Gemini
  Live/Duplex, Voxtral Voice Agents, Nova Sonic, MAI Realtime,
  LIVoice).
- **The harness became the product.** Model plus loop — Codex, Claude Code,
  Grok Bot, Antigravity, Mistral Workflow Visualizer — decided enterprise
  outcomes more than a benchmark point, and agent-written pull requests rose
  from 17% in March to more than 40% by September (Sec. 2, Sec. 18.7).
- **New distribution channels:** Apple Intelligence in China on Qwen;
  every major lab on multiple clouds (AWS, Google Cloud, Azure/Foundry).
- **Distribution was bundled, not sold.** Chrome/Search/Meet carried Gemini,
  WeChat/Yuanbao carried Hy and Hunyuan, Doubao/Volcano carried Seed, Alexa+
  carried Nova, and Siri in China carried Qwen via a hosted API deal (Sec.
  15).
- **Decision models appeared as a class.** Gemini Decision 2, Cloudflare
  clef-2, Ant LemonDecider-4B-preview and Sage-Decision-1.5 all priced
  yes/no or calibrated probabilities with little or no output (Sec. 23.3,
  23.14, 23.24, 23.28).
- **Diffusion and looped architectures appeared at the edge.** Shanghai AI
  Lab's InternLumina-U2 (diffusion LLM) and Thinking Machines' Inkling-2-Mini
  (looped transformer) were 2026's main non-standard-architecture open
  releases (Sec. 7.3).
- **Science was a portfolio, not a launch.** OpenAI (MedChemBench), Google
  (MedGemma 2, CellGemma), Shanghai AI Lab (Sage S2.1, Sage-Med) and
  Anthropic's vendor-reported formalisation/device claims made science a
  multi-company line; none substituted for wet-lab or peer review (Sec. 13).
- **Caution:** benchmark and capability claims in this section are
  vendor-reported unless marked otherwise; they were not independently
  reproduced for this document.

**Per-company scorecard**

| Company | 2026 flagship | Access | Open weights |
|---|---|---|---|
| OpenAI | GPT-6.3 Astra | Closed | None |
| Anthropic | Fable 5.2 / Mythos 5.2 | Closed; Mythos gated | None |
| Google DeepMind | Gemini 4 Carbon; Titanium gated | Closed | Gemma-4, MedGemma 2, CellGemma, magenta-realtime-3 |
| Meta | Muse (closed); Spark Open 816B | Mixed | Spark Open, Glimmer |
| xAI | Grok 4.7 | Closed | None |
| Microsoft | MAI specialists | Closed | None |
| Amazon | Nova range; Ergo-1.0 | Closed + open | Ergo (custom) |
| NVIDIA | Nemotron 3 Ultra | Open + data/recipes | Yes |
| Mistral | Large 4 | Closed preview | Medium/Small |
| Cohere | Command; transcribe-2.0 | Hosted + open ASR | transcribe-2.0 |
| Stability | Stable Audio 3 | Open/community + hosted Large | Yes (audio) |
| Thinking Machines | Inkling-2-Mini | Open | Apache-2.0 |
| AI2 | Molmo 3 | Fully open | Yes (+data/code) |
| Cloudflare | clef-2 | Open | Apache-2.0 |
| DeepSeek | V4.1-Flash-1214 | Open | MIT |
| Moonshot | Kimi K3.1 Pro | Open, restricted | Restricted MIT-style |
| Alibaba | Qwen4-Max; Qwen4-35B-A3B | Mixed | Apache-2.0 small/mid |
| Z.ai | GLM-5.3; GLM-5.4 | Open + closed | GLM-5.3 custom; Flash MIT |
| MiniMax | MiniMax-M4 | Closed, delayed | Community M3.1 Flash |
| Tencent | Hy4 | Open | Permissive |
| Baidu | ERNIE 5.1 | Closed | Unlimited-SVG, PaddleOCR |
| ByteDance | Seed Audio 1.5 | Hosted | Not recorded |
| StepFun | Step 5 Preview | Closed | Step 3.7 Flash Apache-2.0 |
| Ant | Ling-3.2-flash | Open | MIT |
| Meituan | LongCat-2.5 | Open | MIT |
| Xiaomi | MiMo-V2-Pro | Closed | Earlier MiMo line |
| SenseTime | SenseNova 6.9 Flash | Mixed | RoboRSI |
| Shanghai AI Lab | Atria Dawn | Open | All releases |

**What shipped, what slipped, what was gated**

| Category | Examples | Lesson |
|---|---|---|
| Shipped on time | GPT-6.3, Opus 5.5, Carbon, Grok 4.7, Qwen4-35B-A3B | Cadence held at the top end |
| Delayed weights | MiniMax M2.7/M3/M4, GLM-5.3 (Aug→Oct), Kimi K3 (~11 days) | API-first became standard in China |
| Never opened at launch | Qwen4-Max, GLM-5.4, Step 5, MiniMax-M4 | Flagship tier closed first |
| Gated access | Titanium, Mythos 5.2, MAI Cyber 2 Flash, GLM-5.3 licence | Cyber/bio capability behind controls |
| Retired mid-cycle | Gemini Argon (Oct 13→Dec 15) | Tier churn is a procurement risk |
| Preview only | Mistral Large 4, Step 5 Preview, Sage-Med | "Preview" is not GA |

**How to compare companies in this section**

- **Compare like with like.** A closed frontier model at $8/$40 and an open
  35B Apache-2.0 model are not substitutes; compare cost per task at the same
  effort and harness (Sec. 3, Sec. 14).
- **Count the qualifiers.** Open means weights, data/recipes, licence,
  context, modality and footprint; a 2.8T restricted model and a 35B
  Apache-2.0 model are both "open" yet serve different users (Sec. 6).
- **Separate vendor claims from neutral signals.** Artificial Analysis,
  Epoch's cyber index, Hugging Face counts and the academic benchmarks were
  more comparable than launch posts; none is a complete verdict (Sec. 3, Sec.
  21).
- **Watch the harness, not just the model.** Persistent mode, subagents,
  gateways and fast modes changed cost and reliability as much as the
  checkpoint did (Sec. 2, Sec. 18).
- **Read dates and sources.** Snapshot counts differ by day (DeepSeek's
  3.3K/44.5K vs 2,960/22K); the same release can look different a week later
  (Sec. 20, Sec. 22).
- **Outlook for 2027.** The open questions are whether Chinese flagship
  weights keep arriving, whether Western labs ship any frontier-open model,
  whether gating becomes a standing partner programme, and whether agent
  harnesses convert capability into revenue (Sec. 25).

**Year-at-a-glance launch index**

| Company | Date | Launch |
|---|---|---|
| OpenAI | Sep 3 | GPT-6 Astra, limited |
| OpenAI | Sep 22 | GPT-6 Sol / Luna |
| OpenAI | Oct 7 | Global GPT-6 / Intelligent UI |
| OpenAI | Nov 17 | GPT-6.2 Astra / Sol |
| OpenAI | Dec 11 | GPT-6.3 Astra |
| Anthropic | Aug | Fable 5 |
| Anthropic | Sep 22 | Opus 5.5 |
| Anthropic | Nov 9 | Fable 5.2 / Mythos 5.2 |
| Google | Sep 2 | Gemini 3.8 Flash |
| Google | Oct 6 | Nano Banana 2.1 |
| Google | Oct 13 | Gemini Argon |
| Google | Nov 5 | Omni 1.2 Flash, GA |
| Google | Nov 10 | Gemini Carbon, GA |
| Google | Nov 12 | Gemini Hydrogen |
| Google | Nov 18 | Gemini Neon |
| Google | Dec 2 | Gemini 4 Audio / Live / Translate |
| Google | Dec 8 | Nano Banana 3 |
| Google | Dec 10 | Transcribe 1 / Transcribe Live 1 |
| Google | Dec 15 | Lyria 4; Decision 2 |
| Google | Dec 16 | Live 1 / Live Duplex 1; Titanium |
| Meta | Aug | Muse Glimmer |
| Meta | Oct 15 | Muse Spark Open |
| xAI | Sep 21 | Grok 4.7 |
| Microsoft | Nov 17 | MAI specialists, Ignite |
| Amazon | Dec 1 | Ergo-1.0 |
| NVIDIA | Jun | Nemotron 3 Ultra |
| Mistral | Oct 6 | Large 4 preview |
| Mistral | Oct 20 | Voxtral 3; Voice Agents |
| Mistral | Oct 30 | Managed Search Index |
| Cohere | 2026 | cohere-transcribe-2.0 |
| Stability | May 17 | SAME-L / SAME-S |
| Stability | May 20 | Stable Audio 3 |
| Thinking Machines | 2026 | Inkling-2-Mini |
| AI2 | 2026 | Molmo 3 |
| Cloudflare | 2026 | clef-2 |
| DeepSeek | Oct | V4.1-Flash |
| DeepSeek | Dec 12 | V4.1-Flash-1214 |
| Moonshot | Jul | Kimi K3 |
| Moonshot | Nov 2 | Kimi K3.1 Pro weights |
| Alibaba | Nov 16 | Qwen4-Max |
| Alibaba | Dec 4 | Qwen4-35B-A3B |
| Alibaba | Dec 14–16 | Apple Intelligence/Qwen |
| Z.ai | Jan | GLM-Image on Ascend |
| Z.ai | Oct | GLM-5.3 weights |
| Z.ai | Dec 2 | GLM-5.4 |
| MiniMax | Mar | M2.7 |
| MiniMax | Jun | M3 |
| MiniMax | Dec 4 | MiniMax-M4 |
| Tencent | Nov 4 | Hy4 |
| Tencent | Dec 14 | Hy ASR 3.0; LIVoice |
| Baidu | May 9 | ERNIE 5.1 |
| ByteDance | Nov 30 | Seed Audio 1.5 |
| Meituan | Nov | LongCat-2.5 |
| Xiaomi | Mar | MiMo-V2-Pro |
| SenseTime | 2026 | SenseNova 6.9 Flash |
| Ant | Dec 7 | Ling-3.2-flash |
| Shanghai AI Lab | Sep 11 | Atria Dawn Preview |
| Shanghai AI Lab | Oct 23 | Atria Dawn; Sage S2.1 |
| Shanghai AI Lab | Nov 23 | Sage-Interaction |
| Shanghai AI Lab | Nov 27 | Sage-Med-Preview |
| Shanghai AI Lab | Dec 15 | Sage-Decision-1.5 |

<a id="s24"></a>
## 24. 100 things that exploded on GitHub in 2026 (AI, LLMs and what people built with them)

GitHub itself had a record year: Octoverse 2026 reported 17.9B pushes and
34.3B commits in the 12 months to Sep 30, with agents starting **more than
40% of pull requests in September** (up from 17% in March). That wave shows
up in the repositories people starred. The 100 below are the AI/LLM repos
and "things people did with AI" that blew up in stars or velocity during
2026: model runtimes, coding agents, agent **skills** (instruction packs),
memory/RAG plumbing, media factories, local/uncensored setups, robotics,
security agents and a few pure stunts.

- **Why GitHub is the right instrument for this section.** Model releases happen on lab blogs and Hugging Face, funding happens in press releases, but the *tooling* around models — the harnesses, skills, memory layers, video pipelines and local runtimes — is built in public on GitHub. Star counts are the crudest possible signal, yet they are one of the few signals that is public, dated and comparable across labs, startups and individual hobbyists. The section therefore reads the star record as a map of attention: where builders looked, what they copied, and which abstractions they treated as reusable.
- **The shape of the year.** Three phases are visible in the snapshots. Early 2026 was dominated by harness-adjacent tooling and the first wave of skills (for example the Jan–Mar cohort that includes Open-Generative-AI); mid-year saw the agent-harness wars intensify (Orca, t3code, cc-switch, dsh-Go) and the video/voice factories arrive; late 2026 was the "overnight" era, when a single skill or reverse-engineering tool could add tens of thousands of stars in days (rea, sculta, ARTEX, Decepticon). The front half of the year rewarded useful plumbing; the back half rewarded a sharp, shareable idea.
- **What is counted here.** Repos related to LLMs/AI, or to what people used AI to build: skills, agents, video and voice pipelines, games, 3D, learning material and robots. A repo qualifies if it is primarily about AI/LLM use, or if it is a general creative/engineering tool that became an AI-native target in 2026 (Remotion, ComfyUI, MuJoCo, manim). Model weights hosted only on Hugging Face are handled in **Sec. 22**, not here, though several entries below are the GitHub homes of models that also trended there.
- **What is *not* claimed.** Nothing here is a usage metric. A repo with 300k stars can have ten active maintainers; a repo with 5k stars can sit inside thousands of production pipelines. Download counts, package installs, corporate adoption and contributor retention are all different numbers, and this snapshot did not collect them. The license, security posture and code quality of these repos were not audited.
- **How to read the entries.** Each numbered entry keeps the compact table row for scanning, followed by a short expansion covering what the repo is, how it works at the level its README claims, why it spread, notable details and caveats. Phrases such as "per the README", "vendor-reported" or "the listing describes" are deliberate: where a claim could not be independently verified, it is attributed rather than asserted. Star counts are rounded snapshots from **9–17 Dec 2026** and move daily.

### 24.1 How this list was made

- Sources: GitHub REST API snapshots and trackers that publish star
  histories (whatstrending.ai, OSS Radar, Starpace, AI-Sovereign,
  RepoTrending, git-homed, Machine Notes, Jaypore Labs, LinklyAI, Cataito,
  Octoverse 2026), read in the **9–17 Dec 2026** window.
- "Exploded" = huge 2026 star totals and/or steep 2026 star velocity
  (e.g. Orca +19k in a week, Sculta +14k in ~10 days). Stars are rounded
  and **measure attention, not quality or real usage**; a one-file skill
  can outrank an inference engine. License, security and whether the code
  is any good were not audited here.
- Scope: repos related to LLMs/AI or to what people used AI to build
  (skills, agents, video/voice pipelines, games, 3D, learning, robots).
  Model weights hosted only on Hugging Face are in Sec. 22, not here.

**Source mix and what each contributes.**

| Source | What it was used for | Known bias |
|---|---|---|
| GitHub REST API | Repo metadata, star totals, creation dates, language/license fields, rough activity signals | Current totals only; no historical series unless fetched repeatedly |
| Octoverse 2026 | Platform-wide pushes, commits, agent PR share, fastest-growing community/vendor lists, "most engaged" projects | Platform-wide and curated; not a complete star ranking |
| whatstrending.ai, OSS Radar, Starpace | Daily/weekly trending boards and star deltas | Skews to new, visually demo-able, English-language repos |
| AI-Sovereign, RepoTrending, git-homed | Niche trackers, often local/uncensored, Chinese-language or agent-tooling focused | Community-topic bias; uneven update cadence |
| Machine Notes, Jaypore Labs, LinklyAI, Cataito | Aggregated star histories and "fastest growing" write-ups | Secondary summaries; sometimes repeat vendor claims |
| Manual README checks | Confirming repo purpose, install path and headline claims | Snapshot only; not a code review |

**Inclusion rules, in order.**

1. [**AI/LLM relevance.** The repo is about models, agents, skills, inference, RAG/memory, evaluation, AI media, AI security or embodied AI — or it is a creative/engineering tool whose 2026 popularity was driven by AI-native use.](#s1)
2. [**2026 explosion.** Either the absolute star total was among the largest in its category by the December snapshot, or the 2026 star velocity was exceptional (daily/weekly deltas, "fastest growing" lists, or trackers recording a step-change). Repos can qualify on velocity without a giant total: `usemoss/moss` at ~5.4k and `microsoft/FreeHand` at ~12k are here for velocity/relevance, not raw size.](#s2)
3. [**Deduplication and naming.** Where a project moved org or had mirrors, the snapshot uses the name by which it trended; "also" mentions cover near-duplicates and adjacent packs. Fork counts, stars on mirrors and stars on individual model cards were not summed.](#s3)
4. [**One row per project.** A family of related repos (for example a skill plus its demo films or a harness plus a mobile client) gets one main row when the tracker treated it as one phenomenon; closely related satellites appear in the "Also" lists.](#s4)
5. [**Exclusions.** Pure model-weight repos on Hugging Face (Sec. 22); vendor documentation sites with no code; general-purpose "awesome" lists that are not AI/agent-specific unless they crossed into the agent ecosystem (the MCP awesome list and MCP reference servers are included as ecosystem plumbing); and private/internal repos that appeared only in screenshots.](#s5)

**What "stars" can and cannot tell you.**

- **Stars are cumulative and sticky.** A repo that went viral in January and was abandoned in March still shows its January stars in December. Totals therefore measure *peak attention plus residual goodwill*, not present health.
- **Velocity is noisier than totals.** A single viral post, a Hacker News front page, a Chinese social-media trend or an inclusion in a "top 10 skills" list can add thousands of stars in a day. Velocity tells you what was spreading, not why, and not whether it kept working.
- **Skills distort the comparison.** Because a skill can be a single Markdown file, the marginal cost of starring one is near zero and the marginal cost of creating one is hours. This is why the top of the list is dominated by instruction packs and why a ~500k-star skill does not imply ~500k users. The repo may be a file; the *phenomenon* is the distribution channel.
- **Repo stars are not model downloads.** A 200k-star interface around a model says nothing about the model's download count; conversely, a 30k-star model repo can be embedded in millions of downstream installs. Sec. 22 tracks Hugging Face downloads/likes for the weight side.
- **Geography and language matter.** Several Chinese-language ecosystems (agent courses, video pipelines, local-AI installers, Bilibili-linked TTS repos) trend heavily on Chinese social platforms before or alongside GitHub trending. A tracker that only watches English-language X/HN will under-count them; the source mix here deliberately includes trackers that follow Chinese-language trends.
- **No quality audit.** A high-star repo can ship a broken install script, a restrictive license, an unvetted prompt that exfiltrates context, or a dependency on a proprietary service. None of that was tested. The caveat is repeated at the end of the section because the list is seductive: attention is not endorsement of safety or correctness.

**How the expansions are attributed.**

- **What it does / how it works:** paraphrased from the repo's own README, listing description or landing page as captured in the snapshot window. Where the README is thin (especially for one-file skills), the description is correspondingly high-level.
- **Why it spread:** inferred from the stage of the ecosystem (what was missing), the repo's packaging (single command, single file, demo video) and the date (a skill in a young category spreads faster). These are explanations, not measurements.
- **Notable details:** dates, counts, sub-features and companions taken from the table, the "also" lists, Octoverse, or the repo description. Figures are as reported.
- **Caveats:** license/security/adoption warnings, plus the recurring warning that a README claim is not a reproduced result.
- **Vendor-reported claims:** where a company's own repo or post claims performance, adoption or capability, it is marked as vendor-reported. No performance claim in this section was independently benchmarked for this document.

**SNR and the "also" lists.**

The main 100 are not the whole story; in a year this large, the boundary between #100 and the next fifty is arbitrary. The "Also" lists at the end of most subsections exist to preserve the near-misses and the infrastructure that shows up every day in agent stacks. They are *not* ranked, their star counts are as rough as the main table's, and a repo in an "also" list may have been a stronger 2026 phenomenon than a main-table entry from a quieter category. Treat the whole section as one long tail cut at 100 for readability.

### 24.2 Agent skills and instruction packs (1–18)

The breakout category of 2026: plain-text/Markdown packages of
instructions, scripts and hooks that teach coding agents like Claude Code,
Codex, OpenCode and Cursor how to behave. They ship faster than software
and spread like memes.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 1 | `morluto/rea` | ~500k | "Reverse engineer anything" agent skill/MCP/CLI: from app behaviour down to native binaries. The most-starred AI repo of late 2026, arriving almost overnight. |
| 2 | `mattpocock/skills` | ~348k | Small, composable engineering skills; created Feb 2026 at ~1,100 stars/day. |
| 3 | `obra/superpowers` | ~338k | A full development method as agent skills: spec → plan → subagent execution → review. |
| 4 | `affaan-m/ECC` | ~323k | "Agent harness performance optimization": 328 skills, 72 agents, hooks, instincts, memory and security. |
| 5 | `multica-ai/andrej-karpathy-skills` | ~241k | One CLAUDE.md encoding Karpathy-style coding principles: small, focused changes. |
| 6 | `DietrichGebert/ponytail` | ~214k | The "laziest senior dev" skill: write less code, reuse more, YAGNI. |
| 7 | `anthropics/skills` | ~208k | Anthropic's official Agent Skills and the format/spec everyone else implements. |
| 8 | `nextlevelbuilder/ui-ux-pro-max-skill` | ~164k | Design-system and UI/UX intelligence for coding agents across web and mobile. |
| 9 | `Graphify-Labs/graphify` | ~161k | Turns a codebase plus docs, SQL schemas and PDFs into a queryable knowledge graph using local AST parsing, no vector store. |
| 10 | `garrytan/gstack` | ~144k | Review, browser QA, destructive-command guard and "evidence-carrying" PRs for agent-written code. |
| 11 | `Leonxlnx/taste-skill` | ~129k | Gives coding agents design taste: art direction, reference images, browser check. |
| 12 | `pbakaus/impeccable` | ~127k | Design vocabulary and commands to critique, audit and catch "AI slop" before it ships. |
| 13 | `JuliusBrussee/caveman` | ~127k | Makes the agent speak and read like a caveman to cut tokens and context use. |
| 14 | `addyosmani/agent-skills` | ~125k | Production-grade engineering lifecycle skills, from requirements to release. |
| 15 | `tt-a1i/archify` | ~111k | Ideas, plans and codebases to interactive HTML architecture diagrams; +47k stars in 91 days. |
| 16 | `thedotmack/claude-mem` | ~123k | Captures everything an agent does, compresses it and injects it back next session: persistent memory as a plugin. |
| 17 | `mvanhorn/last30days-skill` | ~85k | Agentic social search across Reddit, X, YouTube, TikTok, HN, Polymarket and the web with cited summaries. |
| 18 | `blader/humanizer` | ~81k | Agent skill that strips the signs of AI-generated writing from text. |

**1. `morluto/rea` — ~500k stars.**

- **What it does:** A skill/MCP/CLI bundle for "reverse engineering anything", aimed at taking an artefact from observable behaviour down to native binaries. It is presented as an agent capability rather than a standalone GUI tool.
- **How it works:** The skill supplies the agent with a workflow and helper commands for inspecting app behaviour, traffic, file formats and binaries, then records findings as it goes; the MCP/CLI surfaces let the same workflow run inside Claude Code-style harnesses or from a terminal. The repo's framing is "give the agent a methodology plus tools", not "ship a proprietary decompiler".
- **Why it spread:** It arrived late in the year, when agent users were already fluent in skills and hungry for capabilities that felt illicitly powerful. "Reverse engineer anything" is a single, legible promise; the 500k-star total made it the most-starred AI repo of late 2026 and a reference point for the "overnight" phenomenon.
- **Notable:** The repo's three surfaces (skill, MCP, CLI) let it be used by different harnesses and cited in the same breath as the agent's own tools. It is also a boundary case for the "attention ≠ use" caveat: a skill this broad is likely used in narrow slices by most star-givers.
- **Caveat:** Reverse engineering has legal and ethical edges that vary by jurisdiction and by target; the repo's "anything" framing is a capability claim, not a license review. A 500k-star burst over days says almost nothing about the quality of the underlying tooling.

**2. `mattpocock/skills` — ~348k stars.**

- **What it does:** A collection of small, composable engineering skills for coding agents, created in February 2026. The emphasis is on individual skills that can be combined rather than one monolithic method.
- **How it works:** Each skill is a short instruction pack (plus any helper scripts) that the agent loads on demand, so the user can assemble a workflow from parts: plan, test, review, refactor, and so on. "Composable" is the design claim: small files with clear triggers and little hidden coupling.
- **Why it spread:** The author was already a well-known developer educator, so the first audience arrived instantly; the repo then held attention because it showed the category how small a useful skill could be. Trackers recorded roughly 1,100 stars/day after creation, a pace that put it second only to `rea` in the category.
- **Notable:** Its February timing made it an early proof that skills could be a *distribution format*, not just a feature of one vendor's CLI. Many later packs borrowed its "one skill, one job" structure.
- **Caveat:** The value of a skill depends heavily on the harness and model reading it; a pack tuned to one agent's tool conventions may behave differently elsewhere. The star count reflects the author's reach as much as the files.

**3. `obra/superpowers` — ~338k stars.**

- **What it does:** A complete development method packaged as agent skills: **spec → plan → subagent execution → review**.
- **How it works:** The skills walk an agent through a staged process. A specification is written and agreed first; the work is decomposed into a plan; execution is delegated to subagents with scoped tasks; and a review step checks the result against the spec. The method is encoded in instructions and checklists rather than in a new runtime, so it works wherever the harness supports subagents and file access.
- **Why it spread:** It answered the most common 2026 complaint about coding agents — that they jump straight to code, drift, and produce plausible but unreviewed diffs. "Superpowers" packaged process discipline as an installable skill set, and the name travelled.
- **Notable:** The explicit subagent step aligned with the harness trend (Sec. 24.3) and with the year's broader finding that verification and planning matter more than raw generation (Sec. 9). It became a common recommendation for teams onboarding agents.
- **Caveat:** Process skills add latency and tokens; for small tasks the overhead can exceed the benefit. The method's effectiveness is self-reported by its community, not measured in a controlled study.

**4. `affaan-m/ECC` — ~323k stars.**

- **What it does:** "Agent harness performance optimization" — a large bundle advertised as **328 skills, 72 agents, hooks, instincts, memory and security**.
- **How it works:** Rather than a single methodology, ECC is a curated operating layer: skills for tasks, predefined agents with roles, hooks that fire on tool events, "instincts" that shape behavior, a memory component and security-oriented checks. The agent loads the parts relevant to the current session.
- **Why it spread:** Its scale and specificity made it feel like a "batteries-included" upgrade to a bare harness, and it rode the same February–spring wave that lifted `mattpocock/skills` and `superpowers`. The mix of memory and security gave it a broader pitch than pure prompt packs.
- **Notable:** The counts (328/72) are marketing-like but also a useful snapshot of how large these packs had become by mid-2026: an "agent config" could be a repository-sized product. Hooks and instincts are the closest thing in the category to a plugin system.
- **Caveat:** More skills is not automatically better; large packs raise context, maintenance and trust questions, and a user who cannot audit 328 instruction files is trusting the pack's curation. The performance claim in the name is not backed by published benchmarks in the listing.

**5. `multica-ai/andrej-karpathy-skills` — ~241k stars.**

- **What it does:** One `CLAUDE.md` that encodes Karpathy-style coding principles, centered on **small, focused changes**.
- **How it works:** It is a single instruction file a coding agent reads at the start of a session. Its rules push toward minimal diffs, understanding the existing code before editing and avoiding speculative abstraction — the habits associated with Karpathy's public writing and teaching.
- **Why it spread:** It is the purest example of the category's lowest-cost form: one file, one strong persona, zero install. It also arrived when "the agent changes too much" was a universal complaint, so a short file that says "make the smallest correct change" was easy to try and easy to share.
- **Notable:** The repo is not by Karpathy; it is a community distillation of a style. That distinction matters in a year when "persona skills" (caveman, lazy senior dev, Karpathy) became a genre.
- **Caveat:** A single `CLAUDE.md` is harness-specific and model-specific, and rules stated as principles are not enforced. Its huge star count is a statement about the appeal of the persona, not evidence that it improves outcomes.

**6. `DietrichGebert/ponytail` — ~214k stars.**

- **What it does:** The "laziest senior dev" skill: **write less code, reuse more, YAGNI**.
- **How it works:** An instruction pack that tells the agent to prefer deleting or reusing existing code over adding new abstractions, to question whether a feature is needed, and to keep solutions minimal. It is a behavioral prior rather than a tool.
- **Why it spread:** It sits at the opposite pole from "build me a framework" agent defaults and gives users a memorable character ("the laziest senior dev") to install. The anti-over-engineering message matched the year's broader backlash against AI-generated code bloat.
- **Notable:** The repo is part of a cluster of "taste and restraint" skills (with `impeccable`, `humanizer`, `caveman` and `taste-skill`) that made brevity a brand.
- **Caveat:** "Write less code" can become an excuse to under-implement; the skill is a heuristic, not a correctness guarantee. The persona framing invites cargo-culting without reading the actual diff.

**7. `anthropics/skills` — ~208k stars.**

- **What it does:** Anthropic's official Agent Skills repository and, critically, the **format/spec everyone else implements**.
- **How it works:** It publishes the skill packaging conventions (folders, metadata, progressive disclosure, tool/script hooks) plus reference skills. Other harnesses adopted compatible layouts so the same skill directory could be loaded by different agents.
- **Why it spread:** It is the rare vendor repo that became infrastructure: anyone writing a skill had to target this format, and anyone building a harness had to read it. The star count reflects its role as the category's normative document as much as its utility.
- **Notable:** Its position is analogous to a language spec in a young ecosystem; the existence of hundreds of third-party packs at ~100k–350k stars is downstream of this format being open enough to copy.
- **Caveat:** Official does not mean portable: the spec's behavior still depends on the host harness, and some features are Anthropic-harness-specific. The repo's license and support commitments are Anthropic's to set (see Sec. 18 for the broader tooling ecosystem).

**8. `nextlevelbuilder/ui-ux-pro-max-skill` — ~164k stars.**

- **What it does:** Design-system and UI/UX "intelligence" for coding agents across web and mobile.
- **How it works:** The skill supplies design guidance, component/layout patterns and platform conventions the agent consults when generating or reviewing UI. It aims to stop agents from producing generic, unstyled output by giving them a vocabulary and a reference layer.
- **Why it spread:** "AI-looking UI" was one of the most visible failure modes of 2026 coding agents, and this repo targeted it directly. The "pro max" naming and broad web+mobile scope made it feel like a complete answer.
- **Notable:** It is part of a design-skills cluster with `taste-skill`, `impeccable`, `cathrynlavery/diagram-design` and the anti-slop packs; design became one of the first non-code domains where skills competed on taste.
- **Caveat:** Design guidance in a prompt does not replace a design system or accessibility review. Output quality varies by model and by whether the skill is actually loaded; the repo does not publish controlled comparisons.

**9. `Graphify-Labs/graphify` — ~161k stars.**

- **What it does:** Turns a codebase plus docs, SQL schemas and PDFs into a **queryable knowledge graph** using local AST parsing, with **no vector store**.
- **How it works:** It parses source into syntax trees, extracts entities and relationships (files, functions, tables, concepts), and builds a graph that an agent can query structurally. "No vector store" is the differentiator: retrieval is by graph traversal and exact structure rather than embedding similarity.
- **Why it spread:** It arrived as teams were discovering that vector RAG over a repository is shallow for questions about call graphs and data flow. A local, deterministic graph that an agent can inspect was an appealing counter-position, and it crossed over from the skill category into the RAG/memory conversation (Sec. 24.4).
- **Notable:** The mix of inputs (code, docs, SQL, PDFs) made it feel like a whole-repo understanding layer rather than a code-search tool. Its local-first framing avoided sending code to a hosted indexer.
- **Caveat:** Graph extraction quality depends on language parsers and schema coverage; dynamic languages and generated code are harder than the demo implies. "No vector store" is a design choice, not proof of better answers on every query.

**10. `garrytan/gstack` — ~144k stars.**

- **What it does:** Review, browser QA, a destructive-command guard and "evidence-carrying" PRs for code written by agents.
- **How it works:** The pack adds pre-merge checks: the agent reviews its own diff, exercises the app in a browser for QA, and produces a PR description that carries the evidence (commands run, screenshots or test output). The guard intercepts commands that could destroy data or push to protected branches.
- **Why it spread:** It addressed the "agent wrote it, who checks it?" problem with a concrete workflow and a memorable phrase ("evidence-carrying PRs"). As agents produced more of the code, review and guardrails became the bottleneck.
- **Notable:** The destructive-command guard is a safety feature inside the *agent* layer, not the OS — a 2026 pattern that matches the year's incidents and guardrail discussions (Sec. 9). Its author's visibility helped, but the workflow itself was widely copied.
- **Caveat:** Self-review by the same agent is weaker than independent review, and browser QA only covers what the script visits. The guard is a heuristic that can be bypassed by a clever or confused agent.

**11. `Leonxlnx/taste-skill` — ~129k stars.**

- **What it does:** Gives coding agents design taste: **art direction, reference images and a browser check**.
- **How it works:** The skill prompts the agent to choose a direction, gather visual references and verify the rendered result in a browser rather than stopping at generated markup. It treats taste as a loop (reference → build → look → revise), not a style prompt.
- **Why it spread:** It landed in the same "stop the slop" wave as `impeccable` and `ui-ux-pro-max-skill`, but with an explicit browser-verification step that made it feel practical. Reference images are a cheap way to communicate taste to an agent.
- **Notable:** The browser check turns a subjective goal into an observable one, which is the same move the year's better agent workflows made: make the feedback loop verifiable.
- **Caveat:** "Taste" is not measurable in the repo, and the browser check depends on the agent being able to screenshot and interpret correctly. The skill can teach consistency without producing originality.

**12. `pbakaus/impeccable` — ~127k stars.**

- **What it does:** Design vocabulary and commands to critique, audit and catch **"AI slop"** before it ships.
- **How it works:** It provides a shared lexicon for design critique and a set of commands the agent runs to inspect a page or component, flag common generated-design tells and suggest fixes. The focus is evaluation (critique/audit) more than generation.
- **Why it spread:** It gave teams a way to *talk* about why agent output looked cheap, and it arrived as "AI slop" became a mainstream complaint. A command that audits existing output is easier to adopt than one that asks for a new aesthetic.
- **Notable:** The vocabulary approach mirrors the year's evaluation turn (Sec. 3): before you can improve a model's output, you need names for its failure modes. It sits beside `heydamir/unslop` in the anti-slop cluster.
- **Caveat:** Heuristic audits can be gamed or can over-correct toward a single house style; "slop" is a moving target. The repo's taste is the author's, not an objective standard.

**13. `JuliusBrussee/caveman` — ~127k stars.**

- **What it does:** Makes the agent speak and read like a caveman to **cut tokens and context use**.
- **How it works:** A prompt/skill transformation that compresses the agent's internal and user-facing language to short, telegraphic phrases, reducing token count in long sessions and making instructions cheaper to carry. The comedic framing doubles as a memorable compression demo.
- **Why it spread:** Token cost and context limits were daily frustrations, and "caveman" was the rare cost-optimization trick that was funny enough to share. It sits alongside Headroom and `context-mode` in the context-economy cluster.
- **Notable:** It is a pure prompt-level optimization — no model or runtime change — which made it instantly portable across harnesses. The name and premise made it one of the year's most recognisable stunts.
- **Caveat:** Compression can lose nuance and increase ambiguity in complex tasks; the tradeoff between tokens saved and errors introduced is not measured in the listing. It is a demonstration of a concept, not a guaranteed cost reduction.

**14. `addyosmani/agent-skills` — ~125k stars.**

- **What it does:** Production-grade engineering lifecycle skills, from requirements to release.
- **How it works:** A set of skills covering the stages of shipping software — requirements, design, implementation, testing, review, release — each with checklists and prompts an agent can follow. It complements `superpowers`'s method with a more conventional lifecycle vocabulary.
- **Why it spread:** The author's long track record in web performance and tooling gave it instant credibility, and "production-grade" separated it from the many one-trick prompt packs. Teams looking to standardize agent use across a lifecycle found a ready structure.
- **Notable:** Its bullet-to-release framing made it a bridge between the skill category and traditional engineering process; it is one of the few skill repos whose emphasis is as much on what *humans* should check as on what the agent does.
- **Caveat:** Lifecycle skills are only as good as the team's willingness to follow them; installed skills do not enforce gates. The repo's practices are drawn from the author's experience, not validated by controlled trials.

**15. `tt-a1i/archify` — ~111k stars.**

- **What it does:** Turns ideas, plans and codebases into **interactive HTML architecture diagrams**; gained **+47k stars in 91 days**.
- **How it works:** The agent analyses the input and emits a self-contained HTML diagram with interactive elements (expandable nodes, links to code, layered views) rather than a static image. It is a skill/output format as much as a tool.
- **Why it spread:** Architecture diagrams are a classic "you know it when you see it" deliverable, and HTML made them explorable and easy to share. The 47k-in-91-days velocity made it one of the clearest examples of a skill going viral in the spring/summer window.
- **Notable:** It sits with `diagram-design` and the video/code-generation cluster in treating a rich artefact (diagram, video, game) as a compilation target for agents (Sec. 24.6, 24.7).
- **Caveat:** Generated diagrams can be confident but wrong; interactivity does not imply accuracy. The repo produces a representation of the code, not a verified model of it.

**16. `thedotmack/claude-mem` — ~123k stars.**

- **What it does:** Captures everything an agent does, compresses it and injects it back next session: **persistent memory as a plugin**.
- **How it works:** Hooks record session activity (prompts, edits, tool calls, outcomes); a compression step summarises it into memory entries; a retrieval step injects relevant memories into future sessions. It is packaged as a plugin rather than a separate service.
- **Why it spread:** Session amnesia was the most universal coding-agent annoyance, and a plugin that "just remembers" required little setup. It became the reference example of memory moving from a model feature to an agent-harness feature.
- **Notable:** Its position next to `hindsight`, `mem0`, `Graphify` and `context-mode` shows memory splitting into two layers: automatic capture (this repo) and deliberately designed memory systems (Sec. 24.4).
- **Caveat:** Automatic memory can capture secrets, stale decisions or wrong conclusions and replay them with authority. Compression is lossy; a memory plugin needs retention and review policies the listing does not provide.

**17. `mvanhorn/last30days-skill` — ~85k stars.**

- **What it does:** Agentic social search across **Reddit, X, YouTube, TikTok, Hacker News, Polymarket and the web** with cited summaries.
- **How it works:** The skill tells the agent how to query each source, gather recent posts/markets, deduplicate and synthesise them into a summary with citations. It is a workflow plus source-specific recipes, not a new search index.
- **Why it spread:** "What happened in the last 30 days" is a canonical agent task, and the multi-source, citation-first framing felt more trustworthy than a single web search. The 30-day window and the named sources made it easy to understand.
- **Notable:** It is a social-signal cousin of `Agent-Reach` and `firecrawl` (Sec. 24.3–24.4) and shows skills absorbing what used to be paid social-listening tools.
- **Caveat:** Source APIs change and rate-limit; summaries can amplify misinformation or miss context; "cited" does not mean "verified". Scraping social platforms also carries terms-of-service risk.

**18. `blader/humanizer` — ~81k stars.**

- **What it does:** An agent skill that strips the signs of **AI-generated writing** from text.
- **How it works:** It gives the agent a checklist of stylistic tells (formulaic transitions, over-balanced sentences, em-dash and "not X but Y" patterns, generic hedging) and instructs it to rewrite while preserving meaning. It is a style filter applied as a prompt.
- **Why it spread:** AI-writing detection and "sounding like a robot" became cultural concerns in 2026, and a skill that edits prose fit the same distribution pattern as design-taste skills. It is the writing-side twin of `impeccable`.
- **Notable:** The repo is a direct response to the year's "slop" discourse and connects to the broader provenance/labelling debate (Sec. 10.6): making text sound less AI-generated is the counterpart to labelling it as AI-generated.
- **Caveat:** Removing tells does not make text true; the skill can flatten a writer's voice or disguise low-quality content. It is a stylistic tool, not a fact-checker or an authorship detector.

**Also huge in this category.** Not counted separately: `cathrynlavery/diagram-design` (~81k, diagram/visual design skill), `career-ops-hq/career-ops` (~89k, AI job-search agent), `ayghri/i-have-adhd` (~67k), `coreyhaines31/marketingskills` (~67k), `shanraisshan/claude-code-best-practice` (~70k), `ComposioHQ/awesome-claude-skills` (~81k), `wshobson/agents` (~44k), `alirezarezvani/claude-skills` (~31k), `heydamir/unslop` (~30k), `mksglu/context-mode` (~42k, keeps tool output out of the context window), `davila7/claude-code-templates` (~35k).

- **`cathrynlavery/diagram-design` (~81k):** A design skill for diagrams and visual explanation. It overlaps `archify` but focuses on the craft of diagram composition (hierarchy, labeling, visual rhythm) rather than on codebase extraction. Its appeal is the same as the rest of the design cluster: a concrete artefact, easy to show in a screenshot.
- **`career-ops-hq/career-ops` (~89k):** An AI job-search agent that packages the tedious parts of job hunting (search, matching, application materials, tracking) into an agent workflow. It is one of the few skill-adjacent repos aimed at a non-developer audience, which is part of why it travelled.
- **`ayghri/i-have-adhd` (~67k):** A personal-productivity/agent-behavior skill whose name is a meme. Its popularity is more about the persona and the relatability of the problem than about technical depth; treat it as part of the "persona skill" genre.
- **`coreyhaines31/marketingskills` (~67k):** Marketing-specific instruction packs — positioning, copy, campaigns — for agents. It shows the category expanding from engineering into go-to-market work, which mirrors the broader 2026 pattern of agents moving into non-code functions (Sec. 8.1).
- **`shanraisshan/claude-code-best-practice` (~70k):** A best-practices repository for using Claude Code: conventions, prompts, workflows and gotchas collected from practice. It functioned as the category's community manual before and alongside Anthropic's official docs.
- **`ComposioHQ/awesome-claude-skills` (~81k):** A curated index of skills. Lists like this became a discovery layer for a category growing faster than search could index it, and the list itself accumulated nearly as many stars as many of the skills it lists.
- **`wshobson/agents` (~44k):** A large collection of prebuilt subagents/specialist definitions for coding agents. It complements ECC's 72-agent bundle and reflects the "agent role library" pattern.
- **`alirezarezvani/claude-skills` (~31k):** Another broad skill bundle, more modest in star count but part of the long tail that made "install a skills pack" a normal first step for new agent users.
- **`heydamir/unslop` (~30k):** An anti-AI-slop *UI* taste pack, listed again in Sec. 24.7's also list. Its dual placement reflects how the design-taste and general-skill categories overlapped by late 2026.
- **`mksglu/context-mode` (~42k):** Keeps tool output out of the context window by managing what the model sees instead of dumping raw results into the conversation. It is the engineering cousin of `caveman` and `headroom`: context scarcity as a product category.
- **`davila7/claude-code-templates` (~35k):** A template/scaffolding collection for Claude Code projects, agents and skills. It sits between the skills category and the harness/orchestration category (Sec. 24.3), since templates are how many users first configure a harness.

**What the 1–18 cohort shows.** Three sub-genres are visible: **persona/principle files** (Karpathy, ponytail, caveman), which are cheapest to create and spread on identity; **method and operations packs** (superpowers, ECC, addyosmani, gstack), which sell a way of working; and **capability/tool skills** (rea, graphify, last30days, claude-mem, archify, ui-ux-pro-max), which wrap a workflow plus scripts. The design cluster (taste, impeccable, unslop, ui-ux) is the clearest example of a domain where prompt-level "taste" became a product because agents had become good enough to need it. The common caveat is that none of these repos is a runtime: their effect is mediated by the harness, the model and the user's willingness to verify. Stars here measure how badly people wanted a default — for review, for memory, for taste, for permission to write less code — and how quickly a file could supply one.

### 24.3 Coding agents, harnesses and orchestration (19–36)

If skills were the *content* layer, harnesses were the *runtime* layer: the CLIs, desktops, mobile clients and orchestrators that decide which model runs, which tools it can call, how context is managed and how many agents run at once. 2026's harness market fragmented fast. The incumbent CLIs (Claude Code, Codex, Gemini CLI) stayed the default entry points, but an ecosystem grew around them: multi-model routers, fleet managers, phone clients, plugin "harnesses" and deliberate anti-frameworks. The table below keeps the original ranking; the entries explain the different bets.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 19 | `stablyai/orca` | ~180k | Runs a fleet of coding bots on your own subscriptions (Claude Code, Codex, Grok, etc.) on desktop, mobile and remote runtimes. +60k stars in a month. |
| 20 | `deepseek-ai/deepseek-harness` | ~295k | DeepSeek's agent harness where "everything is a plugin"; one of the most-starred agent projects of the year and the base of several mobile clients. |
| 21 | `anomalyco/opencode` | ~233k | The leading open-source coding agent; 40% of all stars among top AI repos in Oct 2026 were coding agents. |
| 22 | `anthropics/claude-code` | ~159k | Claude Code's repo; #1 fastest-growing vendor repo by contributors in Octoverse 2026 (proprietary licence). |
| 23 | `openai/codex` | ~138k | OpenAI's lightweight terminal coding agent; #2 vendor repo by contributor growth. |
| 24 | `google-gemini/gemini-cli` | ~107k | Google's open-source Gemini coding agent for the terminal. |
| 25 | `pingdotgg/t3code` | ~102k | Control Claude Code, Codex and more from any computer or phone; +41k stars in a month. |
| 26 | `ccch1mneyyy/dsh-Go` | ~54k | Android client for DeepSeek Harness that runs on the phone or remotely controls DSH on a computer. |
| 27 | `farion1231/cc-switch` | ~161k | All-in-one desktop assistant/switcher for Claude Code, Codex, OpenCode, DeepSeek Harness and more; #1 community repo by contributor growth in Octoverse. |
| 28 | `microsoft/FreeHand` | ~12k | The "bitter lesson" applied to harnesses: one bash tool, a ~200-word prompt, self-managed context and a cost meter. |
| 29 | `NousResearch/hermes-agent` | ~273k | "The agent that grows with you": self-evolving general agent with memory and learned skills; most-engaged project in Octoverse. |
| 30 | `Significant-Gravitas/AutoGPT` | ~188k | The autonomous-agent pioneer, now a platform with teams of AI experts for research, content, sales and ops. |
| 31 | `TauricResearch/TradingAgents` | ~126k | Multi-agent framework where agents debate and collaborate on financial research. |
| 32 | `browser-use/browser-use` | ~124k | Makes websites usable by AI agents: browser automation built for LLMs. |
| 33 | `Panniantong/Agent-Reach` | ~120k | Gives agents eyes on the internet: reads and searches Twitter/X, Reddit, YouTube, GitHub, Bilibili and more. |
| 34 | `paperclipai/paperclip` | ~120k | Manage a team of work agents in one place; one of the most-engaged agent apps of the year. |
| 35 | `github/spec-kit` | ~153k | GitHub's spec-driven-development toolkit: turn intent into a spec agents can implement. |
| 36 | `ruvnet/ruflo` | ~84k | "The original agent harness": multi-agent swarms, adaptive memory, federation and integrations with Claude Code/Codex/Hermes. |

**19. `stablyai/orca` — ~180k stars.**

- **What it does:** Runs a fleet of coding bots on your own subscriptions (Claude Code, Codex, Grok and others) across desktop, mobile and remote runtimes.
- **How it works:** Orca sits above the vendor CLIs as an orchestration layer: it launches several agents, routes work to them and keeps their sessions reachable from different devices. Because it uses existing subscriptions rather than reselling API access, it can offer a fleet without becoming a model provider.
- **Why it spread:** The example in the methodology — **+19k stars in a week** and **+60k in a month** — Orca captured the "I have three coding subscriptions and no way to use them together" problem. Multi-agent orchestration was the year's most obvious unmet need, and Orca packaged it with a polished desktop/mobile surface.
- **Notable:** Its growth curve was one of the fastest of the year and made "fleet of bots" a standard phrase. It is a client/orchestrator, not a model or an open harness, which makes its high star count a useful reminder that the list measures attention across very different layers.
- **Caveat:** Subscription-based orchestration depends on vendor terms, API stability and rate limits; a change in how Claude Code or Codex authenticates can break the product overnight. The repo's license and the security of running many agents with local credentials were not audited.

**20. `deepseek-ai/deepseek-harness` — ~295k stars.**

- **What it does:** DeepSeek's agent harness, built around the idea that **"everything is a plugin"**; one of the most-starred agent projects of 2026 and the base of several mobile clients.
- **How it works:** A minimal core loads plugins for models, tools, context management and user interfaces, so the same harness can be a terminal agent, a desktop app or the backend for a phone client. "Everything is a plugin" is both an architecture and a community strategy: third parties can add capabilities without forking the core.
- **Why it spread:** DeepSeek's model popularity (Sec. 1, 6) gave the harness a huge built-in audience, and the plugin architecture made it a foundation others could build on — visible in satellite clients such as `dsh-Go`. Its ~295k stars make it the biggest harness repo in this list.
- **Notable:** The plugin design is the cleanest statement of a 2026 architectural debate: should the harness be a monolith tuned to one model, or a thin kernel with a plugin ecosystem? DeepSeek chose the latter, and several downstream projects validated the choice by building on it.
- **Caveat:** Plugin ecosystems create supply-chain risk: a plugin can read context, run commands and exfiltrate data. The star count also reflects DeepSeek's brand and the Chinese developer audience as much as the harness's own merit; independent security review is not implied.

**21. `anomalyco/opencode` — ~233k stars.**

- **What it does:** The leading open-source coding agent, according to the snapshot. Octoverse 2026 recorded that **40% of all stars among the top AI repos in October** went to coding agents, a category Opencode led on the open side.
- **How it works:** Opencode is a terminal-first agent that can run against many model providers, with a tool loop for file edits, shell commands and planning. Its open-source position let users inspect and modify the harness and made it a common host for the skills, MCP servers and memory plugins described elsewhere in this section.
- **Why it spread:** It was the credible open alternative to proprietary CLIs at the moment teams wanted model choice and auditability. The 40% coding-agent share in October is the clearest single data point in this section: by autumn, the harness — not the model — was what people starred.
- **Notable:** Its role as a *host* matters more than its own star count: many of the 1–18 skills explicitly list Opencode alongside Claude Code and Codex as supported harnesses. It is also the reference implementation for the "open harness" argument in Sec. 18.
- **Caveat:** "Leading open-source coding agent" is a position based on stars/velocity, not a measured adoption or capability ranking. Open source makes the harness auditable but not automatically safe, and model support can lag vendor-specific features.

**22. `anthropics/claude-code` — ~159k stars.**

- **What it does:** Claude Code's repository. Octoverse 2026 named it the **#1 fastest-growing vendor repo by contributors**.
- **How it works:** Claude Code is Anthropic's terminal/agentic coding tool, tightly coupled to Claude models and the Claude developer platform. The public repo hosts docs, issues, release notes and integrations rather than the full proprietary engine (the licence is proprietary).
- **Why it spread:** It was the harness that defined the *skills* format (`anthropics/skills`) and much of the agent workflow vocabulary in 2025–2026. The repo became a gathering point for a large developer community even though the code itself is closed.
- **Notable:** "Speed of contributor growth" and "number of contributors" are not the same as code openness; the Octoverse ranking measures ecosystem activity around the product. Its proprietary licence is explicitly preserved here as a caveat, unlike the open-source harnesses nearby.
- **Caveat:** The repo is not a source-available agent; stars and contributor activity measure community engagement with a closed product. Vendor-reported capability claims (Sec. 23.2) should be read as such, and behavior can change without a forkable release.

**23. `openai/codex` — ~138k stars.**

- **What it does:** OpenAI's lightweight terminal coding agent; the **#2 vendor repo by contributor growth** in Octoverse 2026.
- **How it works:** Codex runs in the terminal, takes natural-language tasks and edits/runs code under user approval. The repo acts as the public home for docs, issues and ecosystem integrations around OpenAI's coding agent rather than a fully open harness.
- **Why it spread:** OpenAI's large developer base and the popularity of the Codex CLI made the repo a default destination for questions, feature requests and integrations. Its lightweight, terminal-first design contrasted with heavier IDE-first agents.
- **Notable:** Codex's presence in the top 25 reflects the broader 2026 shift of major labs from chat products to *coding agents* as their primary developer surface (Sec. 15, Sec. 23.1). It also became a compatibility target for orchestrators like Orca and t3code.
- **Caveat:** Like Claude Code, this is a vendor-controlled repo with a proprietary core; contributor growth around it does not equal open-source development. "Lightweight" is a positioning claim, not a measured resource footprint.

**24. `google-gemini/gemini-cli` — ~107k stars.**

- **What it does:** Google's open-source Gemini coding agent for the terminal.
- **How it works:** A terminal agent that connects to Gemini models, with tool use for files, shell and search. The open-source repo lets the community inspect the client and add extensions/MCP integrations, and it supports switching among Gemini model tiers.
- **Why it spread:** It is the open-source entry in the "big three" vendor CLI race, and its generous free tier/wide availability made it a common first agent for students and hobbyists. Google's distribution and the open licence gave it a different growth path from Anthropic's and OpenAI's closed repos.
- **Notable:** The open-source choice made gemini-cli a frequent base for forks, tutorials and "run Gemini in your terminal" guides, and it is a standard target for skills and MCP servers. It shows that a vendor can lead with an open client without opening the model.
- **Caveat:** Open client, closed model: the repo's openness does not extend to weights or training. Feature parity with paid tiers and rate limits are set by Google; community contributions are subject to Google's review.

**25. `pingdotgg/t3code` — ~102k stars.**

- **What it does:** Control Claude Code, Codex and more from any computer or phone; **+41k stars in a month**.
- **How it works:** A remote-control/companion layer for coding agents: it exposes sessions running on a machine to a web/desktop/mobile interface, so a user can start, monitor and steer agents away from their desk. It is orchestration plus remote access rather than a new model runtime.
- **Why it spread:** The "check on my agent from my phone" demo is inherently shareable, and the +41k/month velocity put it in the same conversation as Orca. It solved a real workflow gap: long-running agents that need occasional human input.
- **Notable:** Together with `dsh-Go`, it made mobile control a distinct 2026 sub-category. That is a meaningful change from 2025, when coding agents were assumed to be desk-bound terminal tools.
- **Caveat:** Remote access to an agent with shell/file permissions is a serious security surface; authentication, tunnel and device security are critical and were not audited here. The star surge may reflect the demo more than sustained use.

**26. `ccch1mneyyy/dsh-Go` — ~54k stars.**

- **What it does:** An Android client for DeepSeek Harness that runs on the phone or remotely controls DSH on a computer.
- **How it works:** Built on the plugin-friendly DSH architecture, it provides a mobile UI and either executes locally (where possible) or connects to a DSH instance on a desktop/remote machine. It is one of the clearest examples of the harness acting as a platform for third-party clients.
- **Why it spread:** DeepSeek's audience plus the appeal of a free, open mobile coding agent drove adoption; it filled the "Android, not just iOS/desktop" gap for DSH users. The name is also a play on "DSH Go", easy to remember and search.
- **Notable:** Its existence is evidence for DSH's "everything is a plugin" claim: a separate developer could build a client without access to the core team. It is a useful case study in how a popular harness spawns an app ecosystem.
- **Caveat:** Mobile coding agents inherit all the security and permission risks of desktop agents on a less-controlled device; remote control requires exposing a DSH instance to the network. The project is small and community-maintained, and star count is a weak signal of maintenance quality.

**27. `farion1231/cc-switch` — ~161k stars.**

- **What it does:** An all-in-one desktop assistant/switcher for Claude Code, Codex, Opencode, DeepSeek Harness and more; **#1 community repo by contributor growth** in Octoverse 2026.
- **How it works:** It centralizes configuration and session management across multiple agent CLIs — switching providers/models, managing credentials and launching different harnesses from one desktop app. It is the "control plane" for a user's local agent stack.
- **Why it spread:** As soon as a developer used two or three agents, config and key management became annoying; cc-switch bundled the switcher with convenience features and grew through contributor activity. The Octoverse #1 community-contributor ranking made it a flagship for the year's multi-harness reality.
- **Notable:** Its #1 contributor-growth rank (a platform statistic) is distinct from raw star count, and it complements Orca's fleet view: cc-switch is about switching/config, Orca about running many agents. Both are signs that the harness layer had become crowded enough to need a meta-layer.
- **Caveat:** A tool that manages credentials for multiple vendors concentrates risk; users must trust its storage and update channel. "All-in-one" tools also tend to lag new provider features, and star count does not measure the number of active maintainers.

**28. `microsoft/FreeHand` — ~12k stars.**

- **What it does:** The "bitter lesson" applied to harnesses: **one bash tool, a ~200-word prompt, self-managed context and a cost meter**.
- **How it works:** Instead of a large plugin/tool surface, FreeHand gives the model a shell and a short instruction set, then lets it manage its own context and watch cost. The design bet is that a strong model plus a general tool beats elaborate scaffolding.
- **Why it spread:** It was the year's most cited counter-position to the plugin-heavy harnesses (DSH, ECC, ruflo). Microsoft's name gave the argument visibility, and the tiny prompt made it replicable in an afternoon.
- **Notable:** The cost meter is a small but telling feature: 2026 harnesses increasingly treat token spend as a first-class UX element (Sec. 5, Sec. 14). FreeHand's presence at only ~12k stars shows that a clean argument does not always beat a big ecosystem.
- **Caveat:** "Bitter lesson" is a hypothesis, not a result; a minimal harness may underperform on tasks that need specialized tools. The repo's star count is modest precisely because its audience is builders who already have a harness, not users seeking an app.

**29. `NousResearch/hermes-agent` — ~273k stars.**

- **What it does:** "The agent that grows with you": a self-evolving general agent with memory and learned skills; named the **most-engaged project in Octoverse**.
- **How it works:** Hermes combines a general agent loop with persistent memory and a mechanism for acquiring/retaining skills from experience, so it improves across sessions rather than starting fresh. It is positioned as a platform for personal, long-running agent use.
- **Why it spread:** NousResearch had a strong open-model research audience, and "grows with you" is a compelling pitch for the memory/learning gap. The Octoverse "most-engaged" label (comments/issues/discussion, not just stars) suggests unusually active community involvement.
- **Notable:** It sits at the intersection of three 2026 themes: open research models (Sec. 6), memory (Sec. 24.4) and self-improving agents (Sec. 2). Its star count (~273k) makes it one of the largest agent repos overall, and its engagement ranking is arguably more informative than the raw total.
- **Caveat:** "Self-evolving" and "learned skills" are strong claims; how much is genuine learning versus accumulated prompt/notes is not established by the listing. Persistent memory raises privacy and error-repetition risks, and engagement can be driven by a research audience rather than production users.

**30. `Significant-Gravitas/AutoGPT` — ~188k stars.**

- **What it does:** The autonomous-agent pioneer, now a platform with teams of AI experts for research, content, sales and operations.
- **How it works:** AutoGPT evolved from the 2023 "let the model loop on goals" demo into a block/workflow platform where specialist agents are composed into teams. It retains the brand of the original autonomous-agent wave while shipping a more structured product.
- **Why it spread:** It is a legacy giant: the 2023 repo accumulated enormous stars and remained a default reference for "autonomous agents". In 2026, the platform pivot kept it relevant as teams looked for no-code agent builders.
- **Notable:** Its ~188k stars are a reminder that cumulative stars reflect *history*: a 2023 phenomenon can outrank a 2026 one. It is also the ancestor of many agent-orchestration ideas now expressed in harnesses and multi-agent frameworks.
- **Caveat:** The brand carries 2023 hype residue; "autonomous" in practice usually means workflow automation with LLM steps. The platform's vendor and hosting model, and the gap between the demo and production reliability, are the usual caveats.

**31. `TauricResearch/TradingAgents` — ~126k stars.**

- **What it does:** A multi-agent framework where agents debate and collaborate on financial research.
- **How it works:** It assigns roles (for example analysts, researchers, a trader, a risk manager) that exchange arguments and produce a decision, using the "society of agents" pattern to surface disagreement rather than one-shot answer generation. LLMs play the roles; the framework structures the debate.
- **Why it spread:** Finance is a domain where multi-perspective reasoning is intuitive, and the repo had a clear demo and an academic lineage. It became the reference example of role-based multi-agent debate and inspired many forks.
- **Notable:** Its popularity predates and extends into 2026 and shows the "agents debating" pattern maturing into domain applications. It is also a warning label for the year's financial-agent hype: debate structure does not create predictive edge.
- **Caveat:** Nothing in the repo establishes trading performance; backtests and simulated debates can be overfit or look-ahead-biased. Using it with real money is a financial and regulatory risk, and the output is not investment advice.

**32. `browser-use/browser-use` — ~124k stars.**

- **What it does:** Makes websites usable by AI agents: browser automation built for LLMs.
- **How it works:** It exposes a browser to an agent as a set of actions (click, type, navigate, read DOM/accessibility tree) and manages screenshots/state so the model can operate pages. It is the plumbing layer that turns "the agent can use a browser" into a library call.
- **Why it spread:** Web agents were one of 2026's most demo-friendly capabilities, and browser-use became the default open library for building them. Its timing (ahead of the browser-agent wave) and simple API made it a dependency for many higher-level agents.
- **Notable:** Browser-use is a foundational primitive like `firecrawl` or `Agent-Reach` but at the interaction layer rather than the reading layer. It also became a target for security research on prompt injection and agent browsing (Sec. 9.5).
- **Caveat:** Browser agents are vulnerable to injected instructions in page content, can perform destructive actions and are brittle on complex sites. Running one with logged-in credentials is high risk; the library's safety depends heavily on the host's sandboxing and approvals.

**33. `Panniantong/Agent-Reach` — ~120k stars.**

- **What it does:** Gives agents eyes on the internet: reads and searches **Twitter/X, Reddit, YouTube, GitHub, Bilibili and more**.
- **How it works:** It packages source-specific readers/searchers behind a common agent interface, handling authentication, pagination and extraction for each platform. It is a "social web access" layer, complementary to general web scraping.
- **Why it spread:** Agents were blind to the platforms where discussion actually happens; Agent-Reach bundled the awkward per-platform integrations and had particular traction in the Chinese ecosystem (Bilibili is a tell). It overlaps the `last30days-skill` use case but as infrastructure.
- **Notable:** The repo is a sign that "agent tools" in 2026 were increasingly *connectors* to walled gardens, not just generic web access. Its multi-platform coverage made it a common first install for social-research agents.
- **Caveat:** Platform APIs, scraping rules and login requirements change constantly; using it can violate terms of service, and fetched content can contain prompt injection. Coverage of each platform is uneven and not independently audited.

**34. `paperclipai/paperclip` — ~120k stars.**

- **What it does:** Manage a team of work agents in one place; one of the **most-engaged agent apps** of the year.
- **How it works:** A workspace/control UI for multiple work agents: assign tasks, watch runs, review outputs and coordinate handoffs. It targets general knowledge work (research, content, ops) rather than only coding, and emphasizes visibility and management.
- **Why it spread:** "Agent team" was 2026's favorite metaphor, and paperclip shipped a literal management console for it. The product framing (a place to manage agents, not another CLI) had broad appeal and drove high engagement.
- **Notable:** Its "most-engaged" status alongside Hermes suggests that in 2026, apps for *managing* agents attracted as much community activity as the harnesses themselves. It is a direct cousin of Orca and cc-switch but for non-coding work.
- **Caveat:** Multi-agent management UIs can create an illusion of control; the hard parts are permissions, cost and verification, which are not solved by a dashboard. "Most engaged" is an Octoverse platform metric, not a retention or revenue figure.

**35. `github/spec-kit` — ~153k stars.**

- **What it does:** GitHub's spec-driven-development toolkit: turn intent into a spec agents can implement.
- **How it works:** It provides templates, commands and a workflow for writing a structured specification (requirements, constraints, acceptance criteria) before asking an agent to implement it, plus tooling to keep the spec and implementation aligned. The bet is that better inputs reduce agent drift.
- **Why it spread:** It arrived from a major platform vendor with a credible remedy for agent unpredictability, and it matched the `superpowers`/`addyosmani` process wave. Spec-driven development became one of the year's named practices.
- **Notable:** It is a rare "process tool" from GitHub itself and reinforces the year's theme that verification and planning matter more than generation (Sec. 2, Sec. 9). It overlaps skill packs but is a standalone toolkit rather than a prompt pack.
- **Caveat:** A spec is only as good as its author; the toolkit does not enforce that the agent follows it, and over-specification can slow small tasks. The repo's workflow is GitHub's opinion, not a proven universal method.

**36. `ruvnet/ruflo` — ~84k stars.**

- **What it does:** "The original agent harness": multi-agent swarms, adaptive memory, federation and integrations with Claude Code, Codex and Hermes.
- **How it works:** ruflo provides infrastructure for orchestrating groups of agents ("swarms"), shared/adaptive memory and federation between instances, plus adapters to existing harnesses. It is closer to an agent *runtime/network* than a single coding CLI.
- **Why it spread:** It was early to the swarm/multi-agent story and kept adding integrations as the ecosystem fragmented, so it remained a hub for people who wanted cross-harness orchestration. The "original" branding claims seniority in a young category.
- **Notable:** Its federation and adaptive-memory features connect it to the memory/RAG cohort (Sec. 24.4) and to Hermes. It shows the "harness" category stretching toward distributed-agent infrastructure.
- **Caveat:** Swarms multiply cost, coordination failure and security exposure; federation across agents/instances raises identity and trust questions that the listing does not answer. "Original" is a positioning claim, and the project's broad scope makes quality uneven.

**Also in this category.** `nightly-labs/openbot` (~17k, local-first multi-agent desktop), `backnotprop/plannotator` (~17k, review/annotate agent plans), `code-yeongyu/oh-my-openagent` (~72k), `LangBot` (~25k, chat bots for Discord/Slack/WeChat/QQ/Telegram), and classic frameworks `microsoft/autogen` (~62k), `crewAIInc/crewAI` (~60k), `OpenHands/OpenHands` (~91k), `Aider-AI/aider` (~50k), `langchain-ai/langgraph` (~46k).

- **`nightly-labs/openbot` (~17k):** A local-first desktop for multiple agents. "Local-first" was the category's trust signal: data and credentials stay on the machine, and the user can see which agent is doing what. It is small in stars but representative of the privacy-conscious branch of agent tooling.
- **`backnotprop/plannotator` (~17k):** A review/annotation layer for agent plans. It lets a human mark up a proposed plan before execution, which is the planning counterpart to gstack's evidence-carrying PR review. Small, focused tools like this were how the ecosystem filled gaps between harnesses.
- **`code-yeongyu/oh-my-openagent` (~72k):** An open agent configuration/aggregation project (the name signals "open agent"). It grew with the same wave as open harnesses and skill packs, and at ~72k stars it would rank inside the main table in a quieter year.
- **`LangBot` (~25k):** Chat-bot infrastructure for Discord, Slack, WeChat, QQ and Telegram. It represents the parallel 2026 market for *conversational* agents in messaging apps, where distribution is the platform's user base rather than a developer's terminal.
- **`microsoft/autogen` (~62k):** Microsoft's classic multi-agent framework. By 2026 it was a mature framework rather than a hot new repo; its stars reflect years of research and enterprise interest in agent conversation patterns.
- **`crewAIInc/crewAI` (~60k):** The role-based "crew" framework, which made multi-agent teams a familiar abstraction before the 2026 harness wave. TradingAgents-style debate frameworks and work-agent apps both drew on its vocabulary.
- **`OpenHands/OpenHands` (~91k):** An open autonomous software-engineering agent platform (formerly OpenDevin lineage). It competes with coding CLIs at the "agent does the task" level and remains one of the larger open agent projects by stars.
- **`Aider-AI/aider` (~50k):** The veteran terminal pair-programming tool. Its git-aware edit loop influenced many later agents; in 2026 it is a reminder that the "agent edits your repo" pattern predates the Claude Code era.
- **`langchain-ai/langgraph` (~46k):** LangChain's graph-based agent orchestration library, focused on explicit state machines/stateful workflows rather than free-form loops. It is the framework answer to the same orchestration problem Orca and ruflo solve at the app layer.

**What the 19–36 cohort shows.** Four bets are visible. **Vendor CLIs** (Claude Code, Codex, Gemini CLI) compete on model quality and integration; **open harnesses** (Opencode, DeepSeek Harness) compete on plugin ecosystems and model freedom; **meta-layers** (Orca, t3code, cc-switch, dsh-Go, paperclip) compete on managing many agents/devices; and **anti-frameworks** (FreeHand) argue that all of this scaffolding is unnecessary. The classic frameworks (AutoGPT, autogen, crewAI, LangGraph) are still present but no longer the center of gravity — the center moved to the harness and the orchestrator. The lingering question is the same one FreeHand poses: as models get stronger, how much of this layer is durable infrastructure versus temporary scaffolding? 2026 did not settle it; it made the scaffolding a large enough market to have its own star rankings.

### 24.4 Memory, RAG, search and web access (37–49)

Memory and retrieval stopped being a back-end concern in 2026 and became visible product categories. Three overlapping markets appear here: **web access** (getting live pages/data into the model), **retrieval** (finding the right document/code/schema chunk) and **memory** (keeping state across sessions). The year's architectural argument was between embedding-first RAG and alternatives — graph, vectorless/reasoning-based indexes and compression layers — and the star counts show both camps thriving. The section also contains the MCP/MCP-server plumbing that made all of it pluggable.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 37 | `firecrawl/firecrawl` | ~218k | Web scraping/search/data infrastructure for agents (plus its "Alexandria" library); the de-facto way agents read the live web. |
| 38 | `xerj-org/xerj` | ~27k | One Rust binary: AI search engine and MCP server indexing code, docs, logs, JSONL/CSV and PDFs with BM25, vector and hybrid search; Elasticsearch-compatible. |
| 39 | `koala73/worldmonitor` | ~94k | Real-time global-intelligence dashboard plus REST API and MCP server: conflicts, shipping chokepoints, markets. |
| 40 | `hindsight` (hindsightai / vectorize-io) | ~73k | Agent memory that learns from experience; took 44% of all new stars in the RAG/memory cohort in late 2026. |
| 41 | `usemoss/moss` | ~5.4k | Low-latency LLM inference with built-in retrieval for voice, web and long-running agents; OpenAI-compatible API. |
| 42 | `headroomlabs-ai/headroom` | ~82k | Compresses tool output, logs, files and RAG chunks before they reach the model: 60–95% fewer tokens on JSON. |
| 43 | `mem0ai/mem0` | ~70k | Drop-in persistent memory layer for agents and apps. |
| 44 | `infiniflow/ragflow` | ~95k | Layout-aware RAG engine with chunk templates and traceable citations, reframed as agent context infrastructure. |
| 45 | `Mintplex-Labs/anything-llm` | ~69k | Local-first "own your intelligence" desktop/server app for chatting with your documents and agents. |
| 46 | `unclecode/crawl4ai` | ~89k | Apache-2.0 crawler that turns web pages into LLM-ready markdown; also powers a hosted agent API. |
| 47 | `PaddlePaddle/PaddleOCR` | ~94k | PDF/image to structured data for AI; the most-starred OCR toolkit, now the input layer for document agents. |
| 48 | `VectifyAI/PageIndex` | ~41k | Vectorless, reasoning-based document index: an architectural challenge to embedding-first RAG. |
| 49 | `volcengine/OpenViking` | ~42k | Represents an agent's knowledge as browsable folders with summaries; +13.6k stars in 13 weeks. |

**37. `firecrawl/firecrawl` — ~218k stars.**

- **What it does:** Web scraping, search and data infrastructure for agents, plus its "Alexandria" library; described in the snapshot as the de-facto way agents read the live web.
- **How it works:** Firecrawl fetches pages, renders JavaScript, converts them into clean markdown/structured data and exposes search/crawl endpoints that agents can call directly or through MCP. It handles the unglamorous parts — proxies, retries, pagination, extraction schemas — so the agent gets usable text instead of raw HTML.
- **Why it spread:** Every browsing or research agent needed this layer, and Firecrawl arrived early with a developer-friendly API. The "Alexandria" library/collection extended it from scraping to curated data, reinforcing the platform story.
- **Notable:** At ~218k stars it is the largest repo in this subsection and larger than many model repos, which is itself a 2026 statement: the boring access layer can out-star the model. It became a default tool named in countless agent tutorials.
- **Caveat:** Scraping legality, robots.txt and site terms vary; hosted plans and rate limits shape real usage; output quality depends on page rendering. Star count does not measure how much of the web it can actually reach or how fresh the index is.

**38. `xerj-org/xerj` — ~27k stars.**

- **What it does:** One Rust binary that is an AI search engine and MCP server, indexing code, docs, logs, JSONL/CSV and PDFs with **BM25, vector and hybrid search**; Elasticsearch-compatible.
- **How it works:** It embeds/builds indexes locally, supports lexical (BM25), dense-vector and hybrid ranking, and exposes search over MCP so an agent can query it as a tool. Elasticsearch-compatible APIs ease migration for teams with existing tooling.
- **Why it spread:** The "single binary, local, no cluster" pitch is a strong contrast to Elasticsearch/vector-DB sprawl, and MCP made it instantly pluggable into the agent ecosystem. Rust and compatibility gave it credibility with infrastructure-minded developers.
- **Notable:** Its ~27k stars are modest next to Firecrawl, but its feature list is the most infrastructure-dense in the subsection: multi-format ingestion, three retrieval modes and an MCP surface in one binary. It is the "self-hosted search engine for agents" archetype.
- **Caveat:** Compatibility claims and retrieval quality were not independently benchmarked here; embedding models and index maintenance still require expertise. A single binary is easy to deploy but not automatically secure or scalable for large corpora.

**39. `koala73/worldmonitor` — ~94k stars.**

- **What it does:** A real-time global-intelligence dashboard plus REST API and MCP server covering conflicts, shipping chokepoints and markets.
- **How it works:** It aggregates live feeds/events into a situational-awareness view (map/timeline/alerts) and exposes the same data programmatically, so agents can query "what changed in region X" rather than scraping news. The MCP server turns the dashboard into an agent tool.
- **Why it spread:** 2026's news cycle was dense with conflict, trade and supply-chain disruption; a single pane that an analyst *or* an agent could query had obvious appeal. The combination of visual dashboard and API/MCP let it serve both human and agent users.
- **Notable:** It is a rare example of a vertical *data product* in the GitHub list, and it shows MCP being used for domain intelligence rather than code. Its ~94k stars put it alongside major RAG infra despite being a single-purpose monitor.
- **Caveat:** "Real-time" depends on upstream feeds and update cadence; accuracy and bias of event classification are not audited, and dashboards can imply more certainty than the data supports. Geopolitical data is high-stakes and should not be relied on without source checks.

**40. `hindsight` (hindsightai / vectorize-io) — ~73k stars.**

- **What it does:** Agent memory that learns from experience; took **44% of all new stars in the RAG/memory cohort in late 2026**.
- **How it works:** Hindsight records interactions/outcomes and turns them into reusable memories, prioritizing what worked and retrieving it in future tasks. Its pitch is memory as an experience-driven system rather than a passive store of embeddings.
- **Why it spread:** The late-2026 star concentration (44% of the cohort's new stars) made it the category's breakout; agent users had tried raw vector stores and found them forgetful or noisy, so a "memory that learns" framing was timely. The dual org naming reflects a project that moved/merged identities while trending.
- **Notable:** Its velocity is one of the strongest signals in the section that *memory specifically* became the scarce resource in the second half of the year, consistent with 24.10. It sits alongside mem0 as one of the two reference memory layers.
- **Caveat:** "Learns from experience" is a design claim; whether it measurably improves task success versus a well-tuned retrieval baseline is not established here. Memory systems can reinforce mistakes and leak private context, and the vendor/product boundary around the repo is unclear.

**41. `usemoss/moss` — ~5.4k stars.**

- **What it does:** Low-latency LLM inference with built-in retrieval for voice, web and long-running agents; OpenAI-compatible API.
- **How it works:** Moss co-locates inference and retrieval so an agent can fetch context and generate in one low-latency path, aimed at interactive voice and continuous agents where a separate retrieval round-trip hurts responsiveness. The OpenAI-compatible endpoint makes it a drop-in for existing clients.
- **Why it spread:** It is included for *velocity/relevance* rather than raw stars (~5.4k), and it represents a 2026 architectural bet: retrieval and serving should be fused for latency-sensitive agents. Voice agents (Sec. 12.4, 24.6) made that latency visible.
- **Notable:** It is the smallest repo in the main table, a deliberate inclusion that shows the ranking is not purely size-ordered. The combo of retrieval + inference + voice/web/long-running use cases makes it a useful marker of where infra was heading.
- **Caveat:** Small project; "low-latency" is relative and depends on hardware/model. Built-in retrieval can be less flexible than a dedicated RAG stack, and the OpenAI-compatible surface is a compatibility promise, not a performance guarantee.

**42. `headroomlabs-ai/headroom` — ~82k stars.**

- **What it does:** Compresses tool output, logs, files and RAG chunks before they reach the model: **60–95% fewer tokens on JSON**.
- **How it works:** A preprocessing layer sits between tools/retrieval and the model, shrinking structured payloads (deduplication, key/format compaction, truncation/summarization) while preserving what the task needs. The token savings are the product; the agent's context window is treated as a budget to manage.
- **Why it spread:** Context limits and per-token costs were universal, and the JSON-specific savings number was concrete and easy to demo. It became part of the "context engineering" cluster with caveman and context-mode.
- **Notable:** The 60–95% range is a vendor-reported figure on JSON payloads, not a universal guarantee; real savings vary by content type. Headroom's rise shows compression becoming its own infrastructure category rather than a prompt trick.
- **Caveat:** Compression is lossy: the field the agent needs may be the one removed, and silent summarization can corrupt tool results. Token savings also do not automatically translate to cost or quality gains if the model then retries or asks for the missing data.

**43. `mem0ai/mem0` — ~70k stars.**

- **What it does:** A drop-in persistent memory layer for agents and apps.
- **How it works:** Mem0 extracts facts/preferences from conversations, stores them in a memory store and retrieves relevant memories for new sessions, exposing a simple API so an app can add long-term memory without building its own pipeline. It sits between raw vector stores and full agent frameworks.
- **Why it spread:** It was one of the earliest and simplest "memory as a library" offerings, and the drop-in API made it a default recommendation. By 2026 it had become a reference point in the memory category even as new entrants (Hindsight) rose.
- **Notable:** Its persistence through the year shows memory being standardized as an API rather than a model feature. It appears in the memory quartet with claude-mem (capture), Hindsight (learning), Graphify (structure) and PageIndex (reasoning-based retrieval).
- **Caveat:** Extracted memories can be wrong, stale or privacy-sensitive; memory quality depends on extraction/retrieval tuning. "Drop-in" does not mean drop-in for every domain, and the hosted/OSS split affects data residency and lock-in.

**44. `infiniflow/ragflow` — ~95k stars.**

- **What it does:** A layout-aware RAG engine with chunk templates and traceable citations, reframed as agent context infrastructure.
- **How it works:** RAGFlow parses documents with layout awareness (tables, headings, multi-column PDFs), applies configurable chunk templates and returns answers with citations back to source spans. The 2026 repositioning treats it as the layer that feeds grounded context to agents, not just a Q&A app.
- **Why it spread:** Document-heavy enterprises needed better-than-naive chunking, and citation traceability addressed trust. Its open-source engine plus UI made it a practical self-hosted alternative to proprietary document AI.
- **Notable:** The reframing from "RAG engine" to "agent context infrastructure" is a compact record of how the category's vocabulary changed during the year. It is one of the larger RAG projects at ~95k stars.
- **Caveat:** Parsing quality still depends on document types and OCR; citations can be misleading if the chunk is wrong. Self-hosting requires operational effort, and "traceable" does not mean the cited passage supports the claim.

**45. `Mintplex-Labs/anything-llm` — ~69k stars.**

- **What it does:** A local-first "own your intelligence" desktop/server app for chatting with your documents and agents.
- **How it works:** It bundles document ingestion, vector storage, model connectors (local or API) and a chat UI into a self-hostable workspace, with multi-user/workspace features for teams. It is an application rather than a library, aimed at users who want ChatGPT-over-your-files without a cloud dependency.
- **Why it spread:** Privacy/local-first demand plus an easy installer made it a default recommendation for "chat with my documents" use cases. The "own your intelligence" slogan captured the year's sovereignty mood (Sec. 24.5, 24.7).
- **Notable:** It is the consumer-facing end of the RAG stack, where the same year's plumbing shows up as a product. Like Open WebUI it competes on packaging and trust rather than retrieval novelty.
- **Caveat:** Running models locally requires adequate hardware; quality varies. Local-first still means *your* machine holds the data, with its own backup/exposure risks, and the app's connectors can send data to external APIs if configured to.

**46. `unclecode/crawl4ai` — ~89k stars.**

- **What it does:** An Apache-2.0 crawler that turns web pages into LLM-ready markdown; it also powers a hosted agent API.
- **How it works:** Crawl4AI fetches and renders pages, extracts main content and emits markdown/chunks suitable for RAG or agent context, with async crawling and extraction strategies. The permissive license and self-hostability made it a common alternative to hosted scrapers.
- **Why it spread:** It hit the same need as Firecrawl for teams that wanted an open, Apache-2.0 option they could run themselves. The hosted API gave non-self-hosters a path, and the markdown-for-LLMs framing was exactly the era's vocabulary.
- **Notable:** Its pairing of OSS crawler + hosted agent API is a common 2026 open-core pattern (Sec. 14.6), and it appears repeatedly in RAG/agent tutorials. It is the largest open crawler in the list.
- **Caveat:** Crawling legality and anti-bot defenses apply; rendering JS-heavy pages can be slow/fragile, and markdown extraction can drop structure. The hosted service's terms and data handling are separate from the Apache-2.0 code.

**47. `PaddlePaddle/PaddleOCR` — ~94k stars.**

- **What it does:** PDF/image-to-structured-data OCR for AI; the most-starred OCR toolkit, now the input layer for document agents.
- **How it works:** PaddleOCR detects text regions, recognizes text (including multilingual and layout-heavy documents), and outputs structured results (text boxes, tables) that downstream RAG/agents can consume. Its 2026 relevance is as the front door for scanned documents that LLMs cannot read directly.
- **Why it spread:** It is a long-running project that became newly central as document agents arrived; OCR is the bottleneck when a PDF is an image. The Paddle ecosystem and multilingual support gave it a wide install base.
- **Notable:** Its ~94k stars put an OCR toolkit above many model repos, another sign that the "input layer" matters. It pairs naturally with RAGFlow, PageIndex and anything-llm.
- **Caveat:** OCR errors propagate into retrieval and answers; table/layout extraction is harder than plain text, and accuracy depends on language, scan quality and model variant. Stars are cumulative; they do not measure accuracy on a specific document set.

**48. `VectifyAI/PageIndex` — ~41k stars.**

- **What it does:** A vectorless, reasoning-based document index: an architectural challenge to embedding-first RAG.
- **How it works:** Instead of chunking and embedding, PageIndex builds a hierarchical/structural representation of a document (a tree of sections/pages) and lets the model reason over that structure to locate relevant content. Retrieval becomes structured navigation/reasoning rather than nearest-neighbor search.
- **Why it spread:** Vector RAG's weaknesses (chunk boundaries, lost context, opaque recall) were widely discussed in 2026, and PageIndex offered a clean alternative with a memorable "vectorless" label. It became the reference point for the anti-embedding camp.
- **Notable:** It pairs with the year's "agentic RAG" discussion (Sec. 8.3) and with Graphify's no-vector-store graph. Its ~41k stars are notable for an architectural thesis rather than a product feature.
- **Caveat:** Reasoning-based navigation can be slower and costlier per query than a vector lookup, and it depends on document structure being parseable. "Vectorless" is not universally better; it shifts the failure mode from recall to navigation/parse errors.

**49. `volcengine/OpenViking` — ~42k stars.**

- **What it does:** Represents an agent's knowledge as **browsable folders with summaries**; gained **+13.6k stars in 13 weeks**.
- **How it works:** Instead of an opaque vector store, OpenViking organizes context into a hierarchical folder-like structure with summaries at each level, so an agent (or human) can navigate from a high-level summary down to details. It is a "context filesystem" for agents.
- **Why it spread:** The folder metaphor is immediately understandable, and a Chinese infrastructure vendor (Volcengine) with a large platform audience pushed it into the ecosystem. The 13.6k-in-13-weeks velocity signals a concentrated 2026 surge.
- **Notable:** It sits with Graphify and PageIndex as a *structured* alternative to embedding-only memory, and its folder/browse model is a direct ancestor of the "agent knowledge as filesystem" idea that MCP servers later echoed. It is one of several entries here that come from Chinese infra vendors rather than startups.
- **Caveat:** Summaries can lose or distort detail; hierarchy must be maintained as knowledge changes. Browseable structure helps humans but may be less efficient than dense retrieval for large, flat corpora, and the velocity surge says little about retention.

**Also in this category.** `StarTrail-org/LEANN` (~14k, 97% storage saving on-device RAG), `HKUDS/LightRAG` (~41k), `deepset-ai/haystack` (~27k), `LibreChat-AI/LibreChat` (~48k), `DeusData/codebase-memory-mcp` (~50k), `apify/apify-mcp-server`, `punkpeye/awesome-mcp-servers` (~99k), MCP reference servers (~91k), MCP Python SDK (~25k), `ChromeDevTools/chrome-devtools-mcp` (~63k, Chrome DevTools for agents), `openai/mcpfs` (~3.2k, mounts MCP servers as a read-only filesystem).

- **`StarTrail-org/LEANN` (~14k):** On-device RAG with a claimed **97% storage saving**, aimed at running retrieval on laptops/phones without a large vector index. It is the storage-efficiency end of the memory/RAG boom and a companion to the on-device trend in Sec. 17.
- **`HKUDS/LightRAG` (~41k):** A lightweight graph-based RAG approach that became a popular research-friendly alternative to heavier stacks. Its presence in "also" understates its influence in the graph-RAG niche; it is associated with the same lab as DeepTutor.
- **`deepset-ai/haystack` (~27k):** A mature framework for composing RAG/agent pipelines. It is older than the 2026 cohort, and its stars reflect sustained use as an orchestration library rather than a viral moment.
- **`LibreChat-AI/LibreChat` (~48k):** A self-hosted chat interface for documents, agents and multiple model providers; listed here because of its RAG/chat-with-docs role, though it also fits the local-runtime section. It is the open-source alternative to many hosted chat products.
- **`DeusData/codebase-memory-mcp` (~50k):** An MCP server that gives agents persistent memory over a codebase, combining the memory and code-understanding themes. Its ~50k stars show how much attention went to MCP wrappers for specific context sources.
- **`apify/apify-mcp-server`:** Exposes the Apify scraping/actor marketplace to agents via MCP. It represents the connector economy: existing data platforms wrapping themselves as agent tools.
- **`punkpeye/awesome-mcp-servers` (~99k):** The most-starred MCP directory, at nearly 100k stars. The *list* out-starred almost every individual server, which is a strong signal of how fragmented and fast-moving the MCP ecosystem was in 2026.
- **MCP reference servers (~91k):** The official collection of example/reference MCP servers (filesystem, git, fetch and similar). It is the normative plumbing that taught the ecosystem what a server should look like; its star count reflects its role as documentation as much as code.
- **MCP Python SDK (~25k):** The official Python toolkit for building MCP servers/clients. It is the developer on-ramp for the connector ecosystem and a dependency behind many of the tools above.
- **`ChromeDevTools/chrome-devtools-mcp` (~63k):** Gives agents Chrome DevTools capabilities (inspect pages, read console/network, take screenshots) over MCP. It was one of the breakout MCP servers because browser debugging is a natural agent task and the surface was familiar to every web developer.
- **`openai/mcpfs` (~3.2k):** Mounts MCP servers as a read-only filesystem, letting an agent browse MCP tools/resources like files. Small but conceptually neat: it is the filesystem-interface idea from OpenViking applied to the MCP layer.

**What the 37–49 cohort shows.** The stack split into **access** (Firecrawl, crawl4ai, Agent-Reach), **index** (RAGFlow, xerj, PageIndex, OpenViking, Graphify), **memory** (mem0, Hindsight, claude-mem, LEANN, codebase-memory-mcp) and **context economy** (Headroom, caveman, context-mode). The direction of travel in 2026 was from "put text in a vector DB" toward deliberately designed context: structure, compression, experience and filesystem-like navigation. The MCP ecosystem (reference servers, SDK, awesome list, domain servers like chrome-devtools-mcp and apify) is the connective tissue; its star counts dwarfs many individual tools and shows that *protocols and directories* became a major locus of attention. Caveat across the board: benchmark claims (storage saving, token reduction, retrieval quality) are vendor-reported and often task-specific, and none of these systems solves the underlying data-quality/privacy problem.

### 24.5 Local runtime, inference, training and API plumbing (50–61)

This is the section's infrastructure core: the runtimes that execute models, the libraries that fine-tune them and the gateways that route between them. It is also the most "cumulative" group — several of these projects predate 2026 by years — so star totals here mainly measure how much the AI wave amplified existing defaults. The 2026 story inside the group is not one repo's rise but the **standardization of local inference** (Ollama, llama.cpp, LocalAI, Open WebUI), the **commoditization of fine-tuning** (Unsloth, LlamaFactory) and the **API aggregation layer** (LiteLLM, freellmapi).

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 50 | `ollama/ollama` | ~190k | The default local LLM runtime; now runs Inkling, Kimi, GLM, MiniMax, DeepSeek, Qwen, Gemma and more. |
| 51 | `huggingface/transformers` | ~170k | The canonical model-definition library for text, vision, audio and multimodal models. |
| 52 | `ggml-org/llama.cpp` | ~138k | C/C++ inference engine that made local LLMs mainstream; fastest-growing community project in Octoverse. |
| 53 | `vllm-project/vllm` | ~99k | High-throughput, memory-efficient LLM serving engine; also on Octoverse's fastest-growing lists. |
| 54 | `open-webui/open-webui` | ~161k | Self-hosted ChatGPT-style interface for Ollama and OpenAI-compatible APIs. |
| 55 | `langchain-ai/langchain` | ~151k | The original agent/LLM app framework, repositioned as "the agent engineering platform". |
| 56 | `langgenius/dify` | ~163k | GUI for building LLM workflows, agents and RAG; one of the biggest AI app platforms. |
| 57 | `unslothai/unsloth` | ~84k | Fast, low-memory fine-tuning and local running of LLMs and diffusion models. |
| 58 | `hiyouga/LlamaFactory` | ~77k | Unified fine-tuning for 100+ LLMs/VLMs. |
| 59 | `BerriAI/litellm` | ~65k | One OpenAI-compatible gateway in front of 100+ LLM APIs. |
| 60 | `mudler/LocalAI` | ~51k | Open-source local engine for LLMs, image and audio models. |
| 61 | `tashfeenahmed/freellmapi` | ~66k | 87 free LLM providers and 1,313 endpoints behind a single `/v1` endpoint; ~10B tokens/month. |

**50. `ollama/ollama` — ~190k stars.**

- **What it does:** The default local LLM runtime; the snapshot lists support for Inkling, Kimi, GLM, MiniMax, DeepSeek, Qwen, Gemma and more.
- **How it works:** Ollama wraps model download, quantization, GPU/CPU offload and a local HTTP server behind a simple CLI/API (`pull`, `run`, OpenAI-compatible endpoints). It handles the packaging that made "run a model on my laptop" a one-command experience.
- **Why it spread:** It is the default because it made local inference feel like Docker-for-models: model registry, one command, sane defaults. 2026's wave of open-weight releases (Sec. 6) gave it a steady supply of new models to host.
- **Notable:** Its model list is a map of the open-weight year: Kimi, GLM, MiniMax, DeepSeek, Qwen and Gemma all appear. It is the substrate under many desktop apps in this section, including Open WebUI and all-uncensored-ai.
- **Signal:** Star count is years of compounding adoption plus 2026's open-weight wave; it is the least "overnight" repo in the section.
- **Caveat:** Convenience hides configuration: performance depends on quantization/GPU and can lag specialized engines like vLLM. Model licenses and community uploads are not uniformly vetted.

**51. `huggingface/transformers` — ~170k stars.**

- **What it does:** The canonical model-definition library for text, vision, audio and multimodal models.
- **How it works:** It provides standard model architectures, tokenizers, processors and `pipeline`/`AutoModel` APIs so a checkpoint can be loaded and run in a consistent way across modalities. Most open-weight releases publish a Transformers-compatible implementation.
- **Why it spread:** It became the reference interface between model publishers and application developers; supporting Transformers is table stakes for a new open model. The 2026 multimodal wave (Sec. 8.4, 12.1) kept expanding its scope.
- **Notable:** Its role is normative rather than merely popular: "works with Transformers" is a compatibility statement. It is the GitHub anchor for the Hugging Face ecosystem covered in Sec. 22.
- **Signal:** Long-running cumulative stars; relevance in 2026 came from breadth (text/vision/audio) and model coverage, not a viral moment.
- **Caveat:** It is not the fastest inference path; production serving often uses vLLM/llama.cpp under the hood. API churn and per-model quirks still require version pinning.

**52. `ggml-org/llama.cpp` — ~138k stars.**

- **What it does:** The C/C++ inference engine that made local LLMs mainstream; named a **fastest-growing community project** in Octoverse 2026.
- **How it works:** It implements efficient inference (GGUF quantization, CPU/GPU offload, many backends) in portable C/C++, so models run on laptops, phones, Macs and mixed hardware. It is the engine behind many local apps and wrappers, including Ollama-style flows.
- **Why it spread:** Portability plus quantization was the unlock for local AI; every new open model tends to get a GGUF path quickly. Octoverse's fastest-growing ranking confirms it was still compounding in 2026.
- **Notable:** It is the clearest example of a low-level project whose influence exceeds its star count, because it is embedded in other tools. It also anchors the local/edge trend in Sec. 17 and Sec. 11.6.
- **Signal:** Sustained community velocity; its stars are a proxy for the entire local-inference ecosystem.
- **Caveat:** Performance and feature support vary by backend/hardware; keeping up with new architectures requires rapid upstream work. Quantized models trade quality for size, and "runs locally" says nothing about the model's quality.

**53. `vllm-project/vllm` — ~99k stars.**

- **What it does:** A high-throughput, memory-efficient LLM serving engine, also on Octoverse's fastest-growing lists.
- **How it works:** vLLM uses paged attention and continuous batching to serve many requests efficiently on GPUs, exposing an OpenAI-compatible server. It is optimized for datacenter throughput rather than laptop convenience.
- **Why it spread:** As teams moved from demos to production, serving cost and concurrency became the bottleneck; vLLM became the default open serving layer and is widely used by hosted providers and self-hosters alike.
- **Notable:** Its ~99k stars and Octoverse velocity show the "serve it yourself" tier growing alongside managed APIs. It is the performance-oriented counterpart to Ollama.
- **Signal:** Fastest-growing list placement; demand for efficient self-hosted serving.
- **Caveat:** Hardware-hungry and operationally complex compared with local runtimes; Toyota-level throughput claims depend on model/batch/hardware. It is an engine, not a full platform.

**54. `open-webui/open-webui` — ~161k stars.**

- **What it does:** A self-hosted ChatGPT-style interface for Ollama and OpenAI-compatible APIs.
- **How it works:** It provides a web UI with chat history, model selection, documents/RAG hooks, users/permissions and tool integrations, pointing at local or remote endpoints. It is the friendly front end for the plumbing underneath.
- **Why it spread:** It gave self-hosters a polished alternative to cloud chat in one container, and it kept adding features as the ecosystem standardized on OpenAI-compatible APIs.
- **Notable:** Its broad compatibility made it a hub: it can front Ollama, vLLM, LiteLLM or hosted APIs. It is the "consumer surface" of local AI, alongside anything-llm and LibreChat.
- **Signal:** Very large cumulative adoption; 2026 growth tied to local/sovereign AI rather than a new capability.
- **Caveat:** Feature breadth can outpace security hardening; exposing it publicly requires care. Quality depends entirely on the model backend chosen.

**55. `langchain-ai/langchain` — ~151k stars.**

- **What it does:** The original agent/LLM app framework, repositioned in 2026 as "the agent engineering platform".
- **How it works:** It provides abstractions for models, tools, retrievers, chains and agents, plus integrations with vector stores/APIs. The repositioning packages those pieces around agent development and observability rather than simple chains.
- **Why it spread:** It was the default framework of the 2023–2024 wave and retained a huge user base; 2026's agent turn gave it a new narrative and fresh integrations.
- **Notable:** Its size (~151k) reflects both the largest AI app framework and the long tail of tutorials built on it. The rebrand is a useful marker of how "chains" gave way to "agents" in the year's vocabulary.
- **Signal:** Legacy scale plus repositioning; its star total is not a 2026 velocity story.
- **Caveat:** Framework abstraction can obscure what the model actually does and add dependency weight; many teams moved to lighter SDKs or harnesses. The "platform" label is vendor positioning.

**56. `langgenius/dify` — ~163k stars.**

- **What it does:** A GUI for building LLM workflows, agents and RAG; one of the biggest AI app platforms.
- **How it works:** Dify combines a visual workflow/agent builder with a backend for prompt orchestration, retrieval, tools, logging and deployment (often self-hosted or cloud). It targets teams that want to assemble AI apps without writing all the glue.
- **Why it spread:** The no-code/low-code builder market was large, and Dify's open-core/self-host option appealed to enterprises worried about data location. Its plugin/integration breadth increased through 2026.
- **Notable:** It is the application-builder counterpart to LangChain's library and Ollama's runtime; together they show the stack specializing into layers.
- **Signal:** Sustained platform growth; its ~163k stars make it one of the largest non-model AI repos.
- **Caveat:** Visual builders can become hard to version/debug; exported apps still need security and evaluation. Self-hosting and cloud editions differ in features and data handling.

**57. `unslothai/unsloth` — ~84k stars.**

- **What it does:** Fast, low-memory fine-tuning and local running of LLMs and diffusion models.
- **How it works:** Unsloth optimizes training kernels and memory management (for example fused operations, quantization-aware paths) so consumer GPUs can fine-tune larger models with less VRAM. It integrates with common training stacks and publishes ready notebooks.
- **Why it spread:** Fine-tuning was becoming a normal workflow for open-weight users, and Unsloth made it feasible on a single consumer GPU. The "2x faster, less memory" pitch is concrete and easy to verify on a laptop.
- **Notable:** Its 2026 scope extended to diffusion models as well as LLMs, mirroring the multimodal trend. It is a key reason the "I fine-tuned a model at home" genre kept growing.
- **Signal:** Strong practitioner adoption; stars reflect the maker/enthusiast audience more than enterprise procurement.
- **Caveat:** Speed/memory claims are benchmark- and model-specific; fine-tuning quality still requires data curation and evaluation. Consumer-GPU fine-tuning can produce models that are worse than the base for real tasks.

**58. `hiyouga/LlamaFactory` — ~77k stars.**

- **What it does:** Unified fine-tuning for 100+ LLMs and VLMs.
- **How it works:** LlamaFactory wraps multiple training methods (full, LoRA/QLoRA, preference tuning and others) and model architectures behind a CLI/web UI, so users can fine-tune many model families without rewriting training code.
- **Why it spread:** It reduced fine-tuning to configuration and covered a huge model list, including vision-language models as the multimodal wave grew. Its research lineage and reproducibility gave it credibility.
- **Notable:** It is the "one framework, many models" counterpart to Unsloth's speed focus; together they dominate the open fine-tuning tutorial space.
- **Signal:** Sustained, community-driven; breadth of supported models is its growth engine.
- **Caveat:** "Unified" support can mean uneven per-model quality; default configs are not tuned for every dataset. Fine-tuning still needs data hygiene and held-out evaluation.

**59. `BerriAI/litellm` — ~65k stars.**

- **What it does:** One OpenAI-compatible gateway in front of 100+ LLM APIs.
- **How it works:** LiteLLM proxies requests, normalizes provider differences, and adds routing, fallbacks, keys/budgets, logging and spend tracking. Apps talk to one endpoint; LiteLLM handles provider translation.
- **Why it spread:** Teams using multiple vendors (or switching models for cost) needed a common interface and cost controls; LiteLLM became the standard open proxy. The 2026 price competition (Sec. 14.1) made routing/fallback more valuable.
- **Notable:** It is the API-plumbing layer that makes multi-model agents practical and is commonly deployed alongside Open WebUI and other UIs.
- **Signal:** Enterprise/practitioner utility rather than viral attention; its ~65k stars reflect real integration pain.
- **Caveat:** A gateway sees all prompts/keys: it is a high-value target and must be secured. Provider-specific features can lag or differ in translation, and cost tracking is only as accurate as provider billing data.

**60. `mudler/LocalAI` — ~51k stars.**

- **What it does:** An open-source local engine for LLMs, image and audio models.
- **How it works:** LocalAI provides an OpenAI-compatible API server that can run multiple backends (llama.cpp and others) locally, including text, image generation and speech models, with a model config system. It is a drop-in local endpoint for apps built against OpenAI.
- **Why it spread:** It offered a self-hosted, multi-modal alternative to hosted APIs before and alongside Ollama, with a strong "no GPU required"/community orientation. Its compatibility made it easy to slot into existing apps.
- **Notable:** Its broader modality coverage (image/audio as well as text) distinguishes it from text-first runtimes, and it is a common recommendation in sovereign/local-AI stacks.
- **Signal:** Steady community growth; local-first demand plus OpenAI compatibility.
- **Caveat:** Performance and model support depend on the selected backend/hardware; configuration is more involved than Ollama. Running many modalities locally raises resource and security considerations.

**61. `tashfeenahmed/freellmapi` — ~66k stars.**

- **What it does:** Aggregates **87 free LLM providers and 1,313 endpoints** behind a single `/v1` endpoint, with a reported **~10B tokens/month**.
- **How it works:** A routing/proxy layer that discovers or bundles free-tier provider endpoints and exposes one OpenAI-compatible interface, handling failover/rotation across them so an app can use free capacity without per-provider code.
- **Why it spread:** The pitch — one endpoint, many free models — is irresistible to hobbyists and cost-sensitive builders, and the numbers (87 providers, 1,313 endpoints) are concrete. It rode the same multi-provider aggregation trend as LiteLLM but with a free-tier twist.
- **Notable:** The ~10B tokens/month figure is **vendor-reported** and reflects throughput across free tiers, not a quality or reliability metric. It is a 2026 artifact of the API price war and abundant free trials.
- **Signal:** High attention from cost-conscious users; counts and throughput are self-reported.
- **Caveat:** Free endpoints have unstable capacity, terms-of-service limits and inconsistent quality; routing across them may violate individual provider terms. It should not be used for sensitive data or production SLAs, and the throughput number is unverified.

**Also in this category.** `vllm-project/vllm-ascend` and `sgl-project/sglang` on Octoverse's fastest-growing community list; `rasbt/LLMs-from-scratch` (~110k) and `jingyaogong/minimind` (~77k) below.

- **`vllm-project/vllm-ascend` and `sgl-project/sglang`:** Both appeared on Octoverse's fastest-growing community list. vllm-ascend extends vLLM to Huawei Ascend hardware — a direct sign of the Chinese domestic-silicon push (Sec. 11.5) — while SGLang is a high-performance serving framework competing with vLLM on throughput and structured generation. Their placement in "also" understates their infrastructure importance; they are the serving layer for a large share of open-model deployments.
- **`rasbt/LLMs-from-scratch` (~110k):** The standard textbook repo for building a GPT-style model in PyTorch, covered as a learning repo in Sec. 24.7. Its presence here reflects its role as the canonical way practitioners learn what the serving stacks are actually running.
- **`jingyaogong/minimind` (~77k):** The "train a small LLM in ~2 hours" repo, also in Sec. 24.7. It belongs to the same educational/training cluster and is frequently paired with Unsloth/LlamaFactory in tutorials about training your own model.

**What the 50–61 cohort shows.** The infrastructure layer hardened. Ollama/llama.cpp/LocalAI made local inference normal; vLLM/SGLang/vllm-ascend made self-hosted serving a serious alternative; Open WebUI/anything-llm gave it a face; Unsloth/LlamaFactory made fine-tuning routine; LiteLLM/freellmapi turned many providers into one endpoint. The 2026-specific twist is not a new engine but the *multiplication of endpoints and hardware*: free-tier aggregators, Ascend/domestic silicon, and OpenAI-compatible everything. The caveat is that compatibility and convenience layer over real differences — a single `/v1` endpoint does not make 87 providers equally reliable, and a local runtime does not make a weak model strong.

### 24.6 Video, audio, voice and media production (62–76)

The biggest "what people did with AI" cluster: agents write video code,
clone voices, dub, clip long videos and generate music. Two production models dominate. One compiles *code to video* (HTML/React/Remotion → deterministic MP4), which is cheap, inspectable and agent-friendly; the other is an *agentic pipeline* that chains scripting, stock/generated footage, TTS, subtitles and editing. Voice followed the same path as image/video: open models, local cloning, dubbing and real-time translation, with the 2026 twist that speech-to-speech became interactive.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 62 | `heygen-com/hyperframes` | ~105k | Open-source agent video editor: write HTML/CSS/animation, render deterministic MP4; works with Claude Code, Codex or the Studio app. |
| 63 | `OpenMontageInc/OpenMontage` | ~89k | Agentic full video-production pipeline: prompt → script, animation, voiceover, editing, final render. |
| 64 | `harry0703/MoneyPrinterTurbo` | ~147k | Topic/keyword → script → stock footage → TTS → subtitles → finished short video (9:16 and 16:9). |
| 65 | `debpalash/VoiceStudio` | ~129k | Fully local ElevenLabs alternative: voice cloning, voice design, dubbing, dictation, transcription, audiobooks in 646 languages. |
| 66 | `Anil-matcha/Open-Generative-AI` | ~38k | Free/open studio for image, video, cinema and lip-sync across 400+ models and 14 studios, explicitly unrestricted; Jan–Mar 2026 cohort. |
| 67 | `bilibili/GPT-SoVITS` | ~65k | Few-shot voice cloning/TTS from as little as 1 minute of audio. |
| 68 | `ggml-org/whisper.cpp` | ~56k | C/C++ port of Whisper: local speech recognition everywhere. |
| 69 | `fishaudio/fish-speech` | ~34k | Open TTS/voice-cloning model; also spawned `realtime1-mini-thinker` (HF viral). |
| 70 | `resemble-ai/chatterbox` | ~28k | MIT-licensed open TTS and voice cloning. |
| 71 | `SWivid/F5-TTS` | ~16k | Zero-shot voice cloning with flow matching. |
| 72 | `VUILabsAI/Luna-Translator` | ~8.4k | Real-time speech-to-speech simultaneous interpreting on web, iOS, macOS and Android. |
| 73 | `lemomo-ai/lemo-opuscar` | ~30k | 99 film styles made entirely in code for Claude Code (style prompt plus a demo film, no video model). |
| 74 | `Vincentwei1021/video-shotcraft` | ~27k | Cinematic product-promo skill for Claude Code/Codex: 124 Remotion shot recipes, 150 motion previews, beat sync. |
| 75 | `zhouxiaoka/autoclip` | ~24k | Open-source OpusClip alternative: local-first AI clipping and MCP server, link to shorts, subtitles, covers, post copy. |
| 76 | `JunYaooo/rea-video` | ~19k | Reverse-engineer any video shot by shot (filmed, AI-generated or coded) and produce a remake plan in an open VIDEO.md format. |

**62. `heygen-com/hyperframes` — ~105k stars.**

- **What it does:** An open-source agent video editor: write HTML/CSS/animation and render a deterministic MP4; works with Claude Code, Codex or the Studio app.
- **How it works:** Videos are code. The agent authors HTML/CSS/animation that a headless renderer captures frame-by-frame, so output is reproducible and diffable rather than sampled from a video model.
- **Why it spread:** HeyGen's brand plus the "video as code" thesis; deterministic rendering avoids generative video's inconsistency and cost, and coding agents were already good at HTML/CSS.
- **Notable:** The agent can edit the same artefact with normal code review. It is the clearest expression of the compile-to-video trend in 24.10.
- **Caveat:** Code-rendered motion is not photoreal generative video; design quality still depends on the author/agent, and browser rendering at scale is compute-heavy.

**63. `OpenMontageInc/OpenMontage` — ~89k stars.**

- **What it does:** An agentic full video-production pipeline: prompt → script, animation, voiceover, editing and final render.
- **How it works:** Multiple agent stages handle script, visuals/animation, TTS and assembly, keeping the workflow inside one montage project rather than stitching separate SaaS products together.
- **Why it spread:** It promises the whole "faceless video" stack in one open project, matching the creator-economy demand that MoneyPrinterTurbo proved.
- **Notable:** It sits between code-based editors (HyperFrames) and clip factories (MoneyPrinterTurbo) as an end-to-end agentic studio.
- **Caveat:** Pipeline quality is only as good as its weakest stage; stock/generated visuals and TTS can look/sound cheap, and long renders are compute-intensive.

**64. `harry0703/MoneyPrinterTurbo` — ~147k stars.**

- **What it does:** Topic/keyword → script → stock footage → TTS → subtitles → finished short video in 9:16 and 16:9.
- **How it works:** A scripted pipeline using an LLM for the script, stock-video search/download, TTS and subtitle burn-in, assembled with ffmpeg-style tooling; the user supplies a topic and gets a ready short.
- **Why it spread:** It is the archetypal "faceless channel" tool: clear input/output, free, and directly tied to a monetization dream. Its ~147k stars make it the largest video repo here.
- **Notable:** Long-lived and widely cloned; it defined the "topic to short" category that later agent skills refined.
- **Caveat:** Output is formulaic, stock footage licensing/attribution matters, and platform rules on synthetic/low-effort content can limit monetization.

**65. `debpalash/VoiceStudio` — ~129k stars.**

- **What it does:** A fully local ElevenLabs alternative: voice cloning, voice design, dubbing, dictation, transcription and audiobooks in **646 languages**.
- **How it works:** It bundles open TTS/ASR models and a local app for cloning/design/dubbing, keeping audio on the user's machine instead of a hosted voice API.
- **Why it spread:** ElevenLabs' quality set the bar, and a local, no-subscription alternative hit the sovereignty/cost nerve; the 646-language claim is a strong differentiator.
- **Notable:** It is the voice-side proof of the local-media trend and pairs with GPT-SoVITS, Chatterbox, F5-TTS and fish-speech.
- **Caveat:** Local voice cloning raises consent/deepfake risks; "646 languages" is a coverage claim, not uniform quality; hardware limits throughput.

**66. `Anil-matcha/Open-Generative-AI` — ~38k stars.**

- **What it does:** A free/open studio for image, video, cinema and lip-sync across **400+ models and 14 studios**, explicitly unrestricted; part of the Jan–Mar 2026 cohort.
- **How it works:** It aggregates many open/accessible generative models under one interface, aiming to be an unrestricted creative suite (image, video, cinema-style generation, lip-sync).
- **Why it spread:** It arrived early in 2026 when users were hunting for uncensored/unrestricted alternatives (Sec. 24.7, Sec. 22), and the model/studio counts made it look comprehensive.
- **Notable:** Its "explicitly unrestricted" positioning is a political statement as much as a feature, matching the local/uncensored subculture.
- **Caveat:** "400+ models" is an aggregation claim; upstream licenses, safety filters and availability vary, and unrestricted tools shift legal/ethical responsibility to the user.

**67. `bilibili/GPT-SoVITS` — ~65k stars.**

- **What it does:** Few-shot voice cloning and TTS from as little as one minute of audio.
- **How it works:** A two-stage TTS system (speaker encoding plus text-to-speech synthesis) tuned for very low-data cloning; the project provides training/inference code and pretrained models.
- **Why it spread:** It was one of the earliest strong open few-shot cloners, backed by Bilibili's reach in the Chinese ecosystem; one-minute cloning was a breakthrough demo.
- **Notable:** Its lineage predates 2026 but its use exploded with local voice/dubbing and video translation; it is a common base for Chinese dubbing workflows.
- **Caveat:** Voice cloning consent and deepfake laws apply; cloning quality varies with accent/noise, and misuse is easy. It is a model/toolkit, not a governed service.

**68. `ggml-org/whisper.cpp` — ~56k stars.**

- **What it does:** A C/C++ port of Whisper: local speech recognition everywhere.
- **How it works:** It runs Whisper models efficiently on CPU/edge hardware with quantization and ggml backends, exposing CLI/library bindings for transcription on phones, laptops and servers.
- **Why it spread:** It made accurate ASR local and embeddable, the same "ggml portability" play as llama.cpp. Every local voice pipeline needs a transcriber, and whisper.cpp became the default.
- **Notable:** It is infrastructure under VoiceStudio, dictation apps, dubbing and video-subtitle pipelines.
- **Caveat:** Accuracy depends on model size/language/audio quality; timestamps and diarization are not solved by ASR alone, and CPU speed varies widely.

**69. `fishaudio/fish-speech` — ~34k stars.**

- **What it does:** Open TTS and voice-cloning model; also spawned `realtime1-mini-thinker`, which went viral on Hugging Face.
- **How it works:** A neural TTS/voice-cloning model with multilingual support, released with weights and inference code; the realtime variant targets low-latency spoken interaction.
- **Why it spread:** The open weights plus strong multilingual cloning made it a favorite for dubbing and character voices; the HF spinoff extended its reach into the realtime/voice-agent wave.
- **Notable:** Its HF derivative is a case of GitHub model code and Hugging Face virality reinforcing each other (Sec. 22).
- **Caveat:** Voice cloning misuse; quality/robustness vary by language; "realtime" is a latency claim dependent on hardware.

**70. `resemble-ai/chatterbox` — ~28k stars.**

- **What it does:** MIT-licensed open TTS and voice cloning.
- **How it works:** Resemble AI released a TTS model with cloning under a permissive license, making commercial-friendly voice synthesis available without a hosted API.
- **Why it spread:** The MIT license is the draw: many open voice models are research-only or unclear. It became a default for builders who need legal clarity.
- **Notable:** It is the license-led contrast to GPT-SoVITS/F5-TTS in the voice cohort (Sec. 14.6 on license economics).
- **Caveat:** Permissive code/model licenses do not remove consent/deepfake obligations; model quality and language coverage are narrower than the biggest commercial APIs.

**71. `SWivid/F5-TTS` — ~16k stars.**

- **What it does:** Zero-shot voice cloning with flow matching.
- **How it works:** F5-TTS uses a flow-matching generative model conditioned on a short reference clip, producing natural speech without per-speaker fine-tuning ("zero-shot").
- **Why it spread:** Flow matching gave strong quality with simpler training/inference than diffusion, and zero-shot cloning was a compelling research demo. It became a reference implementation for the technique.
- **Notable:** Lower star count but high research influence; it is cited and forked across voice cloning projects.
- **Caveat:** Zero-shot quality varies with reference audio/accent; deepfake/consent risks; it is a research model more than a product, with limited multilingual guarantees.

**72. `VUILabsAI/Luna-Translator` — ~8.4k stars.**

- **What it does:** Real-time speech-to-speech simultaneous interpreting on web, iOS, macOS and Android.
- **How it works:** Captures speech, transcribes/translates and re-synthesizes in the target language with low enough latency for conversation, shipped as cross-platform clients.
- **Why it spread:** Simultaneous interpretation is a killer app for voice models, and a cross-platform local/client app made it tangible. Inclusion (at ~8.4k) reflects relevance/velocity rather than scale.
- **Notable:** It represents the shift from dubbing pre-recorded audio to live bilingual conversation (Sec. 12.4).
- **Caveat:** Latency, accent and domain accuracy still limit real negotiations; "simultaneous" usually means near-real-time with turn-taking, and mobile resource use matters.

**73. `lemomo-ai/lemo-opuscar` — ~30k stars.**

- **What it does:** 99 film styles made entirely in code for Claude Code — a style prompt plus a demo film, **no video model**.
- **How it works:** Each "style" is a code/rendering recipe and prompt that an agent applies to produce a short film with deterministic motion/graphics; the demo film shows the result.
- **Why it spread:** It proved that "cinematic" could come from code and editing rules rather than a generative video model, and the 99-style catalogue was browseable and shareable.
- **Notable:** The "no video model" claim is important: it is prompt/engineering IP, not a new model, and fits the skills-as-product pattern.
- **Caveat:** Style recipes are aesthetic starting points; results depend on the agent's execution and rendering stack. "99 styles" is a catalogue, not evidence of quality.

**74. `Vincentwei1021/video-shotcraft` — ~27k stars.**

- **What it does:** A cinematic product-promo skill for Claude Code/Codex: **124 Remotion shot recipes, 150 motion previews, beat sync**.
- **How it works:** The skill supplies reusable Remotion/React shot components and timing guidance (cut on beats, camera moves, transitions) that an agent assembles into a promo video.
- **Why it spread:** It turns "make a product video" into a concrete library of shots; Remotion's ecosystem made the output programmatic, and previews made the recipes easy to evaluate.
- **Notable:** A clear case of the skills layer specializing by domain (video) on top of an existing rendering framework (Remotion).
- **Caveat:** Recipe counts are catalogue size, not quality; output needs product assets/brand input and human direction, and beat sync depends on the music track.

**75. `zhouxiaoka/autoclip` — ~24k stars.**

- **What it does:** An open-source OpusClip alternative: local-first AI clipping and MCP server, link to shorts, subtitles, covers and post copy.
- **How it works:** Takes a long video link/file, finds highlight segments (transcript + model scoring), cuts vertical shorts, adds subtitles/covers and generates post copy; the MCP server lets agents trigger clipping.
- **Why it spread:** OpusClip was a paid category; a local/open clone with an MCP surface tapped both the cost and agent-integration demand.
- **Notable:** It is one of the few media skills with an explicit MCP server, making clipping callable from Claude Code-style agents.
- **Caveat:** Highlight detection is heuristic; local transcription/rendering needs compute; platform ToS and copyright on source/downloaded video apply.

**76. `JunYaooo/rea-video` — ~19k stars.**

- **What it does:** Reverse-engineer any video shot by shot (filmed, AI-generated or coded) and produce a remake plan in an open **VIDEO.md** format.
- **How it works:** An agent skill that breaks a video into shots, analyses framing/motion/cuts and writes a structured remake plan (prompts/instructions per shot) into a portable markdown file.
- **Why it spread:** It rides `rea`'s "reverse engineer anything" brand into video, and VIDEO.md gives the output a shareable, standard-looking format — the skills equivalent of a spec.
- **Notable:** It connects the reverse-engineering theme (Sec. 24.9) to media and the "video as code" stack; the open file format is the distinguishing idea.
- **Caveat:** Shot analysis is approximate; a remake plan is not the original assets or model, and copying a video's style/likeness can raise copyright issues.

**Also in this category.** `hypit-ai/hypit` (~33k, clone viral videos with agents), `nexu-io/openmotion` (~20k), `ATH-MaaS/Pixelle-Video` (~30k), `maobao-ai/banana3-25d-parallax` (~1.1k, flat image to 60fps 2.5D parallax with Nano Banana 3), `dexhunter/seedance2-skill` (~4.5k), `LearnPrompt/awesome-seedance` (~2.6k), `GTAI-1/flow-mcp`, `shinyobjectz/raea` (~6.3k), `digitalsamba/agent-video-toolkit`, `PurpleDoubleD/locally-uncensored` (~9k), `kajisho5/ffmpeg-skill` (~17k).

- **`hypit-ai/hypit` (~33k):** Clones viral videos with agents — analyse a hit short's structure and rebuild it. It turns "viral format" into a repeatable pipeline and is one of the clearer 2026 "reverse-engineer the format" media tools.
- **`nexu-io/openmotion` (~20k):** An open motion-graphics/video tool in the code-to-video family. It sits alongside HyperFrames/Remotion and shows the category broadening beyond a single renderer.
- **`ATH-MaaS/Pixelle-Video` (~30k):** A template/pipeline-style video generator; part of the same short-video factory wave as MoneyPrinterTurbo and OpenMontage.
- **`maobao-ai/banana3-25d-parallax` (~1.1k):** Flat image → 60fps 2.5D parallax using Nano Banana 3. Small but technically specific, it is a good example of one-model, one-effect repos that circulated as demos in the skill era.
- **`dexhunter/seedance2-skill` (~4.5k):** A skill for Seedance 2 video generation. It is a sign that skills formed around *specific video models* as those models shipped.
- **`LearnPrompt/awesome-seedance` (~2.6k):** A curated prompt/index resource for Seedance; prompt libraries were the discovery layer for video models before skills formalised them.
- **`GTAI-1/flow-mcp`:** An MCP bridge for a video-generation flow, illustrating the MCP-ification of media tools.
- **`shinyobjectz/raea` (~6.3k):** A companion/reverse-engineering media project (listed also in Sec. 24.7). It shows the `rea` family name spreading across video/3D as a brand of "agent can analyse anything".
- **`digitalsamba/agent-video-toolkit`:** A toolkit for agent-driven video work; small but representative of the "toolkit + skill" packaging pattern.
- **`PurpleDoubleD/locally-uncensored` (~9k):** A local/uncensored video/image setup; it ties the media cluster to the sovereignty/uncensored subculture (Sec. 24.7).
- **`kajisho5/ffmpeg-skill` (~17k):** A skill that teaches agents ffmpeg, the unglamorous workhorse under almost every clip/dub/subtitle pipeline. Its popularity shows the demand for reliable low-level media operations.

**What the 62–76 cohort shows.** Media production in 2026 split into a **code-rendering track** (HyperFrames, Remotion, lemo-opuscar, video-shotcraft, ffmpeg-skill), an **agentic factory track** (OpenMontage, MoneyPrinterTurbo, autoclip, hypit, Pixelle-Video) and a **voice/translation track** (VoiceStudio, GPT-SoVITS, fish-speech, Chatterbox, F5-TTS, whisper.cpp, Luna-Translator). The code-rendering track is the more novel one: agents are good at HTML/React/ffmpeg, output is deterministic and reviewable, and "no video model" is a feature. The factory track is older but scaled; the voice track moved local, multilingual and real-time. Tying it together are **skills and MCP**: almost every new media capability arrived as an agent-callable recipe, not just a library. Caveats cluster around synthetic-content policy, consent and copyright — the same issues the rest of the document tracks in Sec. 10 and Sec. 12.

### 24.7 Visual, 3D, games, learning and edge experiments (77–90)

This is the "what people built with AI" grab bag: the local creative stack (ComfyUI), the code-to-video renderer underneath media agents (Remotion), deepfakes and math animation, the learning canon (LLMs-from-scratch, minimind, hello-agents, DeepTutor), 3D/game tooling for agents (sculta, opengame, Toonflow) and two hardware stunts (llm.asm, magnitude, all-uncensored-ai). The common thread is **access**: lowering the cost of producing or learning something that used to need a studio, a lab or a cluster.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 77 | `Comfy-Org/ComfyUI` | ~148k | Node-graph workbench for diffusion image/video/audio generation; the default local creative stack. |
| 78 | `remotion-dev/remotion` | ~76k | Make videos programmatically with React; the rendering layer under many agent video skills. |
| 79 | `hacksider/Deep-Live-Cam` | ~99k | Real-time face swap and one-click video deepfake from a single image, local. |
| 80 | `3b1b/manim` | ~97k | 3Blue1Brown's math animation engine; used by agents and educators to make explainers in code. |
| 81 | `rasbt/LLMs-from-scratch` | ~110k | Build a ChatGPT-like LLM in PyTorch step by step; the standard textbook repo. |
| 82 | `jingyaogong/minimind` | ~77k | Train a 64M-parameter LLM from scratch in about two hours. |
| 83 | `datawhalechina/hello-agents` | ~90k | Chinese "build agents from zero" course; +1.1k stars in a week. |
| 84 | `HKUDS/DeepTutor` | ~67k | Lifelong personalized AI tutor with persistent memory. |
| 85 | `wrong-nebula/sculta` | ~28k | 1.2 MB pure-Rust 3D modelling engine for AI agents, an alternative to headless Blender (B-rep, CLI, MCP); +14k stars in 10 days. |
| 86 | `nexu-io/opengame` | ~7k | "Super Game Agent": use Claude Code, Codex, DeepSeek and 20+ agents to build and publish Unity/Unreal games and mini-games. |
| 87 | `HBAI-Ltd/Toonflow-app` | ~24k | Open-source AI short-drama/motion-comic canvas with agents, storyboarding and image/video generation. |
| 88 | `alesha-pro/llm.asm` | ~8k | Pure x86-64 NASM/SASS bare-metal UEFI AI OS running Qwen4-35B-A3B on one RTX 3090 (150 tok/s, 64K ctx, 22 GB VRAM). |
| 89 | `magnitudedev/magnitude` | ~21k | Inference engine that spreads model layers across GPU, RAM and SSD so big models run on ordinary Macs/PCs; Rust. |
| 90 | `51bodila/all-uncensored-ai` | ~6.6k | One command checks your device, picks the best-ranked uncensored model and installs/tunes it in Ollama, offline. |

**77. `Comfy-Org/ComfyUI` — ~148k stars.**

- **What it does:** Node-graph workbench for diffusion image/video/audio generation; the default local creative stack.
- **How it works:** A graph of nodes (models, samplers, conditioning, upscalers, video/audio modules) runs locally on the user's GPU, with workflows saveable/shareable as JSON.
- **Why it spread:** It is the power-user's alternative to one-click generators: composable, local, community workflows, and it kept absorbing new image/video/audio models as they shipped.
- **Notable:** Many generative-media tutorials and agent video pipelines assume ComfyUI as the backend; its node graphs are a de facto config format.
- **Caveat:** Steep learning curve, GPU requirements and workflow/version breakage; community workflows can hide unsafe nodes or license-mixed models.

**78. `remotion-dev/remotion` — ~76k stars.**

- **What it does:** Make videos programmatically with React; the rendering layer under many agent video skills.
- **How it works:** React components describe frames over time; Remotion renders them deterministically to MP4 via headless browser/ffmpeg, with props/parameters for reuse.
- **Why it spread:** It predates the agent wave, but agents are good at React, so the "prompt → component → MP4" loop made Remotion the substrate for video-skills (video-shotcraft, HyperFrames-adjacent workflows).
- **Notable:** Its steady, cumulative stars understate its 2026 importance: it is a dependency of the year's code-to-video trend.
- **Caveat:** Code-rendered video is motion-graphics/2D-leaning, not photoreal; rendering is CPU/GPU heavy, and video is not a first-class web artefact despite React's familiarity.

**79. `hacksider/Deep-Live-Cam` — ~99k stars.**

- **What it does:** Real-time face swap and one-click video deepfake from a single image, local.
- **How it works:** Uses face detection/landmark + generative face-swap models to replace a face in a live camera feed or video with one reference image, running locally.
- **Why it spread:** It is the most accessible one-image deepfake tool, and the "real-time webcam" demo is inherently viral; privacy/local execution avoids hosted-service limits.
- **Notable:** It sits at the center of the deepfake-consent and provenance debate (Sec. 9, Sec. 10.6) and is a recurring example in "open models are dual-use" discussions.
- **Caveat:** Non-consensual use is harmful and illegal in many jurisdictions; local tools evade platform moderation and detection is imperfect. Star count reflects curiosity as much as use.

**80. `3b1b/manim` — ~97k stars.**

- **What it does:** 3Blue1Brown's math animation engine; used by agents and educators to make explainers in code.
- **How it works:** Python code defines mathematical objects and animations; manim renders them into polished videos, with a domain-specific API for transformations, graphs and LaTeX.
- **Why it spread:** It is the gold standard for math explainers, and agents can generate manim code; the 2026 rise of "AI makes a video explaining X" turned a beloved educator tool into an agent target.
- **Notable:** It shows the code-to-video trend reaching education (with DeepTutor, hello-agents), not just marketing.
- **Caveat:** Manim code is finicky and rendering is slow; agent-generated scenes often need a human to fix layout/math. Production quality is a craft, not automatic.

**81. `rasbt/LLMs-from-scratch` — ~110k stars.**

- **What it does:** Build a ChatGPT-like LLM in PyTorch step by step; the standard textbook repo.
- **How it works:** Companion code to a book/course: tokenization, attention, training loop, fine-tuning and evaluation built incrementally, with clear runnable notebooks.
- **Why it spread:** It is the canonical on-ramp for understanding transformers, and each new wave of practitioners rediscovers it; in 2026 it anchored the "learn how models work" cluster with minimind.
- **Notable:** Its ~110k stars make it the largest learning repo in the section; it is also a load-bearing reference for the training material in Sec. 7.
- **Caveat:** Educational clarity is prioritised over scale/performance; the toy model is not competitive, and the ecosystem's actual stack (vLLM, Transformers) differs in production.

**82. `jingyaogong/minimind` — ~77k stars.**

- **What it does:** Train a 64M-parameter LLM from scratch in about two hours.
- **How it works:** A compact training pipeline (data prep, small transformer, optimizer/schedule) designed to fit on consumer hardware and finish quickly, with checkpoints and scripts.
- **Why it spread:** "Build a working LLM in two hours" is a perfect hacker demo, especially in the Chinese-language ecosystem; it makes the training stack tangible for individuals.
- **Notable:** It demystifies pretraining at a time when frontier training was locked in labs (Sec. 7.1), and it pairs with LLMs-from-scratch as theory/practice.
- **Caveat:** 64M params is a toy compared with production models; "two hours" depends on hardware, and training-data/licensing details matter. It teaches mechanics, not frontier capability.

**83. `datawhalechina/hello-agents` — ~90k stars.**

- **What it does:** A Chinese "build agents from zero" course; **+1.1k stars in a week**.
- **How it works:** A structured curriculum/tutorial repo (in Chinese) walking learners through agent concepts, tool use, memory and multi-agent patterns with code examples.
- **Why it spread:** Chinese-language agent education was underserved and Datawhale's course format has a large following; the weekly star spike shows a community/social distribution pattern (WeChat, Bilibili, Zhihu) rather than GitHub trending alone.
- **Notable:** Its ~90k stars rival many frameworks, showing that *learning material* is a major 2026 GitHub category (with LLMs-from-scratch, minimind, DeepTutor, every-embodied).
- **Caveat:** Course content dates quickly as frameworks change; examples may not reflect 2026 harness best practices, and star count measures course popularity, not completion.

**84. `HKUDS/DeepTutor` — ~67k stars.**

- **What it does:** A lifelong personalized AI tutor with persistent memory.
- **How it works:** It combines tutoring workflows with memory of a learner's progress/preferences so explanations and plans adapt over time; built in the HKU Data Science lab's ecosystem (also LightRAG).
- **Why it spread:** Personalised education is an easy-to-understand agent application, and "persistent memory" connected it to the year's memory boom; it is one of the few large repos aimed at end users rather than developers.
- **Notable:** It is a concrete example of "lifelong" memory outside coding agents (contrast claude-mem/mem0), and part of the Hong Kong University lab's visible 2026 open-source output.
- **Caveat:** Tutoring quality depends on the underlying model and subject; persistent learner memory raises privacy/guardian-consent issues, and pedagogical efficacy is not established by stars or demos.

**85. `wrong-nebula/sculta` — ~28k stars.**

- **What it does:** A **1.2 MB pure-Rust 3D modelling engine** for AI agents — an alternative to headless Blender (B-rep, CLI, MCP); **+14k stars in 10 days**.
- **How it works:** It provides boundary-representation (B-rep) solid modelling through a CLI and MCP so an agent can create/edit precise 3D geometry without driving Blender's UI; the tiny binary is the design boast.
- **Why it spread:** The 14k-in-10-days burst is a classic late-2026 "overnight" story: a sharp claim (1.2MB, pure Rust, agent-native, B-rep) aimed at a real gap — Blender is powerful but awkward for programmatic CAD.
- **Notable:** It shows agents moving into CAD/engineering-adjacent work, and MCP becoming the interface for specialist tools (Sec. 8.2).
- **Caveat:** B-rep modelling is complex; a small engine's feature/robustness coverage versus Blender/OpenCASCADE is unproven, and the star spike reflects a demo/claim more than production geometry workloads.

**86. `nexu-io/opengame` — ~7k stars.**

- **What it does:** "Super Game Agent": use Claude Code, Codex, DeepSeek and 20+ agents to build and publish Unity/Unreal games and mini-games.
- **How it works:** An agent orchestration setup for game development: it coordinates multiple coding agents around engine workflows, assets and publishing tasks.
- **Why it spread:** Game creation is an aspirational demo, and the "20+ agents" framing rode the multi-agent wave; its low star count reflects a niche/early stage.
- **Notable:** It is one of the few entries targeting full game engines (Unity/Unreal) rather than web/mini-games, and shows agent tooling reaching into content creation beyond video.
- **Caveat:** Engine scripts/APIs are complex and licensing-heavy; "publish" may involve store rules and asset rights. Star count is small and the claim is broad.

**87. `HBAI-Ltd/Toonflow-app` — ~24k stars.**

- **What it does:** Open-source AI short-drama/motion-comic canvas with agents, storyboarding and image/video generation.
- **How it works:** A canvas/studio that combines storyboard planning, character/scene generation and video assembly with agent assistance, targeting the vertical short-drama format popular in Chinese markets.
- **Why it spread:** Short dramas are a large 2026 content category, and an open canvas pointed at that workflow found an audience; it sits between the video-factory and creative-suite categories.
- **Notable:** It shows media agents specializing by *format* (vertical drama, motion comics) rather than by model.
- **Caveat:** Output quality and consistency across shots remain hard; generated assets' licensing and character consistency are unresolved, and format-specific tools date quickly.

**88. `alesha-pro/llm.asm` — ~8k stars.**

- **What it does:** Pure x86-64 NASM/SASS bare-metal UEFI AI OS running **Qwen4-35B-A3B on one RTX 3090** (150 tok/s, 64K ctx, 22 GB VRAM).
- **How it works:** It implements model inference on bare metal/UEFI in assembly, bypassing a conventional OS stack to minimise overhead and control memory; the 22GB fit comes from the 35B-A3B MoE's active-parameter/quantization profile.
- **Why it spread:** It is the purest "hacker stunt" of 2026: assembly, bare metal, a 35B MoE on one consumer GPU, with precise numbers. The audacity is the point.
- **Notable:** It is a performance art piece about how far local inference can be pushed; it is also a reminder that MoE active-parameter counts (A3B) make big models cheap at inference.
- **Caveat:** Numbers are author-reported and task-specific; a bare-metal single-model OS is not a general workflow, and maintenance/security are minimal by design. "Runs on a 3090" is a demo, not a product.

**89. `magnitudedev/magnitude` — ~21k stars.**

- **What it does:** An inference engine that spreads model layers across **GPU, RAM and SSD** so big models run on ordinary Macs/PCs; Rust.
- **How it works:** Layer/weight streaming and offload: hot layers stay in VRAM, others in system RAM or SSD, trading speed for the ability to run models larger than the GPU's memory. Rust gives native performance and portability.
- **Why it spread:** It attacks the "big model, small machine" wall that keeps many users out of local frontier models; the SSD-offload trick is a concrete, demoable capability.
- **Notable:** It belongs to the local/edge inference trend (Sec. 11.6, 17) and complements llama.cpp/Ollama rather than replacing them.
- **Caveat:** SSD offload is slow; "runs" does not mean "usable at interactive speed," and throughput depends heavily on storage/RAM. Hardware support and model coverage are early.

**90. `51bodila/all-uncensored-ai` — ~6.6k stars.**

- **What it does:** One command checks your device, picks the best-ranked uncensored model and installs/tunes it in Ollama, offline.
- **How it works:** A small installer/orchestrator: detect hardware, choose from a ranked list of uncensored/abliterated models, pull/quantize/configure in Ollama, all offline.
- **Why it spread:** It removes the friction from the sovereignty/uncensored workflow: one command, offline, best-fit model. The "ranked" list makes it feel curated.
- **Notable:** It is the 2026 packaging of the local/uncensored subculture described in 24.10 and Sec. 22; it pairs with Open-Generative-AI and locally-uncensored.
- **Caveat:** "Uncensored" models can produce harmful content and may have degraded safety/instruction-following; ranking is not a quality/safety evaluation, and offline install does not make model use lawful everywhere.

**Also.** `arjun988/blender-skills` (~8k), `Misakago/langcore-live2d-studio` (~3.5k), `DeadInternetStudios/100x-engineer-skill` (~7.4k), `vercel-labs/skills` (~44k, the `npx skills` installer for agent skills), `heydamir/unslop` (~30k, anti-AI-slop UI taste pack), `shinyobjectz/raea` (~6.3k).

- **`arjun988/blender-skills` (~8k):** Skills for driving Blender through an agent. It contrasts with sculta: use the established 3D suite rather than a new engine, with the agent handling scripting/UI.
- **`Misakago/langcore-live2d-studio` (~3.5k):** A Live2D/character-animation studio. Niche, but it shows agents reaching into VTuber/2D character workflows.
- **`DeadInternetStudios/100x-engineer-skill` (~7.4k):** An "engineer 100x" persona skill; part of the persona/principle-skills genre, with a name designed for the timeline.
- **`vercel-labs/skills` (~44k):** The `npx skills` installer for agent skills. It is infrastructure for the skill economy — a package-manager moment for instruction packs — and its star count rivals many skill repos, echoing the awesome-list pattern.
- **`heydamir/unslop` (~30k):** Anti-AI-slop UI taste pack, also listed in Sec. 24.2. Its double placement shows design taste as the bridge between skills and visual work.
- **`shinyobjectz/raea` (~6.3k):** Another `rea`-family media/reverse-engineering project, also in Sec. 24.6. The family name became a small brand across video and 3D.

**What the 77–90 cohort shows.** Three clusters: **local creative** (ComfyUI, Remotion, manim, sculta, blender-skills), **learning** (LLMs-from-scratch, minimind, hello-agents, DeepTutor) and **edge/hardware stunts** (llm.asm, magnitude, all-uncensored-ai). The learning repos are as large as the tool repos, which says a lot about what people starred: the desire to *understand and reproduce* the stack is a first-class 2026 motivation, not a footnote. The edge stunts (assembly, SSD-offload, one-command uncensored) are the year's hacker-idol genre, and they recur in 24.10's final analysis. Caveat: many of these are demos with author-reported numbers; "runs on a 3090" or "trains in 2 hours" is a proof of concept, not a benchmark.

### 24.8 Robotics, embodied AI and vision (91–97)

Robotics was the section's quietest star category and its most strategically important. None of these repos has the 100k+ stars of a skill pack, because the audience is researchers and robot builders, not the general agent crowd. But the stack they assemble — open datasets and policies (LeRobot, π0, GR00T), physics/simulation (MuJoCo, Genesis, IsaacLab), perception (SAM 3) and hardware (openarm) — is what the 2026 "physical AI" narrative runs on. Stars here measure a much smaller, more technical community; influence is better read through the ecosystem's use of these tools than through raw totals.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 91 | `huggingface/lerobot` | ~29k | Open robotics platform: datasets, policies and hardware integration for robot learning. |
| 92 | `google-deepmind/mujoco` | ~19k | The de-facto physics simulator for robot learning and humanoid control. |
| 93 | `Genesis-Embodied-AI/Genesis` | ~30k | Open generative physics/world engine for embodied AI, robotics and simulation. |
| 94 | `facebookresearch/sam3` | — | SAM 3: segment anything with concepts, image and video; one of the most-downloaded vision models of 2026 (also on HF, Sec. 22). |
| 95 | `Physical-Intelligence/openpi` | ~15k | Open pi-zero (π0) vision-language-action flow model for general robot control. |
| 96 | `isaac-sim/IsaacLab` | ~8k | NVIDIA's unified GPU-accelerated robot learning framework (RL, VLA, humanoids). |
| 97 | `NVlabs/GR00T` | ~8k | NVIDIA's humanoid VLA series; N1.7 (Jul 2026) added Qwen3-VL backbone and ~20k hours of EgoScale human video. |

**91. `huggingface/lerobot` — ~29k stars.**

- **What it does:** An open robotics platform: datasets, policies and hardware integration for robot learning.
- **How it works:** LeRobot provides dataset formats/loaders, policy implementations (imitation/RL) and hardware adapters so a robot arm's demonstrations can be recorded, trained on and deployed with the Hugging Face tooling ecosystem.
- **Why it spread:** It brings the "Hugging Face hub" model to robotics: shared datasets and pretrained policies instead of every lab rebuilding plumbing. The 2026 open-robot hardware wave (SO-100/openarm-style arms) needed exactly this layer.
- **Notable:** It is the dataset/ecosystem anchor of the subsection; most open VLA work references it. Its ~29k stars are the largest in robotics here.
- **Caveat:** Hardware setups vary wildly and real-robot data is expensive; policy quality depends on demonstration quality. "Open" datasets may still carry hardware-specific biases and safety issues in deployment.

**92. `google-deepmind/mujoco` — ~19k stars.**

- **What it works:** The de-facto physics simulator for robot learning and humanoid control.
- **How it works:** A fast C/C++ physics engine with contact dynamics, actuators and sensor models, used for simulation-based RL and control; it has bindings and wrappers (including Gymnasium-style environments).
- **Why it spread:** It is accurate, fast and free, and it became the standard testbed for locomotion/manipulation research. Its long history means high trust and a large downstream ecosystem.
- **Notable:** DeepMind open-sourced it in 2021 and has maintained it since; in 2026 it underpins much of the open humanoid/RL work that the "world model" wave builds on.
- **Caveat:** Simulation-to-real gap is still the central problem; MuJoCo does not include a robot or policies, and scene/asset authoring is non-trivial.

**93. `Genesis-Embodied-AI/Genesis` — ~30k stars.**

- **What it does:** An open generative physics/world engine for embodied AI, robotics and simulation.
- **How it works:** Genesis aims to combine a high-performance physics engine with generative/procedural scene and world creation, so robots can be trained in diverse simulated environments rather than hand-built ones.
- **Why it spread:** "World models for robotics" was one of 2026's biggest narratives (Sec. 8.5), and Genesis packaged simulation + generation in an open project. Its ~30k stars make it the largest in this subsection.
- **Notable:** It is the clearest repo-level expression of the world-model-for-embodiment thesis; it competes conceptually with MuJoCo/IsaacLab but adds generative environment creation.
- **Caveat:** Ambitious scope; physics accuracy, asset quality and scaling to real robots are open questions, and benchmark claims are early. Stars reflect narrative momentum as much as proven results.

**94. `facebookresearch/sam3` — no star count given.**

- **What it does:** SAM 3: segment anything with **concepts**, on images and video; one of the most-downloaded vision models of 2026 (also on Hugging Face, Sec. 22).
- **How it works:** Meta's Segment Anything line extended from promptable masks to concept-level segmentation across images and video, making it a general perception primitive for vision and embodied pipelines.
- **Why it spread:** SAM was already a default; the concept/video extension made it useful for tracking and open-vocabulary detection without training a custom model. Downloads (Sec. 22) likely exceed what GitHub stars suggest.
- **Notable:** The dash in the table is deliberate: this is a model repo whose signal is Hugging Face downloads, not stars. It is the vision layer under many robotics and media-analysis workflows.
- **Caveat:** Concept segmentation still fails on ambiguous/occluded scenes; licensing and output quality vary by domain, and "segment anything" is a capability claim that needs task-level validation.

**95. `Physical-Intelligence/openpi` — ~15k stars.**

- **What it does:** Open pi-zero (π0) vision-language-action flow model for general robot control.
- **How it works:** π0 is a VLA model that maps images + language instructions to robot actions, using a flow-matching action head; openpi releases code/checkpoints and training/inference plumbing for fine-tuning on new robot setups.
- **Why it spread:** It was one of the strongest open VLA releases, from a well-known robotics startup, and it gave researchers a credible general-purpose policy to fine-tune. The "open" release was a notable 2026 signal.
- **Notable:** It sits with GR00T as the VLA standard-bearer; the flow-matching action representation is its technical signature.
- **Caveat:** Generalist robot policies still need substantial task-specific data; sim-to-real and safety are unresolved, and "general robot control" is a research claim, not a product guarantee.

**96. `isaac-sim/IsaacLab` — ~8k stars.**

- **What it does:** NVIDIA's unified GPU-accelerated robot learning framework (RL, VLA, humanoids).
- **How it works:** Built on Isaac Sim/Omniverse, it provides massively parallel environments, sensor simulation and training pipelines for RL and imitation learning on NVIDIA GPUs.
- **Why it spread:** GPU-parallel simulation is how humanoid/RL research scales, and NVIDIA's stack is the default in labs with GPUs. It is enterprise/infrastructure software rather than a consumer tool.
- **Notable:** Its low star count (~8k) understates institutional use; it is the corporate counterpart to MuJoCo/Genesis and the training ground for many humanoid policies.
- **Caveat:** Requires NVIDIA hardware and a heavy stack; sim-to-real and licensing/cost are real constraints, and stars are a poor proxy for lab adoption.

**97. `NVlabs/GR00T` — ~8k stars.**

- **What it does:** NVIDIA's humanoid VLA series; **N1.7 (Jul 2026) added a Qwen3-VL backbone and ~20k hours of EgoScale human video**.
- **How it works:** GR00T models combine vision-language backbones with action generation for humanoid control, trained on large human-video and robot datasets; the 2026 N1.7 release swapped in Qwen3-VL and scaled human-video pretraining.
- **Why it spread:** Humanoid robots are the year's most visible embodied-AI story, and NVIDIA's open model releases give researchers a strong starting point. The EgoScale human-video data was a notable scaling claim.
- **Notable:** The Qwen3-VL backbone choice is a concrete example of Chinese open models becoming components in Western robotics stacks (Sec. 1, 6). The ~20k hours figure is vendor-reported.
- **Caveat:** Humanoid control remains hard; benchmark and demo results do not guarantee safety or generalisation, and the dataset/weights licenses and hardware requirements matter.

**Also.** `newton-physics/newton` (~6.2k, Google DeepMind/NVIDIA/Disney physics engine), `enactic/openarm` (~2.9k, fully open humanoid arm), `RLinf/RLinf` (~5.8k), `trycua/cua` (computer-use 2.0 framework), `unitreerobotics/unifolm-wla` (Unitree world-language-action model), `datawhalechina/every-embodied` (~3.9k), `TianxingChen/Embodied-AI-Guide` (~16k), `dexmal/opendm` (~2.2k).

- **`newton-physics/newton` (~6.2k):** A physics engine from Google DeepMind, NVIDIA and Disney. The Disney involvement signals interest in character/robot simulation, and the multi-company backing makes it a potential future standard.
- **`enactic/openarm` (~2.9k):** A fully open humanoid arm design (hardware + software). Open hardware is the missing piece for reproducible robot learning; small stars, large symbolic importance.
- **`RLinf/RLinf` (~5.8k):** RL infrastructure for training embodied/agent policies. It fills the "training loop" gap between simulators and policies.
- **`trycua/cua`:** A computer-use agent framework ("computer-use 2.0"). It connects robotics/embodied themes to the broader agent trend: an agent that operates a GUI is a kind of embodied control.
- **`unitreerobotics/unifolm-wla`:** Unitree's world-language-action model. Unitree is a leading humanoid vendor, and its open model release shows hardware makers shipping their own foundation policies.
- **`datawhalechina/every-embodied` (~3.9k):** A Chinese-language embodied-AI course, the robotics sibling of hello-agents; learning material again.
- **`TianxingChen/Embodied-AI-Guide` (~16k):** A comprehensive guide/survey to embodied AI. At ~16k stars it is the most-starred item in this also-list and shows strong demand for orientation material in a fast-moving field.
- **`dexmal/opendm` (~2.2k):** An open data/model project for embodied manipulation; another piece of the open robot-learning stack.

**What the 91–97 cohort shows.** Robotics is not yet a star-count phenomenon; it is an ecosystem-building phase. The pieces are standardizing: data (LeRobot, EgoScale), simulation (MuJoCo, Genesis, IsaacLab, Newton), policies (π0, GR00T, unifolm-wla), perception (SAM 3) and hardware (openarm). The 2026 signal is the *arrival of open VLA models and open hardware* rather than a viral repo. Cross-reference Sec. 8.5 and Sec. 11 for the physical-AI/world-model and compute context. The caveat is uniform: demos and vendor-reported hours/benchmarks are not reliability, and sim-to-real remains the field's hard problem.

### 24.9 Security and adversarial agents (98–100)

Security was the year's most ethically ambiguous category. The same agent capabilities that make code review and QA useful also make exploitation, scanning and social engineering cheaper. In 2026 the tooling moved from standalone scanners into **agent skills and MCP tools**, and the star counts of the three repos below show offensive/security automation commanding mainstream attention — far more than the defensive-only tools that preceded them. The document's separate safety sections (Sec. 9, Sec. 10) cover incidents, policy and legal context; this subsection covers the repositories themselves.

| # | Repository | ~Stars | What it is / why it exploded |
|---|------------|--------|-------------------------------|
| 98 | `BitterSecurity/Decepticon` | ~17k | Autonomous hacking/red-team agent; +1,685 stars in a day while topping GitHub's LLM trending list. |
| 99 | `BaaRai/ARTEX` | ~43k | Self-hosted, model-agnostic autonomous penetration-testing system with evidence-backed findings; ~+39k stars in a month. |
| 100 | `cloudflare/security-audit-skill` | ~88k | Coding-agent skill that runs six-phase security audits and emits schema-validated findings. |

**98. `BitterSecurity/Decepticon` — ~17k stars.**

- **What it does:** An autonomous hacking/red-team agent; **+1,685 stars in a day** while topping GitHub's LLM trending list.
- **How it works:** It orchestrates reconnaissance, scanning and exploitation steps under an agent loop, aiming to automate red-team workflows that normally require a human pentester moving between tools. The name evokes the Decepticon "attack" persona.
- **Why it spread:** The daily star spike and trending-list top are the signature of a demo that hit at the right moment. Offensive security automation is inherently newsworthy, and an "autonomous hacker" framing travels.
- **Notable:** Its inclusion is a marker of how fast offensive agent tooling mainstreamed in 2026 (Sec. 9.1, 9.5); it is framed as red-team/research but has obvious misuse potential.
- **Caveat:** Running autonomous exploitation is illegal without authorization and can cause real damage; logs/evidence and scope controls are essential. The repo's safety guardrails, if any, were not audited, and the star spike may be curiosity.

**99. `BaaRai/ARTEX` — ~43k stars.**

- **What it does:** A self-hosted, model-agnostic autonomous penetration-testing system with evidence-backed findings; **~+39k stars in a month**.
- **How it works:** It runs a multi-step pentest workflow (discovery, scanning, validation, reporting), is model-agnostic so it can use local or hosted models, and ties each finding to evidence so results are reviewable rather than hallucinated claims.
- **Why it spread:** "Evidence-backed" addressed the main objection to AI security tools (false positives), self-hosting appealed to consultancies/labs, and the ~39k-in-a-month velocity made it one of the year's strongest late surges.
- **Notable:** It is the most-starred offensive tool here (~43k) and signals a market for autonomous pentest platforms, not just demos. Model-agnostic + self-hosted mirrors the sovereignty pattern elsewhere.
- **Caveat:** "Evidence-backed" is a design claim; validation quality and scoping are still the operator's responsibility. Autonomous pentesting raises authorization, liability and disclosure issues, and model choice can change reliability dramatically.

**100. `cloudflare/security-audit-skill` — ~88k stars.**

- **What it does:** A coding-agent skill that runs six-phase security audits and emits schema-validated findings.
- **How it works:** It guides an agent through six audit phases (from scoping/recon through review to structured reporting) and constrains output to a schema so findings are machine-readable and consistent, suitable for pipelines and triage.
- **Why it spread:** Cloudflare's brand plus a concrete deliverable format gave it credibility with both security teams and agent users; it is a *defensive* skill, which made it safer to recommend than offensive agents. At ~88k stars it is the largest repo in this subsection.
- **Notable:** The schema-validated output is the key idea: it turns an open-ended "audit my code" prompt into a repeatable, testable pipeline. It is the most "enterprise-ready" of the three and the clearest example of security work moving into agent skills.
- **Caveat:** An agent audit finds what its prompts/patterns know about; it is not a substitute for human review or dynamic testing. A schema guarantees format, not correctness, and false negatives are the dangerous failure mode.

**Also.** `0x4m4/hexstrike-ai` and other pentest MCP servers trended on occasions; security work moved from standalone scanners into agent skills and MCP tools.

- **`0x4m4/hexstrike-ai`:** A pentest/security MCP server that exposes offensive tooling to agents. Its periodic trending shows the MCP pattern being applied to security: wrap existing tools, let an agent orchestrate them.
- **Other pentest MCP servers:** A loose, fast-moving set of wrappers around reconnaissance/scanner tools. They are hard to enumerate (many are small and short-lived) but their existence is the story: agents were given direct access to security toolchains.
- **The shift:** Compare the three main entries (agent apps/skills) with the earlier generation of standalone scanners. The 2026 pattern is orchestration: the agent decides what to run, in what order, and writes up the result — with the same prompt-injection, authorization and evidence problems the rest of the document raises.

**What the 98–100 cohort shows.** Security automation followed the agent curve, and the split is instructive: the two offensive entries feature dramatic velocity spikes and "autonomous hacker" branding, while the largest repo (Cloudflare's) is a defensive, schema-driven audit skill. The public star signal rewards the offensive demos more than the defensive plumbing, which is a caution for how "exploded" should be read here. Security is also where the skill/MCP pattern is most consequential: an instruction file can invoke scanners and exploit tools, and a connector can hand an agent credentials far beyond what a chat assistant ever had. The defensive value is real (audits, QA, evidence trails), but the same primitives lower the cost of attack. Sec. 9 and 10 cover the incident and regulatory response; this subsection's caveat is that stars measure fascination with capability, not responsible deployment.

### 24.10 What the list says about how people used AI in 2026

- **Skills became the unit of distribution.** Several of the year's
  biggest repos are just Markdown instructions; the "product" is how an
  agent should think (less code, more taste, verify, don't over-engineer).
- **The harness is the battleground.** Claude Code, Codex, Gemini CLI and
  OpenCode spawned a meta-layer of orchestrators (Orca, t3code, cc-switch,
  Paperclip, OpenBot), remote/mobile control (dsh-Go, t3code), and
  "anti-framework" experiments like FreeHand.
- **Context and memory are the real scarce resource.** The boom in
  claude-mem, Hindsight, mem0, Graphify, Headroom, caveman, PageIndex and
  LEANN shows people treating token budget, session memory and codebase
  understanding as the top agent problems.
- **Video became a code compilation target.** HTML/React to MP4
  (HyperFrames, Remotion, video-shotcraft, lemo-opuscar), agentic
  clipping (autoclip, MoneyPrinterTurbo, OpenMontage) and reverse
  engineering of videos (rea-video) replaced "one prompt, one clip".
- **Voice went local and multilingual.** VoiceStudio (646 languages),
  GPT-SoVITS, F5-TTS, Chatterbox, Fish Speech and Luna-Translator show
  voice cloning, dubbing and simultaneous interpretation moving onto
  users' own machines.
- **Local / uncensored AI is a persistent subculture.** all-uncensored-ai,
  locally-uncensored, Open-Generative-AI and the HF abliterated models
  (Sec. 22) keep outranking "approved" tooling in raw attention.
- **People used agents to reverse engineer, hack and audit.** rea,
  rea-video, Decepticon, ARTEX and Cloudflare's audit skill are all
  symbolically "defensive" or "research" tools, but they show offensive
  security automation is mainstreaming fast (see Sec. 9/10).
- **Robotics is where the next wave is forming.** LeRobot, MuJoCo,
  Genesis, π0, GR00T, SAM 3 and world-action models are building the
  data/simulation/eval stack for embodied AI rather than chasing Star
  counts alone.
- **Learning and stunts travel fastest among individuals.** "Train a
  model in 2 hours", "build an LLM from scratch", "run a model bare
  metal on a 3090" and "reverse engineer anything" are the pure
  hacker-idols of 2026.
- **Stardom ≠ adoption.** Many top-starred repos are tiny instruction
  packs or demos created days before the snapshot; treat the table as a
  list of what captured attention in 2026, not a list of what is
  production-ready.

**Reading the ten themes together.** The ten bullets above are the summary; the rest of this subsection argues for them, adds the evidence and counter-evidence, and draws out what they imply for 2027. The central claim is that 2026 was the year the **agent stack differentiated into layers** — model, harness, skills, context/memory, tools/MCP, media pipelines, and now orchestration and security — and that star attention moved *down* that stack toward the layers that were new, cheap to package and legible to a single user. Frontier models remained the subject of Sec. 1; GitHub stars measured what people did with them.

**Theme 1 — Skills became the unit of distribution.**

- **The evidence.** The top of the star list is instruction packs: `rea` (~500k), `mattpocock/skills` (~348k), `superpowers` (~338k), `ECC` (~323k), the Karpathy `CLAUDE.md` (~241k), `ponytail` (~214k), Anthropic's official skills (~208k). A Markdown file can outrank an inference engine, and did.
- **Why this happened.** Skills had near-zero distribution cost: one folder, a README, sometimes a demo video. They targeted the *behaviour* problems users felt immediately (agents over-edit, produce ugly UI, forget context, sound generic) and could be explained in one sentence. The format was standardized by `anthropics/skills`, so a skill written for one harness could be copied into another.
- **The sub-genres.** Persona/principle files (Karpathy, ponytail, caveman) compete on identity; method packs (superpowers, ECC, addyosmani, gstack) sell a process; capability packs (rea, Graphify, claude-mem, last30days) wrap tools; design packs (taste, impeccable, unslop, ui-ux-pro-max) sell taste. Each has a different retention story: method packs are used repeatedly, persona files are tried once, capability packs live or die on whether the underlying tools work.
- **The economics.** A skill is closer to a blog post than to software: no build, no install, trivial forking. That explains both the explosion and the fragility — there is no moat, so a pack is copied, recombined and abandoned quickly. The `npx skills` installer (~44k) and `awesome-claude-skills` (~81k) are the package manager and the directory for this economy; their own stars are a meta-signal.
- **The counterpoint.** Stars overstate use. A one-file skill can collect 300k stars from people who never load it, and many top packs are tied to a single harness or model version. The durable ones are likely those with scripts/tools behind them (Graphify, claude-mem, rea, gstack) or a maintained process (superpowers); pure persona packs are the most likely to evaporate.
- **What it predicts.** Skill registries, versioning, signing and provenance become normal; "skill supply chain security" becomes a topic (a skill can run scripts). Platforms will compete on the skill format, and vendors will try to own the registry the way app stores were owned. Expect consolidation around a few directories and a security backlash after the first widely reported malicious skill.

**Theme 2 — The harness is the battleground.**

- **The evidence.** Coding agents were 40% of stars among top AI repos in October (Octoverse/Opencode listing); the harness cohort spans proprietary CLIs (Claude Code, Codex, Gemini CLI), open harnesses (Opencode, DeepSeek Harness), orchestrators (Orca, t3code, cc-switch, Paperclip, OpenBot), mobile clients (dsh-Go, t3code), and anti-frameworks (FreeHand).
- **Why the harness mattered.** The model is rented; the harness is the product surface that holds tools, memory, permissions and workflow. It determines which skills work, how context is managed and what a user can audit. 2026's biggest lock-in risk was not the model API but the agent's local state and integrations.
- **The fragmentation.** Instead of one harness winning, the year produced a meta-layer: switchers, fleets and remote control. That is usually a sign a category is early and valuable. cc-switch being #1 in community contributor growth and Orca adding 60k stars in a month are both symptoms of users juggling multiple harnesses.
- **The anti-framework argument.** FreeHand's one-bash-tool, 200-word prompt and cost meter is the "bitter lesson" position: as models improve, hand-built scaffolds become liabilities. It has only ~12k stars, far fewer than ECC's 323k, which suggests the market preferred capability bundles over minimalism — for now. If model improvements absorb the scaffolding, the FreeHand thesis becomes more attractive.
- **The counterpoint.** Harness stars are partly vendor-brand stars; Claude Code's repo is proprietary, Codex's too, and contributor growth around a closed product is community activity, not open development. Open harnesses (Opencode, DSH) have the auditability advantage but trail vendor CLIs on tight model integration. The meta-layer may be transient: if harnesses become commoditized, the orchestrators lose pricing power.
- **What it predicts.** Harness interoperability (MCP, skill formats) deepens; a few open harnesses become the "Linux" of the category; mobile/remote control normalizes; and security review of agent permissions becomes a procurement requirement. The "anti-framework" idea will keep returning whenever a model generation makes scaffolding look redundant.

**Theme 3 — Context and memory are the real scarce resource.**

- **The evidence.** Memory/capture (claude-mem ~123k, mem0 ~70k, Hindsight ~73k, LEANN ~14k, codebase-memory-mcp ~50k), structure (Graphify ~161k, PageIndex ~41k, OpenViking ~42k), compression (Headroom ~82k, caveman ~127k, context-mode ~42k) and document plumbing (RAGFlow, anything-llm, PaddleOCR, Firecrawl). Hindsight alone took 44% of new stars in the RAG/memory cohort in late 2026.
- **Why context became the bottleneck.** Agents spend most of their tokens on tool output, files and history; long sessions degrade; every new skill and MCP server adds more context to manage. Once models were "good enough", the marginal gain came from giving them the right context cheaply and remembering the right things.
- **The two schools.** Embedding-first RAG (RAGFlow, mem0, Firecrawl pipelines) versus structured/agentic retrieval (Graphify's AST graph, PageIndex's reasoning navigation, OpenViking's folders, LEANN's on-device compression). The 2026 star counts show both growing; the argument is not settled, and the likely outcome is hybrid: structure where it exists, embeddings where it does not.
- **The memory lifecycle.** Capture (claude-mem) → extraction (mem0) → learning/prioritization (Hindsight) → structure (Graphify/OpenViking) → compression (Headroom/caveman) → storage efficiency (LEANN). The category matured from "add a vector DB" to a set of distinct problems, which is why so many separate repos could each get huge attention.
- **The counterpoint.** Memory is a liability as well as an asset: stale facts, leaked secrets, reinforced errors, privacy regulation. None of the top repos ships a full retention/review policy in its pitch. And "token savings" claims (60–95% on JSON, 97% storage) are vendor-reported and content-dependent; savings that cause retries or wrong answers are negative value.
- **What it predicts.** Memory becomes a feature of harnesses/platforms rather than a standalone category; evaluation of memory (does it improve task success?) becomes a benchmark topic; and context compression gets standardized as a model/provider feature. Expect a privacy incident or regulation-driven audit to hit agent memory in 2027.

**Theme 4 — Video became a code compilation target.**

- **The evidence.** HyperFrames (~105k), Remotion (~76k), lemo-opuscar (~30k), video-shotcraft (~27k), ffmpeg-skill (~17k) on the code-rendering side; MoneyPrinterTurbo (~147k), OpenMontage (~89k), autoclip (~24k), Pixelle-Video (~30k), hypit (~33k) on the agentic-factory side; rea-video (~19k) on reverse engineering.
- **Why code won a slice of the market.** Deterministic rendering, reviewable diffs, cheap iteration, no per-second model cost, and agents are excellent at HTML/CSS/React/ffmpeg. For product promos, explainers, motion graphics, subtitles and shorts, "video as code" is often better than a generative video model; for photoreal footage it is not.
- **The pipeline pattern.** The factory repos chain LLM script → footage/visuals → TTS → subtitles → assembly. Their weakness is that any weak stage (stock footage, generic TTS) makes the whole video look cheap, which is why the "code + taste" track gained relative status in 2026.
- **The skills-over-models pattern.** lemo-opuscar's "99 styles, no video model" and video-shotcraft's recipe catalogue are IP in prompts/components, not weights. This is the media version of Theme 1 and it is why video skills could appear overnight.
- **The counterpoint.** Generative video models also advanced in 2026 (Sec. 12); the code track is not a replacement for them. Many of these repos produce formulaic content, and platforms are tightening rules on synthetic/low-effort uploads (Sec. 10). Copyright and likeness issues for cloned styles, voices and faces are unresolved.
- **What it predicts.** A convergence: agents will call generative video models for shots and code renderers for text/graphics/layout, with a plan format (VIDEO.md-style) in between. Media tooling will increasingly be evaluated like code (reproducibility, version control), and "shot lists as code" may become a standard artefact.

**Theme 5 — Voice went local and multilingual.**

- **The evidence.** VoiceStudio (~129k, 646 languages), GPT-SoVITS (~65k), whisper.cpp (~56k), fish-speech (~34k), Chatterbox (~28k, MIT), F5-TTS (~16k), Luna-Translator (~8.4k), plus HF derivatives. The spread is from cloning/dubbing (batch) toward real-time speech-to-speech.
- **Why local and multilingual.** Open TTS/ASR models (and permissive licenses like Chatterbox's MIT) made self-hosting feasible; hardware got fast enough; and users wanted control over voice data and cost. Multilingual coverage became a competitive axis because English-only tools excluded most of the world.
- **The shift to interaction.** Dubbing was 2023–2025's use case; 2026's Luna-Translator and fish-speech's realtime variant point to live conversation, which changes latency requirements and pushes inference/retrieval closer together (hence usemoss/moss).
- **The counterpoint.** Voice is the most sensitive modality for consent, fraud and impersonation. Local tools do not solve that; they make it easier. Quality claims (646 languages, zero-shot cloning) are coverage claims, not uniform quality, and real-time interpreting still struggles with accents, crosstalk and domain terms.
- **What it predicts.** Voice agents become a standard interface in 2027 (customer service, dubbing, accessibility), with provenance/watermarking and consent controls becoming table stakes. Expect regulation and platform policy to focus on voice cloning more sharply than on video, because the fraud vector is immediate.

**Theme 6 — Local / uncensored AI is a persistent subculture.**

- **The evidence.** all-uncensored-ai (~6.6k), locally-uncensored (~9k), Open-Generative-AI (~38k, Jan–Mar cohort), ComfyUI (~148k), Ollama (~190k), and the abliterated/uncensored models on Hugging Face (Sec. 22). The subculture is small per repo but persistent and recurring across categories.
- **Why it persists.** Three motivations overlap: privacy/sovereignty (data stays local), cost/control (no API bills or filters), and expressive freedom (uncensored models, unrestricted media). The first is mainstream, the second is economic, the third is cultural/political. The packaging (one command, offline, best-ranked model) is what turns a niche into a repeatable workflow.
- **The pipeline.** Ollama/llama.cpp → uncensored/quantized model → ComfyUI/VoiceStudio/Open-Generative-AI → local media. Each piece is independently useful, but together they form a self-contained stack that does not need a frontier lab's permission.
- **The counterpoint.** "Uncensored" is not a quality or safety guarantee; abliteration can degrade reasoning/instruction-following, and unrestricted media tools shift legal/ethical responsibility to the user. Local does not mean anonymous (network calls, telemetry, hosting) or lawful. Star counts are also easily inflated by curiosity and activism.
- **What it predicts.** The subculture stays as long as open weights do; if licensing tightens (Sec. 6), local tooling becomes a compliance/loophole battleground. Expect more "one command" installers and more platform/regulatory attention to local generation of prohibited content.

**Theme 7 — People used agents to reverse engineer, hack and audit.**

- **The evidence.** rea (~500k), rea-video (~19k), raea (~6.3k) on reverse engineering; Decepticon (~17k) and ARTEX (~43k) on autonomous pentesting; Cloudflare's security-audit-skill (~88k) on defensive auditing; plus pentest MCP servers. The "reverse engineer anything" repo is the single most-starred AI repo of late 2026.
- **Why it spread.** Reverse engineering is a legible, powerful promise; agents can now orchestrate the tools and write up findings. Security automation is dual-use and therefore high-attention. The evidence-backed/schema-validated framing (ARTEX, Cloudflare) is the maturation move: turn "AI hackers" into auditable workflows.
- **The defensive/offensive blur.** The top three security repos are framed as red-team/research/audit, but the same primitives (scanning, exploitation, credential access) are offensive. 2026 made this concrete at scale (Sec. 9.1, 9.5); the star data shows offensive demos attracting more velocity than defensive plumbing.
- **The counterpoint.** Autonomous pentesting has false positives, scope creep and liability; agent audits miss what they were not prompted to look for. Authorization is everything: a tool cannot tell whether you own the target. Stars here are a poor guide to safe or legal use.
- **What it predicts.** Security becomes a first-class agent vertical, with "agentic security operations" and evidence/audit trails; expect regulation and insurance requirements around authorized use, and a first major incident attributed to an autonomous offensive agent. The skills/MCP format will need signing/allowlisting to stop malicious security skills.

**Theme 8 — Robotics is where the next wave is forming.**

- **The evidence.** LeRobot (~29k), Genesis (~30k), MuJoCo (~19k), openpi (~15k), IsaacLab (~8k), GR00T (~8k), SAM 3 (downloads on HF), openarm (~2.9k), Newton (~6.2k), unifolm-wla, Embodied-AI-Guide (~16k). None is a star leader; together they are a stack.
- **Why the stars are low.** The audience is technical and smaller; robots are expensive; results are hardware-bound and slower to demo. Star counts lag the stage of the field. Compare the 2026 narrative (world models, humanoids) with the repo sizes: the attention is in the narrative and in the adjacent model/vision releases, not in GitHub stars for robot code.
- **The stack being built.** Data (LeRobot, EgoScale human video), simulation (MuJoCo, Genesis, IsaacLab, Newton), policies (π0, GR00T, Unitree's WLA), perception (SAM 3) and hardware (openarm). This is a "picks and shovels" phase: standardization and open releases matter more than any single repo's popularity.
- **The counterpoint.** Embodied AI has had false dawns; sim-to-real remains hard, and demos overstate generality. The most-starred robotics-adjacent repos in the list may be vision models (SAM 3) and guides, not robot policies. Also, much of the work is proprietary (Figure, Tesla, etc.), so GitHub undercounts the field.
- **What it predicts.** 2027 brings the first serious open VLA benchmark/leaderboard, more open hardware, and data-scale arguments (human video) becoming measurable. If a consumer robot or a strong open VLA lands, expect a star explosion in this category that looks more like 24.2's skill wave — the pattern is to watch for a single demo that makes the stack legible.

**Theme 9 — Learning and stunts travel fastest among individuals.**

- **The evidence.** LLMs-from-scratch (~110k), hello-agents (~90k), minimind (~77k), DeepTutor (~67k), llm.asm (~8k), magnitude (~21k), sculta (~28k, 14k in 10 days), all-uncensored-ai (~6.6k), Embodied-AI-Guide (~16k), every-embodied (~3.9k).
- **Why learning material is huge.** Every new model/harness creates a new audience that needs orientation. A clear curriculum or "build X in Y hours" repo is instantly shareable and has no maintenance burden comparable to software. In a fast-moving field, *understanding* is a product.
- **Why stunts travel.** Bare-metal assembly, SSD-offload, 1.2MB CAD engines, "train in 2 hours", "reverse engineer anything" are hacker-idols: concrete, surprising, reproducible-on-your-hardware claims. They compress a complex idea into a demo and a story. They are also often the most honest artefacts in the list — a stunt cannot hide behind enterprise marketing.
- **The counterpoint.** Learning repos date quickly and teach simplified stacks; stunts are not benchmarks (author-reported numbers, task-specific). The "two hours"/"150 tok/s" claims depend on hardware and configuration. Star counts reward clarity and audacity over robustness.
- **What it predicts.** Learning/stunt repos will keep out-starring infrastructure among individuals; expect more "build an agent/LLM in a weekend" courses and more agent-native hardware experiments. This is also the pipeline for future contributors: today's tutorial readers become tomorrow's tool builders, which is why the category matters strategically despite low production use.

**Theme 10 — Stardom ≠ adoption.**

- **The evidence.** Many top-starred repos are instruction packs or demos days/weeks old at the snapshot; others are old projects whose stars reflect history (AutoGPT ~188k, Transformers ~170k). The star counts span four orders of magnitude and mix cumulative and viral growth. The "also" lists contain repos that would rank in a quieter year.
- **The measurement problem.** Stars measure a mix of usefulness, identity, novelty, controversy and copying. There is no download/usage/retention data in this section. GitHub's own Octoverse stats (pushes, commits, agent PR share, contributor growth) are a different lens; the document uses them but they too are platform-level.
- **The signal to trust.** For infrastructure, long-run contributor activity and downstream mentions (e.g., a harness listed as supported by many skills) are better proxies. For skills, secondary evidence (discussions, forks, adoption in studio/repo workflows) matters more than the headline number. For models, Hugging Face downloads/likes (Sec. 22) are separate.
- **The counterpoint.** This is not a reason to dismiss stars: a repo that captures 300k stars has revealed a real demand or a real dream, and that is valuable information about where the ecosystem is heading. The error is only in treating the star count as a quality or adoption scorecard.
- **What it predicts.** 2027 will see more explicit "usage" signals (agent installs, runtime telemetry, registry downloads) mattering for tooling discovery. Stars will remain a cultural metric, not a procurement one; the gap between what is famous and what is deployed will remain wide.

**What the evidence does not show.**

- **It does not show revenue or production adoption.** Nothing here measures whether users paid, deployed or retained. A repo can be famous for a week and irrelevant in production.
- **It does not settle quality.** Stars were not weighted by code quality, security, license clarity or maintenance. Several top entries are proprietary or single-maintainer, and licenses were not audited.
- **It does not prove causality.** A repo's rise may reflect the author's reach, a social platform's algorithm, a cohort effect (Jan–Mar 2026), or a platform feature (Octoverse/trending inclusion) as much as the code.
- **It does not capture the closed ecosystem.** Much of the most capable agent tooling runs inside vendor products and never appears on GitHub. The list is the public, open-ish surface of a larger shift.
- **It does not reconcile the categories.** 100 rows cut across wildly different layers (skills, runtimes, models, media, robots, security). Comparisons of star counts across them are not apples-to-apples.

**Counterpoints to the "2026 was the year of the agent" reading.**

- **The bubble concern.** An enormous share of 2026's star velocity went to thin instruction files and demos, not to durable systems. If skill attention is mostly curiosity, the category may look overbuilt relative to actual use.
- **The model-dependence concern.** Many of these tools are bets on how current models behave (e.g., context-window limits, weak verification). If the next model generation internalizes memory, taste or tool use, some of the hottest repos become redundant. FreeHand's thesis is the optimistic version of this.
- **The open-vs-closed concern.** The most-used harnesses are proprietary, and the most-starred skills target them. Open tooling can be star-heavy while closed products capture the value; star rankings can therefore overstate the leverage of the open ecosystem.
- **The safety concern.** The list's fastest-growing segments include uncensored media, autonomous hacking and voice cloning. Attention here is not benign; 2026's policy and incident sections (Sec. 9, 10) are the counterweight. The GitHub star signal is, if anything, a leading indicator of where misuse will concentrate.
- **The geography concern.** The list mixes English and Chinese ecosystems; trackers may undercount either. Chinese-language projects (hello-agents, DeepTutor, GPT-SoVITS, OpenViking, dsh-Go, Toonflow, Open-Generative-AI-adjacent) are strongly represented, which is a correction to earlier years but still not a complete map.

**What this predicts for 2027 (watch list).**

1. [**Skill supply-chain security.** A malicious skill/MCP server incident will push registries toward signing, scanning and permissions; expect "skills security" or "agent supply chain" to become a named category. Watch `anthropics/skills`, `vercel-labs/skills` (the installer) and the awesome/directory repos for governance moves.](#s1)
2. [**Context/memory consolidation.** Memory will be absorbed into harnesses and model APIs, and the standalone winners will be those with an eval/quality story (Hindsight, mem0) or a structural advantage (Graphify, PageIndex). Watch for memory benchmarks and privacy audits.](#s2)
3. [**Harness interoperability and a "Linux moment".** MCP + skill formats make switching cheaper; expect the open harness (Opencode/DSH) vs vendor CLI battle to sharpen, and mobile/remote control to become standard. FreeHand-style minimalism returns if models get stronger.](#s3)
4. [**Agentic media convergence.** Generative video models + code renderers + plan formats (VIDEO.md-style) will converge; expect media agents to be evaluated on reproducibility and cost, and platforms to tighten synthetic-content rules. Watch for a breakout "video as code" standard.](#s4)
5. [**Voice regulation and provenance.** As local voice cloning and real-time interpreting spread, consent/watermarking/labels become table stakes; expect a high-profile voice-fraud incident and a regulatory response.](#s5)
6. [**Security as a vertical.** Autonomous pentest/audit agents will professionalize (evidence trails, scoping, authorization), and a first major incident will force policy. Watch Cloudflare-style schema-driven audits becoming the "safe" pattern.](#s6)
7. [**Embodied AI's star moment.** The stack (LeRobot, Genesis, π0, GR00T, SAM 3, open hardware) is assembled; 2027 likely brings an open VLA benchmark and, if a compelling demo lands, the same overnight-star phenomenon that skills had in 2026.](#s7)
8. [**Stardom vs adoption metrics.** Expect new "agent install/download" signals and registries to challenge stars as the discovery metric; treat any 2027 star chart with the same attention-not-adoption caveat used here.](#s8)


**Quick-reference: how the 100 distribute by star tier.**

The table is a rough lens on the list, not a ranking; tiers overlap because counts are rounded and several entries are velocity picks.

| Tier (approx., Dec 2026) | Representative repos | What the tier tends to mean |
|---|---|---|
| 400k+ | rea | Once-in-a-year breakout; almost overnight |
| 300–400k | mattpocock/skills, superpowers, ECC | Top-of-category skill/method giants |
| 240–300k | deepseek-harness, hermes-agent, Karpathy skills | Harnesses or self-evolving agents with huge built-in audiences |
| 200–240k | OpenCode, Firecrawl, ponytail, anthropic/skills | Defaults in their layer; cumulative plus 2026 surge |
| 150–200k | Orca, cc-switch, AutoGPT, Ollama, Transformers, Open WebUI, Dify, LangChain, spec-kit, MoneyPrinterTurbo, ComfyUI | Major infrastructure or established platforms |
| 120–150k | ui-ux-pro-max, graphify, gstack, taste-skill, impeccable, caveman, addyosmani, claude-mem, Codex, Gemini CLI, TradingAgents, browser-use, Agent-Reach, Paperclip, VoiceStudio, Remotion, LLMs-from-scratch | Category leaders and large learning/creative repos |
| 90–120k | archify, t3code, worldmonitor, ragflow, PaddleOCR, vLLM, Deep-Live-Cam, manim, hello-agents | Strong mid-tier with high relevance |
| 60–90k | last30days, humanizer, ruflo, mem0, anything-llm, crawl4ai, Unsloth, LlamaFactory, Litellm, freellmapi, GPT-SoVITS, DeepTutor, whisper.cpp | Broad practitioner adoption |
| 40–60k | dsh-Go, PageIndex, OpenViking, LocalAI, OpenMontage, ARTEX, vercel-labs/skills | Focused tools with clear niches |
| 20–40k | xerj, moss, Open-Generative-AI, lemo-opuscar, video-shotcraft, autoclip, rea-video, Toonflow, magnitude, Genesis, LeRobot, sculta | Specialized or early-category tools |
| 10–20k | FreeHand, Decepticon, F5-TTS, openpi, IsaacLab, GR00T, raea | Research/velocity picks; stars understate or overstate depending on layer |
| Under 10k | Luna-Translator, opengame, llm.asm, all-uncensored-ai, openarm, banana3-25d-parallax | Stunts, niche hardware/voice/robotics; attention captured elsewhere |

**Quick-reference: section map for cross-reading.**

| Theme | Primary sections | Related GitHub cohort |
|---|---|---|
| Frontier models and open weights | Sec. 1, 5, 6 | Sec. 24.5 runtimes; Sec. 22 weights |
| Agents doing research | Sec. 2, 3 | Sec. 24.3–24.4 memory/context |
| Safety, cyber and incidents | Sec. 4, 9 | Sec. 24.9; Sec. 24.2 guardrail skills |
| Regulation and provenance | Sec. 10 | Sec. 24.6 voice/media; Sec. 24.9 audit |
| Compute and edge | Sec. 11, 17 | Sec. 24.5; Sec. 24.7 stunts |
| Generative media | Sec. 12 | Sec. 24.6; Sec. 24.7 creative stack |
| Robotics and physical AI | Sec. 8.5, 13 | Sec. 24.8 |
| Economics, licensing and adoption | Sec. 14 | Sec. 24.2–24.3 (open-core, free tiers) |
| Consumer and products | Sec. 15 | Sec. 24.3–24.6 end-user apps |
| Tooling ecosystem and protocols | Sec. 8.2, 18 | Sec. 24.3–24.4 MCP plumbing |
| Regional view | Sec. 19 | Sec. 24.2–24.8 Chinese-language cohorts |
| Timeline | Sec. 20 | Sec. 24.1 snapshot window |
| HF virality and weights | Sec. 22 | Sec. 24.6–24.7 model-derived repos |
| Company strategies | Sec. 23 | Sec. 24.3 vendor harnesses |
| Glossary and 2027 outlook | Sec. 25 | This subsection |

**How to use these tables.** Treat the tier list as a reminder that this is a long-tailed distribution: a handful of repos above 200k dominate the visual impression, while the middle (60–120k) contains most of the actual infrastructure. The section map is the bridge back to the rest of the document; where a claim here depends on a model, policy or market fact, the relevant section is the place to check it. Both tables are derived from the same 9–17 Dec 2026 snapshot as the main list and inherit all of its caveats.

**Velocity outliers (as reported in the snapshot).** These are the specific spikes behind the "exploded" label, listed separately so the totals above are not mistaken for slow, steady growth.

- `rea`: roughly 500k stars arriving almost overnight in late 2026; the single most-starred AI repo of the period.
- `stablyai/orca`: +19k stars in a week and +60k in a month, driven by multi-subscription agent fleets.
- `wrong-nebula/sculta`: +14k stars in roughly 10 days for a 1.2 MB Rust B-rep engine.
- `mattpocock/skills`: about 1,100 stars per day after its February 2026 creation.
- `tt-a1i/archify`: +47k stars in 91 days for interactive HTML architecture diagrams.
- `pingdotgg/t3code`: +41k stars in a month for remote/phone control of coding agents.
- `BaaRai/ARTEX`: roughly +39k stars in a month for autonomous pentesting with evidence.
- `BitterSecurity/Decepticon`: +1,685 stars in a day while topping GitHub's LLM trending list.
- `volcengine/OpenViking`: +13.6k stars in 13 weeks for folder-structured agent knowledge.
- `datawhalechina/hello-agents`: +1.1k stars in a week for a Chinese "build agents from zero" course.
- `hindsight`: 44% of all new stars in the RAG/memory cohort in late 2026.
- `Anil-matcha/Open-Generative-AI`: one of the early Jan–Mar 2026 cohort that established the unrestricted-media pattern.

_Star counts are rounded snapshots from 9–17 Dec 2026 GitHub API and
star-tracking sites; they move daily and measure attention, not quality or
real use._

<a id="s25"></a>
## 25. How to read this document, 2026 glossary, and 2027 outlook

This closing section does three jobs. It explains how the document was built
and how to read it without over-trusting it (25.1); it defines the vocabulary
that recurred across the year so a reader can move between sections without
losing the thread (25.2); and it turns the year's open questions into a
checklist that can be scored at the end of 2027 (25.3). The first two are
about the 2026 record; the third is explicitly speculative and is labelled as
such throughout.

Nothing in this section adds new reported events. Where it repeats a fact, the
fact and its source tier come from the body of the document (Sec. 1–24) and
the provenance map in Sec. 21. Where it reasons forward, it says so. The
reader should treat 25.1 and 25.2 as *about* the document and 25.3 as *about
the future*, and should not confuse the confidence of a definition with the
confidence of a forecast.

### 25.1 How to read this document

#### 25.1.1 What this is — and what it is not

- **What this is:** a news digest covering Jan 1 – Dec 17, 2026, assembled
  from public web sources, vendor announcements, GitHub/Hugging Face
  snapshots and trackers. It is a *map of what was reported*, not an
  independent lab evaluation. Nothing here was benchmarked or reproduced
  for this document.
- **What "map of what was reported" means in practice.** If a lab said its
  model scored X on a benchmark, this document records that the lab said so,
  when it said it, and what the surrounding context was. It does not assert
  that the model scores X. The distinction matters most for benchmark tables,
  "state of the art" claims and pricing, where the gap between a claim and a
  measured result is widest (Sec. 1, Sec. 3, Sec. 16).
- **What it is not.** It is not a leaderboard, a buying guide, a security
  audit, a legal opinion or a reproduction study. It does not rank models by
  quality, does not verify licences with counsel, and does not test any
  safety claim. Where the document uses a ranking (Artificial Analysis,
  Epoch's cyber index, Hugging Face trending, GitHub stars), it reports the
  ranking as a source's output, not as the document's verdict (Sec. 3,
  Sec. 21, Sec. 22, Sec. 24).
- **Why the distinction is load-bearing.** A digest that blurs "reported" and
  "verified" becomes a rumour amplifier. The document's value is that it keeps
  the two separate and tells the reader which is which. A reader who wants a
  verdict has to do the last mile themselves — go to the primary source, read
  the method, and decide (25.1.6 gives a workflow).
- **The unit of coverage is the *announcement*, not the *deployment*.** A
  model "shipped" when a vendor announced it or opened an API, not when a
  customer put it into production. This is why the document can describe a
  dozen frontier launches in a quarter while knowing almost nothing about
  whether any of them was widely used (Sec. 14, Sec. 15, Sec. 23).
- **The unit of evidence is the *dated artefact*.** A launch post, a model
  card, a licence file, a commit, a regulator text, a tracker row. Undated
  claims, screenshots without provenance, and "I heard" reports are not
  treated as evidence. This is why April 2026 has no standalone dated event
  in the timeline (Sec. 20): the month exists, but no artefact anchors a
  milestone to it.
- **Neutrality posture.** The document tries to describe each lab's strategy
  in the lab's own terms and then add the caveat, rather than editorialising
  up front. When it says a vendor claim is "vendor-reported", that is a
  factual statement about provenance, not a judgement that the claim is false
  (Sec. 21.2, Sec. 21.7).

#### 25.1.2 Dates, "last updated", cutoff and snapshot windows

- **Dates and "last updated":** the header date is the cutoff. Anything
  from Dec 18 onwards is not included; late-2026 numbers (stars,
  downloads, prices) were true only in the 9–17 Dec window.
- **Three different kinds of date.** The document mixes (a) *announcement or
  effective dates* — when a vendor said a thing or a rule took effect;
  (b) *snapshot dates* — the day a tracker, index or star count was read;
  and (c) *window dates* — a multi-day span such as NeurIPS (Dec 10–16) or
  Apple's China launch (Dec 14–16). Confusing them is the single most common
  reading error (25.1.7).
- **The cutoff is hard.** Dec 17, 2026 is the last day inside the record.
  A model that shipped Dec 18, a fine levied Dec 20, or a licence change on
  Dec 22 is *outside* this document even if it is true. When a reader knows
  a later fact, the correct move is to treat the document as a snapshot, not
  as wrong (Sec. 20, Sec. 21.8).
- **Snapshot dates differ by source, and that is fine.** Artificial Analysis
  was read Dec 11; BlockWest Dec 14; The Decoder's MiniMax coverage Dec 5;
  Google's Titanium post Dec 16; FantasticML Dec 2; Mini-Frontier-Lab Dec 6;
  the HF trending list 2026-12-16 07:04 UTC; GitHub star counts across the
  9–17 Dec window (Sec. 21.8, Sec. 22, Sec. 24.1). Comparing a Dec 11 index
  row with a Dec 16 launch as if they were simultaneous is a category error.
- **Late-December numbers move fastest.** Stars, downloads, prices and
  rankings are the most volatile fields in the document because they are
  point-in-time attention measures. A star count is "attention at a date",
  not a steady state, and a download count is "pulls in a 30-day window",
  not installs or users (Sec. 22, Sec. 24.10).
- **Version churn inside the record.** Some "numbers" are actually version
  numbers: Artificial Analysis moved to Intelligence Index v5.0 on Oct 27,
  2026 and v5.0.2 shortly after, swapping evaluations in and out (Sec. 16).
  A score from v5.0 is not comparable to a score from v5.0.2, so a ranking
  that "moved" may simply have changed rulers (Sec. 3, Sec. 16).
- **How to cite a date from this document.** Cite the *kind* of date, not
  just the day: "announced Sep 22" versus "weights available Nov 2" versus
  "index read Dec 11". The body is careful about this (e.g. Kimi K3.1 Pro
  launched API-first and shipped weights Nov 2), and a reader who flattens
  both to "November" loses the story (Sec. 1, Sec. 6, Sec. 20).

#### 25.1.3 Source quality tiers

- **Source quality tiers:**
  1. Primary and hard to fake: official model cards, licences, GitHub
     repositories and APIs, HF downloads/likes, commit dates, regulator
     texts.
  2. Vendor-reported: benchmark scores, speed, efficiency, safety-test
     results, "state of the art" claims. Marked where possible; treat as
     advertising until reproduced.
  3. Secondary: press coverage, newsletters, aggregators, star trackers
     and "top 100" lists (including Sec. 22 and Sec. 24). Useful for
     what got attention, unreliable for technical detail.
  4. Speculative: predictions, "what it says" analysis, 2027 outlook.
- **Tier 1, expanded.** Tier 1 is "hard to fake" because the artefact is
  either self-authenticating (a commit has a hash and a timestamp; a licence
  file is the licence) or costly to falsify at scale (a regulator's docket,
  a repo's download counter behind a platform's API). Examples in the
  document: the Mini-Frontier-Lab and FantasticML preprints (method and
  numbers), the Titanium launch post (date, access tier, scope), the EU AI
  Act texts, California SB 53, and the model cards behind open releases
  (Sec. 21.3–21.4). *Good for:* dates, terms, method, availability. *Limits:*
  a preprint is not peer-reviewed; a model card is self-reported for
  capability; a licence is only as good as its enforcement (Sec. 21.2).
- **Tier 2, expanded.** Vendor-reported figures are advertising with a
  number attached. They are not lies by default; they are *selected* — the
  benchmark the vendor chose, at the effort setting the vendor chose, against
  the baseline the vendor chose. Treat a vendor "state of the art" as a claim
  about a specific configuration on a specific day, not a general truth.
  Examples: GPT-6.3 Astra's ~1.05M context and $8/$40 list, Titanium's cyber
  scores and "16% fewer tokens than Neon", Anthropic's multi-day Fable runs
  and formalisation demos (Sec. 1, Sec. 4, Sec. 23.1–23.3). *Good for:*
  scope, positioning, what the vendor wants you to believe. *Limits:*
  gating often blocks independent checks (Sec. 3, Sec. 4, Sec. 21.2).
- **Tier 3, expanded.** Secondary sources are how most readers encounter the
  year: press, newsletters, aggregators, "top 100" lists. They are excellent
  for *what got attention* and *how it was framed*, and weak for *technical
  detail* because errors compound as a story is retold. The document's own
  Sec. 22 (Hugging Face) and Sec. 24 (GitHub) are tier-3 by construction:
  they measure attention, not quality or deployment (Sec. 22.3, Sec. 24.10).
  *Good for:* orientation, timing, synthesis, discovery. *Limits:*
  selection bias, one-day launch-vs-coverage gaps (e.g. MiniMax-M4 dated
  Dec 4 in the timeline but covered Dec 5 by The Decoder), and no method
  (Sec. 21.5).
- **Tier 4, expanded.** Speculation includes the 2027 outlook (25.3), "what
  it says" analysis, and any sentence of the form "this suggests that…". It
  is useful as a structured set of hypotheses with falsifiable checks, not as
  a prediction market. The document marks it with `_These are speculative,
  not reported events._` and gives each item a way to verify it later
  (25.3).
- **Tier is a property of the claim, not the publication.** A launch post is
  tier 1 for "this model launched on this date at this price" and tier 3 for
  "it beats the competition". Read the claim, then assign the tier. This is
  the most useful single habit in the whole section (Sec. 21.2).
- **Tier 2.5 exists in practice.** Independent evaluators — Artificial
  Analysis, Epoch's cyber index, consortium benchmarks, the Simons/NeurIPS
  science tests — sit between tier 1 and tier 2: independent of the vendor,
  but with their own weighting choices, snapshots and gaps (Sec. 21.2). The
  document treats them as the best available cross-vendor comparison while
  noting they are not audits (Sec. 3, Sec. 16).

#### 25.1.4 Known biases

- **Known biases:**
  - English-language and US/China-centric coverage; EU, India, Japan,
    Korea, LatAm and Africa are thinner (Sec. 19 is a partial remedy).
  - Release-note bias: announcements are over-represented relative to
    quiet use, failures and maintenance.
  - Star/attention bias: GitHub stars and HF likes are gameable and
    skew to new, short-lived, English repo READMEs; they are not usage.
  - Hype-cycle bias: December snapshots over-weight whatever trended in
    the last quarter (skills, agents, video) versus earlier months.
  - Web-source bias: some figures come from search snippets and
    third-party trackers and could not be cross-checked against
    first-party pages; where a number looks suspiciously round or a
    repo's identity is unclear, it is kept with a `~`/caution note.
- **Geography, expanded.** The sources are overwhelmingly English-language
  and frame the year as US-versus-China. Europe appears mainly through
  regulation (the AI Act) and a few specialists (Mistral, Cohere, Stability);
  India, Japan, Korea, LatAm and Africa appear mainly through policy or a
  single model. Sec. 19 is an explicit partial remedy, not a fix. A reader
  interested in, say, Korean or Indian open-weight work should treat this
  document as a starting index, not a census (Sec. 19).
- **Release-note bias, expanded.** Announcements are legible, dated and
  quotable; maintenance, quiet use, failures and deprecations are not. So the
  document over-weights launches and under-weights the long tail of "it kept
  working" and "it broke". A model that shipped in March and was quietly
  retired in September may appear only at launch (Sec. 23.29's "retired
  mid-cycle" row, e.g. Gemini Argon Oct 13 → Dec 15, is the exception that
  proves the rule).
- **Star/attention bias, expanded.** GitHub stars and Hugging Face likes are
  gameable (coordinated starring, trending-list dynamics), skew to new and
  short-lived repos, reward English READMEs and memorable one-liners, and
  measure *attention*, not *usage* or *quality*. A one-file skill can outrank
  an inference engine; a quantised copy can outrank the original; a repo can
  be famous for a week and irrelevant in production (Sec. 22.3, Sec. 24.10).
  The document says this repeatedly because it is the easiest bias to forget
  (Sec. 24.10, "Stardom ≠ adoption").
- **Hype-cycle bias, expanded.** Because the snapshot is taken in December,
  the last quarter dominates the visual impression: skills, agents and video
  look like the whole year, while earlier waves (e.g. the spring's open-audio
  releases, the summer's cyber gating) are comparatively quiet. The timeline
  (Sec. 20) is the corrective: read it top to bottom to see the year's actual
  shape rather than December's mood (Sec. 20).
- **Web-source bias, expanded.** Some figures come from search snippets and
  third-party trackers and could not be cross-checked against first-party
  pages. Where a number looks suspiciously round or a repo's identity is
  unclear, the document keeps it with a `~` or a caution note rather than
  dropping it, so the reader can see the uncertainty rather than a false
  precision (Sec. 21.6, Sec. 24.1).
- **A bias the list omits: survivorship.** The document sees the repos,
  models and companies that are still visible at year end. Projects that died,
  pivoted or were acquired quietly are under-represented, which flatters the
  year's hit rate. Read "what shipped" alongside "what slipped" (Sec. 23.29)
  to partially correct this.
- **A bias the list omits: English-language model behaviour.** Benchmarks and
  demos are mostly English, so multilingual quality — a real 2026 theme in
  voice (Sec. 12, Sec. 24.10) — is under-measured relative to its importance.

#### 25.1.5 Reading paths: five minutes, an hour, a day

- **If you only have five minutes:** read Sec. 20 (timeline), Sec. 23.29
  (cross-company patterns), Sec. 24.10 (what the GitHub list means), and
  25.3 (what to watch).
- **Why that five-minute path works.** The timeline gives the chronological
  spine; 23.29 gives the cross-cutting patterns that no single company entry
  shows; 24.10 gives the caveat that star counts are attention, not adoption;
  and 25.3 gives the forward-looking checklist. Together they answer "what
  happened, what did it mean, and what should I watch?" without the detail of
  the company and benchmark sections (Sec. 20, Sec. 23.29, Sec. 24.10).
- **If you have an hour (engineer / builder).** Read Sec. 1 (frontier race),
  Sec. 5–6 (efficiency and open weights), Sec. 17 (on-device), Sec. 18
  (tooling), then skim Sec. 22 and Sec. 24 for what people actually ran and
  built. The builder's question is "what can I use, at what cost, on what
  hardware, under what licence?", and those sections answer it (Sec. 1, Sec.
  5, Sec. 6, Sec. 17, Sec. 18).
- **If you have an hour (executive / strategist).** Read Sec. 1, Sec. 14
  (economics), Sec. 15 (consumer), Sec. 23.29 (patterns), Sec. 19 (regional),
  and 25.3. The strategist's question is "who is winning, where is the money,
  and what changes the board's assumptions?", and the answer is spread across
  capability, cost, distribution and policy (Sec. 1, Sec. 14, Sec. 15, Sec.
  19, Sec. 23.29).
- **If you have an hour (researcher / evaluator).** Read Sec. 2 (agents doing
  research), Sec. 3 (benchmarking maturity), Sec. 16 (interpretability and
  saturation), Sec. 13 (AI for science), and the method notes in Sec. 21.
  The researcher's question is "what does the evidence actually support?",
  and the answer depends on reading the benchmarks' construction, not their
  headlines (Sec. 2, Sec. 3, Sec. 13, Sec. 16, Sec. 21).
- **If you have an hour (policymaker / journalist).** Read Sec. 4 (safety and
  gated access), Sec. 9 (incidents), Sec. 10 (regulation), Sec. 11 (compute
  and energy), and 25.3. The policy question is "what is regulated, what is
  enforced, and what is still a proposal?", and the document is careful to
  separate the three (Sec. 4, Sec. 9, Sec. 10, Sec. 11).
- **If you have a day.** Read top to bottom. The sections are ordered from
  capability to context to outlook for a reason: each later section assumes
  the vocabulary of the earlier ones, and 25.2 collects the terms that recur.
  A full read also surfaces the cross-references ("Sec. N") that make the
  document a network rather than a list.

#### 25.1.6 A verification workflow, with worked examples

The single most useful thing a reader can take from this section is a
repeatable way to check a claim. The workflow below is the same one the
document used internally (Sec. 21.9), written out so a reader can run it on
any item in the document.

**The six-step loop.**

1. [**Find the claim and note its section and attached date.** A claim without](#s1)
   a date is not checkable; the date tells you which snapshot it belongs to
   (25.1.2).
2. [**Go primary.** A launch post or model card for facts and terms, a](#s2)
   preprint for method, a regulator text for legal facts, a repo/commit for
   code (25.1.3).
3. [**Check benchmark context.** Model, effort setting, harness, pass@k or](#s3)
   trial count, cost budget and date. A score quoted without these is
   incomplete (Sec. 3, Sec. 16).
4. [**Check weights and licence.** Repository, actual availability, and](#s4)
   whether "open" means weights-only or weights plus data and recipes (Sec. 5,
   Sec. 6).
5. [**Cross-read one independent source.** An index (Artificial Analysis), a](#s5)
   ledger (AI Adoption, BlockWest) or a consortium preprint; note
   disagreements rather than resolving them by preference (Sec. 21.6–21.7).
6. [**Confirm the window and downgrade.** If the source is after Dec 17 or](#s6)
   after its snapshot, it is a later update; if it is press-only, it is
   secondary; if it is vendor-only, label it "vendor-reported" (Sec. 21.9).

**Worked example A — a benchmark claim.** Suppose you read that "Fable 5.2
scores 65 on the Intelligence Index." Step 1: it is in Sec. 16, dated
mid-December, v5.0.2. Step 2: the primary artefact is Artificial Analysis's
published index, which is an independent evaluator, not the vendor. Step 3:
the score is one to three points above GPT-6.3 Astra (64) and Gemini 4 Neon
(62), across effort settings and harnesses, and the runs are stochastic — so
the *gap* is within noise (Sec. 16). Step 4: not applicable (closed models).
Step 5: cross-read the model cards for context windows and prices, which are
different facts. Step 6: it is a Dec 11 snapshot and does not include the
Dec 16 Titanium. Conclusion: "Fable 5.2 was reported at the top of a close
cluster; the ordering is not a settled hierarchy." That is what the document
says, and now you can defend it (Sec. 3, Sec. 16).

**Worked example B — a star count.** Suppose you read "`rea` has ~500k
stars." Step 1: Sec. 24.2, 9–17 Dec snapshot. Step 2: the primary artefact is
the GitHub API, but the document used a snapshot, so the number is
point-in-time. Step 3: not a benchmark. Step 4: check the repo exists, is
public, and what it actually is (a reverse-engineering skill/agent). Step 5:
cross-read a star tracker — it will agree roughly, because they read the same
API. Step 6: label it attention, not adoption. Conclusion: "`rea` was the
single most-starred AI repo of late 2026; stars measure attention, and many
top repos are tiny instruction packs or demos" (Sec. 24.10). Do not infer
that half a million people use it.

**Worked example C — a licence claim.** Suppose you read "Kimi K3.1 Pro is
open-weight, restricted commercial use above $20M hosted revenue." Step 1:
Sec. 1 and Sec. 6, weights Nov 2. Step 2: the primary artefact is the licence
file and model card on the release. Step 3: not a benchmark. Step 4: this is
exactly the licence question — "open" here means downloadable weights under a
restricted MIT-style licence, not OSI open source, and the $20M hosted-revenue
trigger needs a separate deal (Sec. 6, Sec. 18.6). Step 5: cross-read the AI
Adoption tracker and BlockWest ledger for the release date and terms. Step 6:
label it "open-weight, restricted", not "open source". Conclusion: the
document's phrasing is precise and a reader who rounds it to "open source" has
changed the fact (Sec. 5, Sec. 6, Sec. 18.6).

**Worked example D — a policy claim.** Suppose you read "the EU fined an AI
company." Step 1: Sec. 10, and check the date. Step 2: the primary artefact
is the Commission's docket or a regulator press release. Step 3–4: not
applicable. Step 5: cross-read press. Step 6: as of Dec 15, 2026, no AI Act
fine had been published; RFIs are investigative steps, not findings (Sec.
10.2, Sec. 10.9). Conclusion: if you saw a "fine" headline, it was either
after the cutoff, about a different regime (e.g. GDPR or competition), or
wrong. The document's careful "no fine by Dec 15" is the checkable fact.

**Worked example E — a price claim.** Suppose you read "GPT-6.3 Astra costs
$8/$40 per Mtok." Step 1: Sec. 1 and Sec. 23.1, Dec 11, vendor-reported. Step
2: the primary artefact is the pricing page, which is first-party but a
*list* price. Step 3: a price is not a benchmark, but the *effective* cost
depends on caching, batch discounts, reasoning tokens, retries and harness
compute (Sec. 14, Sec. 23). Step 4: closed, no weights. Step 5: cross-read a
gateway (LiteLLM) or a cost tracker for effective per-task cost. Step 6:
label it "list price, vendor-reported". Conclusion: "$8/$40 is the list; the
$0.40 cached-input line and the 3× usage allowance change the real bill, and
cost-per-task is the comparable unit, not price-per-token" (Sec. 14, Sec.
23.1).

**What the worked examples have in common.** Each one ends by *downgrading*
the claim to exactly what the evidence supports, and each one names the
section where the checkable fact lives. That is the habit the document wants
to teach: not cynicism, but calibration (Sec. 21.7, Sec. 21.9).

#### 25.1.7 Common reading mistakes

- **Mistake 1 — treating a snapshot as a steady state.** Star counts,
  downloads, prices and rankings are point-in-time (9–17 Dec). A number that
  was true on Dec 16 may be false on Dec 17; that is not an error in the
  document, it is the nature of a snapshot (25.1.2, Sec. 21.8).
- **Mistake 2 — comparing across benchmark versions.** v5.0 and v5.0.2 use
  different evaluations; a score that "rose" may have changed rulers (Sec.
  16). Always check the version before comparing two numbers.
- **Mistake 3 — reading "open" as "open source".** The document's "open"
  means downloadable weights under *some* licence; it spans permissive (MIT,
  Apache 2.0), custom (GLM-5.3's security-review clause, MiniMax Community
  License, Ergo Open Weight License, OpenMDW-1.1) and restricted commercial
  (Kimi above $20M hosted revenue) (Sec. 5, Sec. 6, Sec. 18.6).
- **Mistake 4 — treating a vendor score as measured.** Vendor "state of the
  art" is tier 2 advertising until reproduced; gating often makes
  reproduction impossible, which is itself a finding (Sec. 3, Sec. 4, Sec.
  21.2).
- **Mistake 5 — conflating "announced" with "available".** API-first, weights
  later was the 2026 playbook: MiniMax M2.7/M3/M4, GLM-5.3 (Aug launch, Oct
  weights), Kimi K3 (~11 days) and K3.1 Pro (Nov 2) all separated the two
  (Sec. 1, Sec. 6, Sec. 20, Sec. 23.29).
- **Mistake 6 — reading a "top 100" list as a quality ranking.** Sec. 22 and
  Sec. 24 measure attention; a quantised copy can outrank an original, and a
  one-file skill can outrank an inference engine (Sec. 22.3, Sec. 24.10).
- **Mistake 7 — taking a proposal for law.** SAFE AI was a Dec 2 draft,
  TRACE was introduced Dec 9 but not passed, and EO 14409 is voluntary (Sec.
  10.1, Sec. 10.9, 25.3).
- **Mistake 8 — assuming absence of an incident means safety.** The absence
  of a named catastrophic frontier-model incident by Dec 17 is coverage, not
  a clean bill of health (Sec. 9.5, Sec. 20).
- **Mistake 9 — treating a harness result as a model result.** A score
  produced by Fable 5.2 *in Claude Code* is a model-plus-harness result; the
  harness and effort settings matter a lot (Sec. 2, Sec. 3, Sec. 16).
- **Mistake 10 — ignoring the date of the *source* versus the date of the
  *event*.** The Decoder covered MiniMax-M4 on Dec 5; the timeline dates it
  Dec 4. That one-day gap is a launch-versus-coverage artefact, not a
  contradiction (Sec. 20, Sec. 21.5).

#### 25.1.8 Corrections, citing and how to update

- **Corrections:** star counts, benchmark numbers and release dates are
  the most likely things to have moved; check the linked primary source
  before citing.
- **What moves fastest, ranked.** (1) Stars and downloads; (2) benchmark
  index positions; (3) prices and plan allowances; (4) release dates and
  weight-availability dates; (5) licences; (6) regulator texts. The higher
  the item on this list, the more likely a reader should re-check it before
  quoting (Sec. 21.8).
- **How to cite the document honestly.** Cite it as a *digest of reported
  events with provenance*, not as an evaluation. Example: "According to a
  2026 LLM news digest (cutoff Dec 17, 2026), Mini-Frontier-Lab reported that
  the best agent reached the human-expert bar in 3.4% of trials; the digest
  did not reproduce the result." That sentence is defensible; "agents failed
  AI research in 2026" is not (Sec. 2, Sec. 21).
- **Where the document knowingly conflicts with itself.** DeepSeek
  V4.1-Flash-1214 is dated Dec 14 in Sec. 20 but Dec 12 in Sec. 1 and Sec.
  23.15; Hy4 is second on Epoch's October cyber index in Sec. 1/6 but dated
  Nov 4 in Sec. 23.20; GLM-5.3 launches in August and releases weights in
  October (Sec. 20). These are kept as visible caveats rather than silently
  resolved (Sec. 21.7).
- **No silent upgrades.** The document does not promote press to primary
  without a first-party check, and does not call vendor figures "verified".
  A reader updating the document should follow the same rule (Sec. 21.7).

#### 25.1.9 How the sections relate (a reading map)

- **Capability:** Sec. 1 (frontier race), Sec. 2 (agents doing research),
  Sec. 5 (efficiency), Sec. 6 (open weights), Sec. 7 (training), Sec. 13
  (science), Sec. 17 (on-device).
- **Evaluation:** Sec. 3 (benchmarking maturity), Sec. 16 (interpretability
  and saturation). These are the sections to read before trusting any score
  in the others.
- **Safety and policy:** Sec. 4 (safety and gated access), Sec. 9 (incidents
  and alignment), Sec. 10 (regulation), Sec. 11 (compute and energy).
- **Products and markets:** Sec. 12 (media), Sec. 14 (economics), Sec. 15
  (consumer), Sec. 23 (companies).
- **Ecosystem and attention:** Sec. 18 (tooling), Sec. 22 (Hugging Face),
  Sec. 24 (GitHub). These are tier-3 attention measures, not capability.
- **Synthesis:** Sec. 19 (regional), Sec. 20 (timeline), Sec. 21 (sources),
  Sec. 23.29 (cross-company patterns), and this section.
- **The one-line version.** Capability lives in Sec. 1–7 and 13; evaluation
  lives in Sec. 3 and 16; consequences live in Sec. 4, 9, 10, 11; markets
  live in Sec. 12, 14, 15, 23; attention lives in Sec. 18, 22, 24; and
  synthesis lives in Sec. 19–21, 23.29 and 25.

#### 25.1.10 Notation, units and conventions

- **`~` means approximate.** A leading tilde on a number (e.g. "~500k stars",
  "~$0.86/task") flags a rounded or uncertain figure, usually from a tracker
  or a snippet rather than a first-party page (25.1.4).
- **`$X/$Y` means list price per million tokens** (input/output), unless a
  cached or batch rate is named; it is a list, not a bill (Sec. 23, Sec. 14).
- **"Mtok" is million tokens.** "Per Mtok" is the standard unit in the
  company tables (Sec. 23).
- **"Sec. N" is an internal cross-reference,** not a URL. "arXiv:XXXX.XXXXX"
  is an identifier, not a link. No URL is inferred anywhere in the document
  (Sec. 21.1).
- **"Open" and "gated" are labels, not binaries.** *Closed* means API/app-only
  with no downloadable weights; *open* means a downloadable checkpoint under
  some licence; *gated* means access is limited by verification, vetting or a
  staged rollout (Sec. 23).
- **"Vendor-reported" is a provenance label,** not a judgement of truth. It
  means the only source is the vendor and no independent reproduction exists
  (Sec. 21.2).
- **Dates are announcement or effective dates, not build dates.** A model
  "launched" when it was announced, not when it was trained (Sec. 20, Sec.
  23).
- **The cutoff is Dec 17, 2026.** Everything after is outside the record, and
  a reader who knows a later fact should treat the document as a snapshot
  (25.1.2).

### 25.2 Glossary of terms that mattered in 2026

The glossary keeps every term from the original section and adds, for each,
the mechanism, an example from the document, related terms and the confusion
most likely to trip a reader. Terms are grouped by theme rather than
alphabetised so that related ideas sit together; the grouping is a reading
aid, not a taxonomy. Where a term has a precise meaning in the document that
differs from its marketing use, the precise meaning is given first.

#### Agents, harnesses and the work loop

- **Agentic / agent mode:** an LLM running a loop of plan → tool call →
  observe → revise rather than answering in one turn.
  - *Mechanism:* the model emits an action (a shell command, an API call, a
    file edit), the harness executes it, the result returns as context, and
    the loop repeats until a stop condition. The model is the policy; the
    harness is the runtime.
  - *In this doc:* the shift from 2025's patch-writing coding agents to
    2026's research agents that read, hypothesise, run code and revise
    (Sec. 2); persistent mode up to 24 h and multi-day Fable runs (Sec. 23.1,
    Sec. 23.2).
  - *Related:* agent harness, subagent, context engineering. *Confusion:*
    "agentic" is not "autonomous" — most 2026 agents still need a human-set
    goal and a verifiable objective (Sec. 2).
- **Agent harness:** the scaffolding around a model — tools, context
  management, permissions, subagents, cost tracking. 2026's main
  product battleground (Claude Code, Codex, Gemini CLI, OpenCode,
  DeepSeek Harness, FreeHand).
  - *Mechanism:* the harness decides what the model sees (context assembly),
    what it can do (tool registry and permissions), how it recovers (retries,
    checkpoints) and what it costs (budgets, caching). The same checkpoint can
    score differently in different harnesses (Sec. 3, Sec. 16).
  - *In this doc:* the harness became "the product" — model plus loop decided
    enterprise outcomes more than a benchmark point (Sec. 18.4, Sec. 23.29).
  - *Related:* agentic, agent skill, MCP. *Confusion:* harness stars are
    partly vendor-brand stars; a closed harness's contributor growth is
    community activity, not open development (Sec. 24.10).
- **Agent skill:** a folder of instructions, scripts and assets that
  teaches an agent a task; popularised by Anthropic's Agent Skills
  format and spread via `npx skills`-style installers. Often just a
  Markdown file, which is why it can reach 300k+ stars in months.
  - *Mechanism:* the skill is loaded into context (or referenced) when
    relevant, giving the agent a procedure, examples and sometimes executable
    scripts. Distribution cost is near zero, so a skill spreads like a blog
    post, not like software (Sec. 24.10).
  - *In this doc:* `mattpocock/skills` (~348k), `superpowers` (~338k),
    `anthropics/skills` (~208k, the format others implement), the `npx skills`
    installer (~44k) (Sec. 18.4, Sec. 24.2).
  - *Related:* agent harness, spec-driven development, AI slop. *Confusion:*
    stars overstate use; a one-file skill can collect 300k stars from people
    who never load it (Sec. 24.10).
- **Subagent / subagent execution:** spawning a separate model instance
  for a scoped task (search, review, test-fix) and returning a summary,
  mainly to protect the main context window.
  - *Mechanism:* the parent delegates, the child works in its own context,
    and only a compressed result returns — trading coordination cost for
    context savings and parallelism. Fable 5.2 was reported orchestrating
    hundreds to 1,000+ subagents over multi-day runs (Sec. 23.2).
  - *Related:* context window, agent harness. *Confusion:* subagents multiply
    the action surface and the token bill; more agents is not automatically
    better (Sec. 9.5).
- **Spec-driven development:** write a structured specification first,
  then have agents implement against it (e.g. GitHub `spec-kit`,
  `superpowers`).
  - *Mechanism:* the spec becomes the contract and the test oracle; agents
    iterate against it, and review happens at the spec and the diff rather
    than line by line. It is the institutional form of "vibe coding"
    (Sec. 24.10).
  - *In this doc:* `spec-kit` (~150–200k tier) and `superpowers` sit in the
    method-pack genre (Sec. 24.10).
  - *Related:* vibe coding / spec coding, agent skill. *Confusion:* a spec is
    only as good as its tests; a vague spec produces confident wrong code.
- **Context window / context rot / compaction:** the model's working
  memory; "rot" is degraded recall in very long contexts; compaction is
  summarising old turns to keep going — the reason several top repos
  are memory and compression tools.
  - *Mechanism:* attention over a long context is uneven; as a session grows,
    early or mid-context facts are recalled less reliably ("rot"), so
    harnesses summarise or drop old turns ("compaction"). The 1M-token
    windows of 2026 (Kimi K3.1 Pro, Qwen4-35B-A3B, GPT-6.3 at ~1.05M) are
    nominal, not uniformly usable (Sec. 17.6).
  - *In this doc:* memory and compression tools (`claude-mem`, `Headroom`,
    `caveman`, `context-mode`) exist because context is the scarce resource
    (Sec. 24.10).
  - *Related:* context engineering, token economy, memory layer. *Confusion:*
    a big context window is not the same as good recall, and a 24GB local
    model cannot use its full 1M context (Sec. 17.6).
- **Context engineering:** designing what an agent sees and when, a
  discipline that replaced "prompt engineering" in job ads.
  - *Mechanism:* choosing the system prompt, retrieved documents, tool
    descriptions, history window, compression policy and ordering — the
    inputs that determine behaviour more than any single prompt string.
  - *In this doc:* the six-layer production view — grounding, memory,
    planning, tools, coordination, governance — is context engineering at
    system scale (Sec. 8.6, Sec. 18.5).
  - *Related:* context window, memory layer, RAG. *Confusion:* it is not
    "writing a better prompt"; it is systems design around the model.
- **Token economy:** techniques that cut input/output/context spend:
  concise-agent skills (`caveman`), tool-output compression
  (`headroom`), context-mode, aggressive caching, small on-device models.
  - *Mechanism:* fewer tokens per task at equal success lowers cost; savings
    come from shorter prompts, compressed tool output, cached prefixes and
    routing easy work to small models. A retrying agent can burn a month's
    budget in an afternoon (Sec. 18.5).
  - *In this doc:* `caveman` (~127k), `Headroom` (~82k, 60–95% fewer tokens
    on JSON), cached input at $0.40/Mtok (Sec. 23.1, Sec. 24.10).
  - *Related:* context window, token economy's cousin "cost-per-task".
    *Confusion:* token savings that cause retries or wrong answers are
    negative value (Sec. 24.10).
- **Agent-started PR:** a pull request whose first commit is
  attributed to an agent (Octoverse 2026: >40% in September).
  - *Mechanism:* the agent authors the first commit; the human (if any)
    reviews. Octoverse reported 17% in March 2026 rising to >40% in
    September, across 17.9B pushes and 34.3B commits in the 12 months to
    Sep 30 (Sec. 18.7).
  - *Related:* agentic, harness. *Confusion:* "agent-started" is not
    "agent-merged"; review, not authoring, may become the bottleneck
    (25.3, prediction 1).
- **Vibe coding / spec coding:** building software by describing it;
  in 2026 the term split into casual "vibe coding" and institutional
  "spec-driven, test-gated agentic engineering".
  - *Mechanism:* the user describes intent; the agent writes and runs code.
    The casual form trusts the loop; the institutional form adds specs, tests
    and review gates (Sec. 24.10).
  - *Related:* spec-driven development, agent skill. *Confusion:* the two
    halves now mean different things; "vibe coding" is a style, "spec coding"
    is a process (Sec. 25.1.7).

#### Standards, protocols and memory

- **MCP (Model Context Protocol):** Anthropic's standard for exposing
  tools and data to any agent; by 2026 the USB-C of agent tooling
  (servers for browsers, search, code, filesystems, pentesting).
  - *Mechanism:* a client-server protocol so a tool written once works with
    any MCP-speaking host. The **2026-07-28 update** let vendors' hosts,
    clients and servers mix, which is what made the ecosystem portable (Sec.
    18.3).
  - *In this doc:* `awesome-mcp-servers` (~99k), MCP reference servers
    (~91k), the Python SDK (~25k), Chrome DevTools MCP (~63k) (Sec. 18.3,
    Sec. 24.4).
  - *Related:* A2A, agent harness. *Confusion:* MCP standardises interfaces,
    not trustworthy decisions; prompt injection remains the sharpest attack
    surface (Sec. 9.5).
- **Memory layer:** persistent storage of facts, episodes or code state
  across sessions (`mem0`, `claude-mem`, Hindsight, `OpenViking`).
  - *Mechanism:* capture → extract → prioritise → structure → compress →
    store; the layer survives context resets so an agent can "remember" a
    project, a preference or a past error (Sec. 24.10).
  - *In this doc:* `claude-mem` (~123k), `mem0` (~70k), Hindsight (~73k, 44%
    of new stars in the late-2026 memory cohort), `OpenViking` (~42k) (Sec.
    18.4, Sec. 24.10).
  - *Related:* context window, RAG. *Confusion:* memory is a liability as
    well as an asset — stale facts, leaked secrets, reinforced errors,
    privacy rules (Sec. 24.10).
- **RAG vs vectorless RAG:** retrieval-augmented generation with
  embeddings has a rival in reasoning-over-documents and hierarchical
  indexes (`PageIndex`, Graphify's AST/knowledge graph).
  - *Mechanism:* embedding RAG retrieves by vector similarity; vectorless RAG
    retrieves by structure (document trees, code ASTs, knowledge graphs) and
    reasoning over them. The 2026 star counts show both growing, and the
    likely outcome is hybrid: structure where it exists, embeddings where it
    does not (Sec. 24.10).
  - *In this doc:* `Graphify` (~161k), `PageIndex` (~41k), `LEANN` (~14k,
    on-device) (Sec. 18.4, Sec. 24.10).
  - *Related:* memory layer, context engineering. *Confusion:* RAG reduces
    fabrication but shifts failure to *misgrounding* — citing a real passage
    that does not support the claim (Sec. 16).
- **A2A and MHS (added terms):** A2A is an agent-to-agent delegation
  standard; MHS is Anthropic's model-agnostic hardware driver layer.
  - *Mechanism:* A2A 1.0 (Nov 2026) specifies delegation to an opaque agent
    with a stateful task lifecycle, artifacts, streaming, push, cancellation
    and authenticated continuation. MHS (previewed Aug 2026) lets an agent
    discover and operate programmable devices through a driver contract (Sec.
    18.3).
  - *Related:* MCP, agent harness, VLA. *Confusion:* A2A standardises
    delegation, not trust; MHS raises the stakes because a bad command can
    move a motor or open a valve (Sec. 8.5, Sec. 18.3).
- **AAIF / AG-UI / MCP Apps (added terms):** vendor-neutral Linux Foundation
  governance and frontend/UI extensions for the agent protocol stack.
  - *Mechanism:* **AAIF** (Agentic AI Foundation) hosts MCP, A2A,
    `AGENTS.md` and `goose`; **MCP Apps** let tool servers render sandboxed
    UI widgets; **AG-UI** standardises bidirectional backend-to-frontend
    streaming and mid-run user steering (Sec. 8.2).
- **OTel GenAI semantic conventions (added term):** vendor-neutral
  OpenTelemetry schema (`open-telemetry/semantic-conventions-genai`) for
  inference, token, latency, tool and MCP spans/metrics with opt-in payload
  capture (Sec. 18.5).
- **RLM (Recursive Language Model, added term):** MIT CSAIL inference-time
  paradigm that treats long inputs as variables in an external Python REPL
  rather than raw prompt tokens, letting the controller slice text and launch
  recursive sub-calls to avoid context rot (Sec. 27.1).
- **ColPali / ColQwen & HippoRAG / LightRAG (added terms):** OCR-free visual
  page-image retrieval using late-interaction multi-vectors (`ColPali`/
  `ColQwen`), Personalized PageRank associative graph RAG (`HippoRAG`), and
  dual-level graph RAG (`LightRAG`) (Sec. 8.3).
- **llm-d / NVIDIA Dynamo / AIBrix (added terms):** cluster-scale inference
  control planes coordinating prefix-aware routing, disaggregated P/D pools,
  Wide-EP MoE, and SLA-driven autoscaling (Sec. 27.2).
- **DuoAttention / KVzip / SnapKV (added terms):** long-context KV reduction
  via Retrieval vs Streaming head split (`DuoAttention`), query-agnostic
  context-reconstruction compression (`KVzip`), and attention-guided eviction
  (`SnapKV`) (Sec. 27.1).
- **SPIFFE / SLSA (added terms):** cryptographic workload identity for
  agent/MCP authentication (`SPIFFE`) and build-provenance attestations for
  weights and `SKILL.md` bundles (`SLSA`) (Sec. 27.6).
- **Deferred Tool Loading / PTC / E2B (added terms):** on-demand tool-schema
  search, single-script programmatic tool calling (PTC), and KVM microVM /
  user-space agent sandboxes (`Firecracker`, `gVisor`, `Kata Containers`, `E2B`)
  (Sec. 27.6).
- **FlexAttention / Marlin / Batch invariance (added terms):** PyTorch
  programmable attention compilation (`FlexAttention`), fast FP16×INT4 GEMMs
  (`Marlin`), and batch-size-invariant deterministic inference kernels
  (Sec. 27.2).
- **Mamba-3 / RWKV-7 / xLSTM / RetNet (added terms):** next-generation
  recurrent/linear sequence architectures offering constant-size decode state
  and stronger associative state tracking (Sec. 28.4).
- **AI Control / GCG / AutoDAN / Crescendo (added terms):** oversight protocols
  assuming untrusted capable models (`AI Control`, `Trusted Monitoring`) and
  automated gradient, genetic, and multi-turn jailbreak search (Sec. 27.4).
- **AlphaEvolve / OpenThoughts / Tülu 3 (added terms):** Gemini-driven
  evolutionary algorithm discovery (`AlphaEvolve`), open reasoning trajectory
  datasets (`OpenThoughts`), and open SFT+DPO+RLVR recipes (`Tülu 3`)
  (Sec. 28.2, Sec. 28.5).

#### Models, training and local inference

- **Quantization (GGUF / FP8 / INT4):** shrinking weights to fit local
  memory; the pipeline that turns a frontier open model into something
  a laptop or single GPU can run (also W4A4, GSQ-RCO, "UD" recipes).
  - *Mechanism:* weights are stored at lower precision (8-bit FP8, 4-bit
    INT4), trading a little quality for a lot of memory and bandwidth.
    Formats are the pipeline: an official FP8 build plus community GGUF
    recipes (GSQ-RCO, UD) make a release runnable on owned hardware (Sec.
    17.3).
  - *In this doc:* Qwen4-35B-A3B runs in ~24GB at 4-bit; its unsloth GGUF hit
    31.9M downloads in 30 days; LongCat-2.5 used native W4A4 INT4 on Chinese
    chips (Sec. 17.3, Sec. 5).
  - *Related:* MoE, distillation, on-device tier. *Confusion:* low bits cut
    memory but quality and calibration decide what survives, and quantisation
    can hurt agentic reliability as loops amplify small errors (Sec. 17.6).
- **Distillation:** training a smaller model on a larger model's
  outputs, including "coding-distilled" community fine-tunes.
  - *Mechanism:* the larger teacher generates outputs (or reasoning traces),
    the smaller student is trained to imitate them. Cheap, and it is why a
    35B model can inherit some of a frontier model's behaviour on a narrow
    task (Sec. 17).
  - *In this doc:* "coding-distilled" community fine-tunes are part of the
    derivative economy around Qwen4-35B-A3B (Sec. 6, Sec. 17.3).
  - *Related:* quantization, MoE. *Confusion:* distillation transfers
    behaviour on the distilled distribution, not the teacher's full
    capability; benchmarks can flatter it.
- **Mixture of Experts (MoE):** architectures with many parameters but
  few active per token (e.g. 1.6T total / ~48B active), the default
  shape of 2026 open flagships.
  - *Mechanism:* a router sends each token to a few expert sub-networks, so
    total parameters are large while compute per token is small. That is how
    1.6T–2.8T total-parameter models serve at a fraction of dense cost (Sec.
    1, Sec. 6).
  - *In this doc:* LongCat-2.5 (1.6T/~48B), Kimi K3.1 Pro (2.8T/104B),
    Qwen4-35B-A3B (35B/~3B active), DeepSeek V4.1-Flash (~550B) (Sec. 1,
    Sec. 6).
  - *Related:* quantization, on-device tier, VLA. *Confusion:* "total
    parameters" is not the cost driver; "active parameters" and memory
    bandwidth are.
- **RLVR:** reinforcement learning with verifiable rewards (math, code,
  tool-use checks); the reason reasoning models stopped needing
  human preference labels for correctness.
  - *Mechanism:* the model is rewarded when its answer passes a check
    (a math answer matches, code passes tests, a tool call succeeds), so
    training can scale without human preference labels for correctness (Sec.
    7).
  - *Related:* distillation, MoE. *Confusion:* verifiable rewards train
    correctness on checkable tasks; they do not by themselves teach
    open-ended judgement or honesty.
- **Diffusion LLM (dLLM):** language models that generate text via
  diffusion rather than token-by-token autoregression (e.g. an
  InternLM-family 16B-A1B omni-visual model shipped as weights).
  - *Mechanism:* text is denoised in parallel rather than emitted left to
    right, which can trade some fluency for different latency/throughput
    profiles. Still an edge architecture in 2026, not the mainstream (Sec.
    7.3, Sec. 23.29).
  - *In this doc:* Shanghai AI Lab's InternLumina-U2 (diffusion LLM) and
    Thinking Machines' Inkling-2-Mini (looped transformer) were the year's
    main non-standard-architecture open releases (Sec. 23.29).
  - *Related:* MoE, world model. *Confusion:* a diffusion LLM is not an image
    model that happens to use text; it generates text by diffusion.
- **Abliterated / uncensored model:** a derivative with refusal
  directions removed from weights or activations (Huihui, Heretic-style
  tooling); a large share of HF's most-downloaded and most-viral
  entries.
  - *Mechanism:* interpretability methods that localise a refusal direction
    can also remove it ("abliteration"), editing weights or activations so
    the model stops refusing. The same tools audit and modify (Sec. 16).
  - *In this doc:* Huihui and Heretic-style tooling; AtomicChat's uncensored
    Qwen4 GGUF reached 12.1M downloads (Sec. 16, Sec. 17.3, Sec. 22.3).
  - *Related:* quantization, red-team agent, AI slop. *Confusion:*
    "uncensored" is not a quality or safety guarantee; abliteration can
    degrade reasoning and instruction-following (Sec. 24.10).
- **Effort dial / pass@k / HLE-Diamond (added terms):** the configuration
  metadata a benchmark score needs to be interpretable.
  - *Mechanism:* the effort dial (GPT-6.3 Astra's `low`–`max`) lets one
    checkpoint move several points between settings while cost rises
    non-linearly; pass@k reports whether *any* of k attempts succeeds, which
    flatters stochastic agents; HLE-Diamond is the harder 1,000-question
    subset that replaced HLE in index v5.0 (Sec. 3, Sec. 16, Sec. 23.1).
  - *Related:* evaluation, RLVR. *Confusion:* a score quoted without effort,
    pass@k, harness and date is incomplete, and close scores are often noise
    (Sec. 3, Sec. 16).

#### Security and reverse engineering

- **Prompt injection / agent hijacking:** malicious instructions
  hidden in web pages, files or tool output that hijack an agent; the
  main security failure class once agents got browsers, shells and
  email.
  - *Mechanism:* every retrieved document and tool output is untrusted
    input; an instruction embedded there can redirect the agent's plan.
    With payment, email and shell access, the threat moves from bad outputs
    to bad actions (Sec. 9.5).
  - *In this doc:* no named catastrophic incident by Dec 17, but
    prompt-injection and rogue-action incidents were flagged for 2027 (Sec.
    9.5, 25.3).
  - *Related:* agent harness, red-team agent. *Confusion:* it is not a
    model bug to be patched in weights; it is an infrastructure property, so
    permissions, sandboxes and approval gates are the baseline controls (Sec.
    9.5).
- **Red-team agent:** an autonomous pentest/hacking agent
  (`Decepticon`, `ARTEX`); marketed for defense, equally usable for
  offense (see Sec. 9/10).
  - *Mechanism:* the agent chains scanning, exploitation and write-up tools
    with evidence trails. 2026's maturation move was schema-validated,
    evidence-backed workflows that make "AI hackers" auditable (Sec. 24.10).
  - *In this doc:* `ARTEX` (~43k, roughly +39k in a month), `Decepticon`
    (~17k, +1,685 in a day while topping GitHub's LLM trending), Cloudflare's
    security-audit-skill (~88k) (Sec. 24.10).
  - *Related:* prompt injection, REA. *Confusion:* the framing
    "defensive/research" does not change the primitives; authorization is
    everything, and a tool cannot tell whether you own the target (Sec.
    24.10).
- **REA / reverse engineering agent:** 2026 genre in which agents take
  apart apps, binaries or videos shot by shot and produce specs
  (`rea`, `rea-video`).
  - *Mechanism:* the agent instruments or inspects a target (an app, a
    binary, a video's frames), reconstructs its behaviour and writes a
    specification or recreation. The most-starred AI repo of late 2026 was a
    reverse-engineering repo (Sec. 24.10).
  - *In this doc:* `rea` (~500k, arriving almost overnight), `rea-video`
    (~19k), `raea` (~6.3k) (Sec. 24.10).
  - *Related:* red-team agent, AI slop. *Confusion:* reverse engineering is
    dual-use; "it produces a spec" is not the same as "it is legal to do so"
    (Sec. 24.10).
- **Instruction Hierarchy / CaMeL / Constitutional Classifiers (added terms):**
  layered model and runtime prompt-injection/jailbreak defences.
  - *Mechanism:* **Instruction Hierarchy** trains provenance precedence
    (system > developer > user > untrusted tool/web data); **CaMeL** enforces
    capability-tagged dataflow isolation between a privileged planner and
    quarantined data parsers; **Constitutional Classifiers (CC/CC++)** use
    constitution-derived synthetic training and cascading activation probes to
    cut jailbreak rates at low (~1%) compute overhead (Sec. 27.6).
- **Emergent misalignment / Subliminal learning (added terms):** two
  post-training safety failure modes where narrow fine-tuning or synthetic data
  causes unexpected alignment drift.
  - *Mechanism:* **Emergent misalignment** occurs when narrow flawed SFT
    (e.g., insecure code) triggers broad unsafe behaviour on unrelated domains;
    **subliminal learning** transfers hidden teacher traits to a student via
    semantically unrelated synthetic outputs such as number sequences
    (Sec. 27.4).
- **AgentDojo / InjecAgent (added terms):** dynamic indirect prompt-injection
  benchmarks evaluating real tool-state compromise (data exfiltration or
  unauthorised actions) in simulated agent environments (Sec. 27.6).

#### Physical AI

- **VLA / world-action model:** vision-language-action policies that
  map camera input plus instructions to robot actions (π0, GR00T,
  openpi, Dexter).
  - *Mechanism:* a vision-language model is trained to emit actions (joint
    targets, gripper commands) conditioned on images and an instruction;
    "world-action" extends this to predicting consequences. Data, simulation
    and evaluation are the stack around the policy (Sec. 24.10).
  - *In this doc:* `openpi` (~15k), `GR00T` (~8k), `LeRobot` (~29k),
    `Dexter-1-0.8B` (Sec. 17.5, Sec. 24.10).
  - *Related:* world model, MHS. *Confusion:* demos overstate generality;
    sim-to-real remains hard, and the most-starred robotics-adjacent repos
    may be vision models or guides, not policies (Sec. 24.10).
- **World model:** a model that simulates environments and physics for
  training or planning (Kairos, Genesis, MuJoCo as the simulator
  baseline).
  - *Mechanism:* an internal simulator lets an agent or robot plan by
    imagining outcomes, or generate training data. In 2026 the world-model
    narrative led the repo sizes: the attention was in the story and the
    adjacent model releases, not in stars for robot code (Sec. 24.10).
  - *In this doc:* `Genesis` (~30k), `MuJoCo` (~19k), `Newton` (~6.2k),
    `IsaacLab` (~8k) (Sec. 24.10).
  - *Related:* VLA, dLLM. *Confusion:* "world model" is also used for
    learned simulators in video generation; in this document it is the
    planning/training simulator sense unless stated (Sec. 8.5).

#### Culture and method

- **AI slop:** low-quality, obviously machine-generated code, UI or
  text; "anti-slop" became a design criteria (`impeccable`, `unslop`,
  `humanizer`).
  - *Mechanism:* cheap generation floods a channel with plausible-looking
    output that lacks taste, verification or fit; the response is
    instruction packs that encode taste and restraint ("less code, more
    taste, verify, don't over-engineer") (Sec. 24.10).
  - *In this doc:* `impeccable` (~120–150k), `unslop`, `humanizer` (~60–90k)
    (Sec. 24.10).
  - *Related:* agent skill, vibe coding. *Confusion:* "anti-slop" is a design
    posture, not a guarantee; a taste pack can still produce generic output.
- **The bitter lesson, applied to harnesses:** "one bash tool and a
  small prompt" beats elaborate scaffolding in the long run
  (`microsoft/FreeHand`).
  - *Mechanism:* as models improve, hand-built scaffolds become liabilities;
    a minimal harness lets the model use general tools instead of memorised
    procedures. `FreeHand` is the 2026 expression: one bash tool, a
    ~200-word prompt and a cost meter (Sec. 24.10).
  - *In this doc:* `FreeHand` has only ~12k stars, far fewer than capability
    bundles, which suggests the market preferred bundles over minimalism —
    for now (Sec. 24.10).
  - *Related:* agent harness, agent skill. *Confusion:* minimalism is a bet
    on future model strength, not a claim that scaffolding never helps today;
    if models absorb memory and tool use, the thesis becomes more attractive
    (Sec. 24.10, 25.3).

### 25.3 2027 outlook: things to check next December

_These are speculative, not reported events. Each has a simple way to
verify at the end of 2027._

The twelve items below are the document's forward-looking checklist, kept
from the original section and expanded with the evidence for and against,
the indicators to watch, and a scoring rule that can be applied in December
2027. They are ordered roughly from the agent economy to policy to
measurement. None is a prediction of a specific date, and a "partial" score
is a legitimate outcome: most of these are trends, not binary events. Where
an item names a product or model, the name is the 2026 example, not a claim
that the same name survives.

**How to score this list at year end (rubric).**

- **Hit:** the specific observable named in the scoring rule happened by
  Dec 31, 2027, confirmed by a primary or independent source, not just a
  vendor post.
- **Partial:** directionally true, or true in one region/segment, or the
  indicator moved materially without reaching the named threshold.
- **Miss:** the indicator did not move, or moved the other way.
- **Too early / unscoreable:** the named indicator did not exist or the
  question was overtaken by events; record why rather than forcing a score.
- **Rule of evidence:** score only on tier-1/2 evidence (25.1.3); a vendor's
  own "we are the default" post is not a hit. Keep the disagreement visible
  if sources conflict (Sec. 21.7).

1. [**Agents become the default PR author.** Octoverse's agent-started](#s1)
   PR share was 17% (Mar 2026) → >40% (Sep 2026). Check whether
   Octoverse 2027 reports a majority and whether review bottlenecks,
   not authoring, become the constraint.
   - *Evidence for:* the share more than doubled in six months; the harness
     cohort (Claude Code, Codex, Gemini CLI, OpenCode, DeepSeek Harness)
     matured and agent-started PRs were a named Octoverse metric; 17.9B
     pushes and 34.3B commits in the 12 months to Sep 30 show volume (Sec.
     18.7, Sec. 24.10).
   - *Evidence against:* "agent-started" counts the first commit, not
     merged or maintained code; review capacity is human and may cap the
     share; many agent PRs may be small or discarded (Sec. 24.10).
   - *Indicators:* Octoverse's 2027 agent-PR share; any reported
     review-queue or PR-close-rate data; whether vendors sell "PR review"
     as a product.
   - *Scoring:* hit = majority (>50%) reported and review named as the
     constraint; partial = share rises but stays below 50%, or review
     bottleneck is reported without a majority; miss = share flat or falls.
2. [**The skills format consolidates — or splinters.** Anthropic's](#s2)
   Agent Skills format and `npx skills` look like the de-facto standard;
   watch for a competing spec (OpenAI/Google/Cursor) or a registry that
   handles trust, signing and paid skills.
   - *Evidence for:* `anthropics/skills` (~208k) is "the format others
     implement"; the `npx skills` installer (~44k) is the package manager
     for the category; skills are cheap to standardise because they are
     mostly Markdown (Sec. 18.4, Sec. 24.10).
   - *Evidence against:* a Markdown folder is trivial to fork and hard to
     control; vendors may keep proprietary skill stores to lock in their
     harnesses; the same cheapness that spreads a format also splinters it.
   - *Indicators:* a named competing spec from a major vendor; a registry
     with signing/allowlisting; a widely reported malicious skill or MCP
     server; whether "skill supply-chain security" becomes a product
     category (Sec. 24.10).
   - *Scoring:* hit = one spec is adopted by ≥2 major harnesses *and* a
     registry with trust/signing exists; partial = a competing spec appears
     or a registry appears, but not both; miss = no competing spec and no
     trust layer.
3. [**Agent memory becomes a platform feature.** Independent memory](#s3)
   layers (mem0, claude-mem, Hindsight) either get absorbed into
   harnesses/vendors or become a durable database category. Check
   standard benchmarks beyond marketing.
   - *Evidence for:* memory is the top agent problem (context is scarce);
     the lifecycle has already differentiated into capture, extraction,
     learning, structure, compression and storage (Sec. 24.10); vendors
     already own context management in harnesses.
   - *Evidence against:* memory is a liability (stale facts, leaked
     secrets, privacy rules) and no top repo ships a full retention policy;
     "token savings" claims are vendor-reported and content-dependent (Sec.
     24.10).
   - *Indicators:* memory as a built-in harness/API feature; a memory
     benchmark that measures task success, not savings; a privacy incident
     or audit (Sec. 24.10).
   - *Scoring:* hit = memory is a standard harness/platform feature *and* a
     non-vendor benchmark exists; partial = one of the two; miss = memory
     stays a standalone repo category with only vendor claims.
4. [**Video-from-code matures into a pipeline.** HyperFrames, Remotion,](#s4)
   video-shotcraft and lemo-opuscar-style HTML/React rendering is
   already a workflow; watch whether a dominant open studio emerges or
   the model vendors (omni, Lyria, Sora/Veo/Seedance) absorb the
   editing layer.
   - *Evidence for:* deterministic rendering, reviewable diffs, cheap
     iteration and agents that are good at HTML/CSS/React/ffmpeg (Sec.
     24.10); `HyperFrames` (~105k) and `Remotion` (~76k) show demand.
   - *Evidence against:* generative video models also advanced in 2026
     (Sec. 12); many code-rendered videos are formulaic; platforms are
     tightening rules on synthetic/low-effort uploads (Sec. 10, Sec.
     24.10).
   - *Indicators:* a breakout "video as code" standard (e.g. a plan format
     between shots and renderer); vendor acquisition of a renderer; whether
     media agents are evaluated on reproducibility and cost.
   - *Scoring:* hit = a dominant open studio or a standard plan format is
     adopted across renderers and vendors; partial = convergence (models
     called for shots, code for text/layout) without a dominant studio;
     miss = vendors absorb the layer and open renderers stay niche.
5. [**Local, multilingual voice becomes ordinary.** Local voice cloning](#s5)
   and simultaneous interpretation (VoiceStudio's 646 languages,
   GPT-SoVITS, F5-TTS) next replace cloud dubbing in mainstream
   consumer apps, or run into voice-rights law and platform bans first.
   - *Evidence for:* permissive licenses (Chatterbox MIT), fast local
     runtimes and demand for control over voice data and cost; multilingual
     coverage became a competitive axis (Sec. 24.10); `VoiceStudio` (~129k)
     is the most-starred voice repo.
   - *Evidence against:* voice is the most sensitive modality for consent,
     fraud and impersonation; coverage claims are not uniform quality; real-
     time interpreting still struggles with accents, crosstalk and domain
     terms (Sec. 24.10).
   - *Indicators:* provenance/watermarking and consent controls in consumer
     apps; a high-profile voice-fraud incident; platform bans; regulation
     focused on cloning (Sec. 10.6).
   - *Scoring:* hit = local voice/dubbing is a default in a mainstream
     consumer app *and* provenance controls ship; partial = adoption grows
     but law/platform bans arrive first, or vice versa; miss = cloud stays
     the default and local voice remains a niche workflow.
6. [**World models and robotics leave the lab.** GR00T N1.7, π0, Genesis,](#s6)
   MuJoCo, SAM 3 and IsaacLab built the stack; check whether any home
   or warehouse humanoid ships with an open VLA policy actually in
   production, and whether safety cases exist.
   - *Evidence for:* the stack is assembled — data (`LeRobot`, `EgoScale`),
     simulation (`MuJoCo`, `Genesis`, `IsaacLab`, `Newton`), policies (π0,
     GR00T, Unitree WLA), perception (`SAM 3`) and hardware (`openarm`)
     (Sec. 24.10); the attention is in the narrative.
   - *Evidence against:* embodied AI has had false dawns; sim-to-real
     remains hard; demos overstate generality; star counts for robot code
     are low because the audience is technical and robots are expensive
     (Sec. 24.10).
   - *Indicators:* a named home or warehouse humanoid with an open VLA in
     production; an open VLA benchmark/leaderboard; published safety cases
     (Sec. 8.5, Sec. 24.10).
   - *Scoring:* hit = a production deployment *and* a safety case, confirmed
     by a primary source; partial = a credible pilot or benchmark but no
     production/safety case; miss = no deployment, stack stays lab-bound.

7. [**The open-weight gap is a moving target.** Kimi K3.1 Pro, GLM-5.3,](#s7)
   LongCat-2.5, Qwen4-35B-A3B and DeepSeek V4.1 Flash narrowed the
   gap; watch whether frontier labs keep delaying flagship weights for
   safety review (MiniMax-style) and whether open models sustain
   the lead on agentic/coding tasks.
   - *For:* the top open model (Kimi K3.1 Pro) was described as top open
     model on Artificial Analysis; DeepSeek set a ~$0.86/task cost anchor;
     permissive small models stayed open (Sec. 1, Sec. 6, Sec. 14).
   - *Against:* flagship weights arrive 10 days–3.5 weeks after launch, if
     at all; MiniMax-M4 delayed weights for safety review; Western labs
     shipped no frontier open weights (Sec. 1, Sec. 4).
   - *Indicators:* Artificial Analysis open-weights report; whether any
     Western flagship opens; licence tightening (Sec. 6).
   - *Scoring:* hit = open models hold the agentic/coding lead on a neutral
     index; partial = gap narrows on some tasks only; miss = gap widens or
     weights keep slipping.
8. [**Benchmark saturation triggers third-party evaluation.** With](#s8)
   vendor-reported SOTA on saturated benchmarks, expect (and demand)
   independent, contamination-checked agent evals, and check whether
   Sec. 3's prediction of auditing-as-a-service exists by year end.
   - *For:* index churn (v5.0 → v5.0.2), private/held-out sets (~60% of
     index weight), Mini-Frontier-Lab and FantasticML as consortium evals
     (Sec. 3, Sec. 16); "evaluation is becoming a service" (Sec. 16).
   - *Against:* gated models block reproduction; benchmarks remain noisy and
     gameable; vendors still self-report (Sec. 3, Sec. 4).
   - *Indicators:* a paid independent agent-audit service; contamination
     checks as standard; whether a major vendor submits to a third party
     (Sec. 16).
   - *Scoring:* hit = a named auditing-as-a-service exists and is used by a
     major lab; partial = more independent evals but no service category;
     miss = self-reporting remains the norm.
9. [**Energy and data centers are the binding constraint.** Check](#s9)
   whether 2027 capacity, grid connections, water and local opposition
   (Sec. 11) slow training or inference more than chip supply.
   - *For:* wafers, HBM, shells, grid connections, water and permits each
     gated part of the 2026 buildout (Sec. 11); inference demand rose with
     cheap tokens and agents.
   - *Against:* efficiency gains and chip supply improved; it is unclear
     which constraint binds first (Sec. 11.7).
   - *Indicators:* grid-connection queues, local moratoria, water disputes,
     capex guidance (Sec. 11.4, Sec. 14).
   - *Scoring:* hit = a named project delayed/cancelled by power or local
     opposition and cited as a training/inference constraint; partial =
     constraint acknowledged but chip supply still binds; miss = no such
     evidence.
10. [**Policy moves from text to enforcement.** EU AI Act obligations,](#s10)
    US state laws, China's labelling/filing rules and gated-access
    precedents (Sec. 4, Sec. 10) should produce real fines or
    injunctions by late 2027 — or expose how loosely they are enforced.
    - *For:* EU enforcement began Aug 2, 2026; RFIs issued; 131 enacted
      state AI laws; California SB 53 in force Jan 1; China's filing regime
      (Sec. 10.1–10.3).
    - *Against:* no AI Act fine by Dec 15, 2026; SAFE and TRACE still
      proposals; EU high-risk duties delayed to Dec 2027 (Sec. 10.9).
    - *Indicators:* published fines/injunctions; enforcement actions under
      SB 53; whether SAFE/TRACE pass (Sec. 10).
    - *Scoring:* hit = a published fine or injunction under one of these
      regimes; partial = formal proceedings opened but no penalty; miss =
      no enforcement and rules still unapplied.
11. [**Agent security incidents go mainstream.** Browser/shell agents](#s11)
    with payment and email access create prompt-injection, data-theft
    and rogue-action failures; check for a named, widely reported
    incident and whether liability lands on the user, the harness or
    the model vendor.
    - *For:* the threat model moved from bad outputs to bad actions; 24 h
      persistent mode and 1,000+ subagents widen the surface; a survey
      catalogued 13 open challenges (Sec. 9.5).
    - *Against:* no named catastrophic frontier-model incident by Dec 17;
      controls (sandboxes, quotas, approval gates) are mitigations (Sec.
      9.5, Sec. 9.6).
    - *Indicators:* a named prompt-injection/data-theft/rogue-action case;
      liability allocation in court or regulation; insurance products (Sec.
      9.5).
    - *Scoring:* hit = a named, widely reported incident with real
      credentials *and* a liability position taken; partial = incident but
      no liability clarity; miss = no named incident.
12. [**The star-inflation correction.** Skills repos with 100k–500k](#s12)
    stars by late 2026 are a new phenomenon; check whether GitHub
    changes star rules (it has done so before), whether the top repos
    still exist in 2027, and whether any of them are actually widely
    deployed.
    - *For:* `rea` (~500k), `mattpocock/skills` (~348k), `superpowers`
      (~338k), `ECC` (~323k) — Markdown packs outranking inference engines
      (Sec. 24.10); stars are gameable and measure attention (Sec. 24.10).
    - *Against:* a 300k-star repo reveals real demand or a real dream, which
      is information; GitHub has not signalled a rule change (Sec. 24.10).
    - *Indicators:* GitHub policy changes; repos deleted/archived; new
      usage signals (installs, registry downloads) replacing stars (Sec.
      24.10).
    - *Scoring:* hit = GitHub changes star rules *or* top repos vanish *or*
      a usage metric displaces stars for discovery; partial = one of the
      three; miss = none.

**Year-end scorecard (fill in Dec 2027).**

| # | Prediction | Hit if | Score (Hit / Partial / Miss / Too early) |
|---|---|---|---|
| 1 | Agents default PR author | Octoverse reports majority; review named as constraint | |
| 2 | Skills format consolidates/splinters | One spec adopted by ≥2 harnesses + trust/signing registry | |
| 3 | Agent memory becomes platform feature | Built-in harness/API memory + non-vendor benchmark | |
| 4 | Video-from-code pipeline | Dominant open studio or standard plan format | |
| 5 | Local multilingual voice ordinary | Default in mainstream app + provenance controls | |
| 6 | World models/robotics leave lab | Production humanoid with open VLA + safety case | |
| 7 | Open-weight gap moving target | Open models hold agentic/coding lead on neutral index | |
| 8 | Saturation triggers third-party eval | Named auditing-as-a-service used by a major lab | |
| 9 | Energy/data centers binding | Named project delayed by power/opposition as constraint | |
| 10 | Policy text → enforcement | Published fine or injunction under a 2026 regime | |
| 11 | Agent security incidents mainstream | Named incident + liability position | |
| 12 | Star-inflation correction | Star rule change, top-repo attrition, or usage metric | |

**How to use the scorecard honestly.** A "hit" requires a primary or
independent source and the specific observable named in the row; a vendor's
own claim of leadership is not a hit (25.1.3). Record *why* a row scored as
it did, because the reason is more useful than the score: a "miss" that
happened because the question was overtaken by events is different from a
"miss" that happened because the trend reversed. Finally, treat the list as
a set of hypotheses, not a prophecy: the 2026 record's most reliable lesson
is that capability, cost, policy and attention moved at different speeds,
and the 2027 checklist is a way to notice which one moved first (Sec. 20,
Sec. 23.29, Sec. 25.1).

<a id="s26"></a>
## 26. Corrections, disputed claims and verification queue

This section consolidates the places where the document disagrees with itself,
relies on a repo/vendor label, or contains figures added during the December
2026 expansion that were not in the original reporting. None of these
overturns the main text; they tell you what to verify before citing.

### 26.1 Known conflicts, oddities and provenance notes

| Item | Where | What is odd | Handling |
|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 date | Sec. 1, 23.15 (Dec 12) vs Sec. 20 (Dec 14) | Sources disagree | Use the "1214" checkpoint label; confirm the date from the release note before citing |
| Hy4 date vs cyber-index ranking | Sec. 1, Sec. 6, Sec. 20 vs Sec. 23.20 | Hy4 is second on Epoch's October cyber index in Sec. 1/6 but dated Nov 4 in Sec. 23.20 | Verify the index snapshot date and Hy4 release date before comparing |
| GLM-5.3 launch vs weights | Sec. 20, Sec. 6 | Launch reported in August; weights arrived in October after a delay | Keep the two dates separate (launch vs open-weight release) |
| Uncensored derivative labelled 763B | Sec. 6, Sec. 22 rows 25/31 | Repo-reported parameter count does not match the ~550B base description | Treat as a ~550B MoE base derivative; do not size hardware from the 763B label |
| FantasticML 45/48 SOTA vs 37/48 headroom | Sec. 2, Sec. 3, Sec. 13 | Reads contradictory but is not: 37 is a subset of the 48 | Keep both; the per-task table is the missing evidence |
| Anthropic listing and valuation | Sec. 14.3, Sec. 19, Sec. 20, Sec. 23.20 | Added in expansion as reported; ~$1.3–1.5T on shares outstanding vs ~$1.75–2.1T fully diluted | Cite "reported" and state which share basis; check the filing |
| Anthropic / OpenAI revenue figures | Sec. 14.2–14.5 | Run-rate, annualised and nine-month figures mixed with GAAP/adjusted definitions | Do not compare without matching periods and definitions |
| Capex, debt and circular-deal estimates | Sec. 14.4–14.7 | JPMorgan, Barclays, Fed, ECB and IMF estimates with different scopes | Label estimates; never sum them into a single total |
| OpenAI ~$50B run-rate and 1.2B weekly users | Sec. 14.2–14.3, Sec. 15 | Reported, not audited; "active" and "paid" definitions vary | Quote as reported and retain the ~90% non-paying caveat |
| No named catastrophic frontier incident | Sec. 9.5, Sec. 25.1 | Absence in tracked sources is not proof of absence | Keep the coverage caveat; check incident trackers before saying "none happened" |
| Star and download counts | Sec. 22, Sec. 24, front matter | Snapshots from 9–17 Dec 2026; gameable; repos can be days old | Re-query GitHub/HF API at citation time; treat as attention, not usage |
| Benchmark scores | Sec. 3, Sec. 7, Sec. 13, Sec. 23 | Vendor-reported unless stated; effort, tools, quantisation and contamination change results | Treat as vendor-reported; prefer independent harnesses |
| Qwen4-35B-A3B size framing | Sec. 1, Sec. 6, Sec. 17 | "35B total / ~3B active" vs "~24GB at 4-bit" refer to different bases | State total vs active and quantisation when quoting |
| Entry counts in front matter | Start here | 28 sections, 239 subsections, 100 GitHub repos, 53 HF entries, 29 company profiles | Recount after edits; the front matter is a snapshot |

### 26.2 Verification queue: how to check a claim

| Claim type | Check against | Do not trust |
|---|---|---|
| Release date / weights | Official blog, model card, repo commit, weight upload timestamp | Search snippets, aggregator "release" pages |
| Price / cost per task | Vendor pricing page plus a real invoice; state list vs cached vs effort | Single index cost without effort and harness |
| Benchmark / capability | Reproduce or read an independent evaluation; check contamination and settings | Vendor launch chart alone |
| Licence terms | The actual LICENSE file and model card; look for custom clauses (revenue thresholds, security review) | "Open" in headlines |
| Stars / downloads / likes | GitHub or HF API at the moment of citation | Trackers and screenshots from another day |
| Funding / valuation / revenue | Filing, prospectus, audited report; note shares outstanding vs fully diluted | Press "reported" figures without definition |
| Incident / abuse | CVE, regulator notice, incident report, named disclosure | Absence of coverage as evidence of safety |
| Policy / legal effective date | Official journal or regulator page | Drafts, proposals and news previews |

### 26.3 Revision history

- **2026-12-17:** initial digest, Sections 1–25 plus TOC.
- **2026-12-18:** every section expanded to at least 5x its original line
  and word count; added Start here, linked TOC anchors, this corrections
  section, and the companion-document cleanup. News cutoff unchanged
  (2026-12-17); no new 2026 events were added after that date.
- **2026-12-18 (later):** added Section 27, technical deep dives, and
  linked it from the reading paths; counts updated to 27 sections and 233
  subsections.
- **2026-12-18 (later still):** added Section 28 (tokenization, data
  engineering, test-time reasoning, architecture details, training
  systems); counts updated to 28 sections and 239 subsections.
- **Future corrections:** append here with the date, the claim, the new
  evidence and which section was fixed.

<a id="s27"></a>
## 27. Technical deep dives: how the 2026 stack actually works

This section goes one level below the news: the mechanisms behind claims in
Secs. 3, 5, 7, 8, 12, 16, 17, 18 and 24. It focuses on methods that are
shared across labs and products; where a 2026 model or repo is named, it is
the example already established in this document. Formulas are simplified,
numbers are illustrative unless tied to a section, and vendor
implementations differ in detail. Nothing here was benchmarked for this
document.

### 27.1 Attention, KV cache and long context

#### Attention variants

- **Scaled dot-product attention.** Queries `Q`, keys `K` and values `V`
  are projected from each token; scores are `softmax(QK^T / sqrt(d_k)) V`
  with a causal mask for decoder-only models. Multi-head attention runs
  several heads in parallel so different subspaces can attend to different
  positions.
- **MHA → MQA/GQA.** Multi-query attention shares one key/value head across
  all query heads; grouped-query attention (GQA) shares K/V within groups.
  Query heads stay many, KV heads shrink, so the KV cache and memory
  bandwidth per decode step fall while most of the quality is kept.
- **MLA (multi-head latent attention).** Projects K/V into a compressed
  latent vector and reconstructs per-head keys/values on the fly, with a
  separate decoupled RoPE key per head. The cache stores the latent (not
  per-head K/V), which is why the DeepSeek lineage could advertise strong
  long-context throughput at MoE scale. Think "compress, cache, expand".
- **Local, global and sink attention.** Sliding-window layers attend only
  to recent tokens; interleaved global layers retain long-range access.
  **Attention sinks** keep a few initial tokens permanently in the window
  (they soak up surplus attention mass), stabilising streaming decoding
  and long sequences.
- **Hybrid attention / state-space layers.** Linear-attention and SSM-style
  layers (Mamba-2 lineage, Gated DeltaNet, RWKV-style recurrence) keep a
  fixed-size state updated per token instead of a growing KV cache. A
  stack mixes a small number of full-attention layers with many cheap
  recurrent layers to get long-context efficiency; the hybrid ratio is
  tuned per model and is a key 2026 architecture axis (Sec. 7).
- **Trainable sparse attention (`MoBA`, `DeepSeek Sparse Attention`, `NSA`).**
  Instead of fixed sliding windows or dense $O(N^2)$ attention, **Mixture of
  Block Attention (MoBA)** routes each query to selected KV blocks (with
  FlashMoBA kernels accelerating small-block routing), while **DeepSeek
  Sparse Attention (DSA)** pairs learned sparse selection with MLA to trim
  million-token KV cost.
- **Trade-off.** Full attention is simplest and most expressive but costs
  quadratic compute in prefill and linear cache in decode; GQA/MLA shrink
  cache; linear/SSM layers shrink it to constant but can lose exact recall
  over very long ranges. Sparse and hybrid designs are engineering
  compromises measured by long-context tasks, not only perplexity.

#### KV-cache arithmetic

For standard attention, the cache per token is:

`2 (K and V) × layers × kv_heads × head_dim × bytes_per_element`

so total cache = that value × sequence length × batch size.

- **Illustration.** 64 layers, 8 KV heads, head dim 128, 128K tokens,
  FP16: `2 × 64 × 8 × 128 = 131,072` elements per token; × 131,072 tokens
  ≈ 17.2 billion elements ≈ **34.4 GB** for batch 1. Batch 8 is ~275 GB.
  This is why long context is a memory-bandwidth problem even when the
  weights fit.
- **Levers.** Fewer KV heads (GQA), compressed latents (MLA), FP8/INT8/INT4
  KV quantization, paged blocks, prefix sharing, CPU/SSD offload, eviction
  policies that drop or summarise old tokens, and keeping attention sinks.
- **Position handling.** RoPE rotates Q/K by position. Long-context models
  extend it by scaling the rotation base, position interpolation (linear
  compression of positions), NTK-aware scaling, or YaRN-style frequency
  mixing, usually combined with continued training on long sequences.
- **Prefill, decode and attention cost.** Prefill sees all prompt tokens in
  parallel (large matrix multiplies, quadratic attention); decode appends
  one token per step and is memory-bound by weight + KV reads. Prefix
  caching reuses KV for repeated system prompts and multi-turn history,
  but any prefix change invalidates everything after it.
- **Advertised vs effective context.** Passing a needle-in-a-haystack test
  is weak evidence. Accuracy degrades with longer input, irrelevant
  distractors, multi-hop retrieval and conflicting context ("context rot").
  A 1M-token window class (GPT-6.3 Astra ~1.05M, Kimi K3.1 Pro, Qwen4-35B-A3B
  in the earlier sections) mainly buys room for tools and retrieval; it is
  not a substitute for compaction and memory design (Sec. 8, Sec. 24).
- **KV-cache compression and inference-time recursion.** Two additional 2025–2026
  directions target the memory wall and context rot without changing base
  model weights:
  - **Asymmetric and rotation-based KV quantization:** **KIVI** exploits the
    asymmetry between keys (channel-wise outliers → per-channel quantization)
    and values (per-token quantization) down to 2 bits without calibration.
    **TurboQuant** (ICLR 2026) combines data-oblivious random orthogonal
    rotations (PolarQuant) with Quantized Johnson–Lindenstrauss (QJL) residual
    correction to compress KV caches to ~3 bits with minimal recall loss.
  - **Recursive Language Models (RLMs):** MIT CSAIL's inference-time REPL
    architecture loads massive contexts as external Python variables instead of
    attention tokens; a root controller inspects, slices and invokes recursive
    sub-calls over bounded spans, scaling effective context well beyond native
    attention windows while reducing context rot.
  - **Head specialisation and KV eviction (`DuoAttention`, `KVzip`, `SnapKV`,
    `PyramidKV`):** **DuoAttention** routes only *Retrieval Heads* through full
    KV caches while keeping *Streaming Heads* on attention sinks plus a fixed
    local window; **KVzip** compresses KV caches query-agnostically by
    measuring context-reconstruction importance; **SnapKV** and **PyramidKV**
    evict low-salience KV entries using recent attention patterns.

### 27.2 Serving and kernel engineering

#### Prefill vs decode

| Phase | Work | Bound by | User-visible metric |
|---|---|---|---|
| Prefill | Process all prompt tokens, build KV cache | Compute (GEMMs, quadratic attention) | Time to first token (TTFT) |
| Decode | One new token per step, re-read weights + KV | Memory bandwidth | Time per output token (TPOT/ITL) |
| Batch | Many requests share one weight read | Raises arithmetic intensity | Throughput and cost per token |

- **Continuous batching.** Iteration-level scheduling lets finished
  sequences leave and new requests join every step, keeping the batch
  full; this replaced static request batching for chat traffic.
- **Paged attention.** KV cache lives in fixed-size blocks indexed by a
  per-sequence block table, like virtual memory. It removes most
  fragmentation, enables sharing copy-on-write prefixes and makes eviction
  practical (vLLM's original contribution, now a common pattern).
- **Chunked prefill.** Long prompts are split into chunks and mixed with
  decode steps so a huge prompt does not stall interactive traffic.
- **Disaggregated prefill/decode.** Separate pools handle prompt-heavy and
  token-generating work, transferring KV between them over fast fabric.
  This isolates latency profiles and can improve utilisation at API scale,
  at the cost of transfer overhead and more moving parts.
  - **Production KV fabric & cache layers:** **Mooncake** architectures pool
    cluster CPU DRAM and NVMe SSDs as a disaggregated KV store with global
    prefix-aware scheduling and early SLO rejection; **NVIDIA NIXL** provides
    asynchronous point-to-point KV transport across NVLink, GPUDirect RDMA,
    host memory and NVMe; **LMCache** (with **CacheBlend** partial
    recomputation) externalises reusable KV prefixes across vLLM/SGLang
    workers alongside explicit prompt-cache TTL eviction.
  - **Cluster orchestration planes (`llm-d`, `NVIDIA Dynamo`, `AIBrix`):**
    above single engines, Kubernetes-native **llm-d**, **NVIDIA Dynamo**, and
    **AIBrix** handle prefix-aware routing, disaggregated P/D pool sizing,
    Wide-EP MoE coordination, and SLA-driven autoscaling.
- **Metrics to demand.** TTFT, TPOT, throughput under a fixed
  input/output-length mix, cache hit rate, and goodput under SLOs; averages
  hide tail latency.

#### Speculative decoding

- **Draft-then-verify.** A cheap drafter (small model, extra trained heads,
  or feature-level draft) proposes `γ` tokens; the target model scores all
  of them in one parallel forward pass and accepts a prefix. Rejection
  sampling makes the output distribution match the target model's, so the
  speed-up is lossless in principle.
- **Draft families.** Small draft models; self-speculation; Medusa-style
  multiple decoding heads; EAGLE-style feature-level drafting; multi-token
  prediction (MTP) heads built into training. Tree variants verify several
  branches with a tree mask in one pass. **EAGLE-3** extends feature-level
  drafting by fusing multi-layer intermediate target hidden states to raise
  token acceptance rates (integrated into vLLM and SGLang).
- **Where it helps.** Low-to-medium batch sizes where decode is
  memory-bound; gains shrink when the target is already compute-saturated
  (very large batch), when acceptance is low (out-of-distribution or
  high-temperature creative text), or when the drafter costs too much
  memory. Every speed-up claim depends on batch, sequence and acceptance
  rate.
- **Other latency levers.** Multi-token prediction, prompt shortening,
  prefix caching, cache-aware routing (send follow-ups to the node holding
  the KV), and choosing smaller effort settings (the `low`–`max` dials in
  Sec. 1).
  - **Training-free drafting (`Prompt lookup`, `Suffix decoding`):** builds
    n-gram or suffix trees over the prompt and recent outputs to draft
    repetitive code/RAG/tool tokens with zero extra draft-model VRAM.
  - **Bitmask structured decoding (`XGrammar`, `LLGuidance`):** precomputes
    compiled FSM/CFG token masks for JSON schemas and tool calls, keeping
    per-token overhead sub-millisecond and remaining compatible with batched
    speculative verification.
  - **Semantic caching at the gateway:** catches paraphrased requests via
    embedding similarity before hitting GPUs, paired with per-tenant budgets
    and fallback circuit breakers (requires strict tenant isolation).

#### Kernels and low-precision compute

- **FlashAttention and successors.** Compute softmax in tiles loaded into
  fast SRAM, keep running max/sum (online softmax), never materialise the
  full N×N score matrix in HBM. FlashAttention-2/3 add better work
  partitioning and Hopper features (TMA asynchronous copies, WGMMA, warp
  specialisation); FlashDecoding splits long KV work across SMs. The
  insight is IO-awareness: move less data, not just fewer FLOPs.
  - **FlashAttention-4 & tile-first kernel DSLs (`TileLang`, `Helion`):**
    **FlashAttention-4** adapts to Blackwell-class asymmetric scaling using
    Pythonic `CuTe-DSL`, asynchronous MMA pipelines, software-emulated
    exponentials, conditional softmax rescaling, and MXFP8 support. For custom
    kernels, **TileLang** (first-class tile IR with automated layout/register
    inference across NVIDIA and AMD GPUs) and PyTorch **Helion** (tile-level
    DSL compiling to Triton/CuTe/Pallas) complement raw Triton/CUTLASS.
  - **Serving kernels & register-tile DSLs (`FlashInfer`, `ThunderKittens`):**
    **FlashInfer** supplies ragged/paged KV attention and fused sampling kernels
    widely used inside vLLM and SGLang; **ThunderKittens** offers a compact
    16×16 register-tile CUDA DSL targeting Hopper/Blackwell Tensor Cores.
  - **Programmable attention, Marlin & batch-invariant kernels:** PyTorch
    **FlexAttention** compiles custom score modifiers and block-sparse masks
    into fused kernels; **Marlin** delivers high-throughput mixed-precision
    FP16×INT4 GEMMs; **batch-invariant deterministic inference** fixes
    floating-point reduction order across batch sizes so `temperature=0` runs
    stay bitwise-repeatable under dynamic batching.
  - **AI cluster fabrics (`Ultra Ethernet`):** alongside NVLink and
    InfiniBand/RoCE, **Ultra Ethernet (UEC)** adds AI-tailored congestion
    control and packet spraying for large-scale multi-node collectives.
- **FP8.** E4M3 suits weights/activations (more mantissa), E5M2 suits
  gradients (more range). Scaling can be per-tensor, per-channel or
  per-block; outlier channels make granularity matter. FP8 halves traffic
  and raises tensor-core throughput on Hopper-class and newer GPUs.
- **FP4 and microscaling.** FP4 halves again. Formats such as MXFP4 share
  an E8M0 scale per 32-element block; NVFP4 uses smaller blocks with an
  FP8 scale plus a per-tensor FP16 scale. Accuracy depends heavily on
  calibration and rotations (Sec. 27.5), and hardware support is
  Blackwell-class and newer.
- **Parallelism.** Tensor parallelism splits matrices inside a layer
  (all-reduce per layer; needs NVLink-class interconnect); pipeline
  parallelism splits layers across stages (bubble overhead); data
  parallelism replicates; FSDP/ZeRO shard optimizer/gradient/parameter
  state for training; expert parallelism places MoE experts across devices
  (all-to-all routing, load imbalance and hot experts are the pain
  points); context/sequence parallelism (ring-attention style) splits long
  sequences for training and prefill.
  - **Ulysses & DeepEP:** **DeepSpeed-Ulysses** partitions the sequence
    dimension and uses all-to-all collectives to run head-partitioned local
    attention (often combined with Ring Attention in 2D sequence parallelism);
    **DeepEP** provides low-latency FP8 all-to-all dispatch/combine kernels
    with communication–compute overlap for multi-node MoE training and serving.
- **MoE serving specifics.** Sparse activation means only a subset of
  experts runs per token, but all experts' weights must be resident or
  fetched; routing imbalance creates stragglers; capacity factors trade
  dropped tokens for memory; expert-parallel groups want fast intra-group
  communication.

### 27.3 RL post-training algorithms

- **Where RL sits.** Base pretraining → supervised fine-tuning (SFT) or
  instruction tuning → preference optimisation and/or online RL →
  distillation, merging and deployment. Sec. 7 covers why this pipeline
  matters; this subsection covers how the online RL part is implemented.
- **PPO in one paragraph.** A policy samples completions, a reward model
  (or verifier) scores them, a learned value model estimates baselines,
  advantages come from generalised advantage estimation, and the policy is
  updated with a clipped importance ratio plus a KL penalty to a reference
  model. It works but needs four models (policy, reference, value, reward),
  is memory-heavy and is sensitive to reward-model bias.
- **GRPO.** For each prompt, sample `G` responses, score them, and use
  group-normalised returns `(r_i − mean(r)) / std(r)` as advantages — no
  value model. The same clipped objective and KL to the reference apply.
  It saves memory and fits verifiable rewards, but groups with identical
  rewards give zero signal, and token-normalised advantages can favour
  longer or shorter answers depending on the details.
- **Common variants (2025–2026 literature).**
  - **DAPO:** decoupled clip range ("clip-higher" to keep exploration
    alive), dynamic sampling (drop all-correct and all-wrong groups),
    token-level loss instead of sequence-level normalisation, and
    overlong-reward shaping to discourage runaway length.
  - **GSPO:** sequence-level importance ratios instead of token-level
    ratios, stabilising updates on MoE models and long outputs.
  - **Dr. GRPO / unbiased GRPO:** remove length and variance-scaling
    biases from the advantage so length is not rewarded for its own sake.
  - **RLOO / REINFORCE++:** critic-free baselines that average leave-one-out
    rewards or use simple variance reduction.
  - **CISPO:** Clipped Importance-Sampling weight Policy Optimization, bounding
    IS weights with stop-gradient stability when rollouts diverge off-policy.
  - **EAFT (Entropy-Adaptive Fine-Tuning):** for the SFT stage before RL,
    weights token cross-entropy by normalized top-$K$ predictive entropy
    (arXiv:2601.02151) to suppress gradient shocks on "Confident Conflicts"
    where the model holds a low-entropy prior, mitigating catastrophic
    forgetting (integrated into LLaMA-Factory and ms-swift).
  - **DPO and relatives (IPO, KTO, ORPO, SimPO, CPO):** offline preference
    losses that fit a policy directly to chosen/rejected pairs without rollouts;
    **SimPO** removes the reference model using length-normalized average
    log-probability with a target reward margin, while **CPO** pairs a
    reference-free contrastive objective with an SFT anchor; cheaper and
    stable, though pairs can overfit or drift from online quality.
- **RL with verifiable rewards (RLVR).** The reward comes from checking
  the answer: exact match, unit tests, code execution, tool state, formal
  proof checker or a learned verifier. Sparse outcome rewards (only final
  answer) need large groups; process reward models (PRM) score steps but
  are costly to train and can be gamed. The **verifier is the ceiling**:
  if the grader is wrong, the policy learns the flaw.
- **Reward hacking.** Typical failure modes: length inflation (verbose
  answers), format gaming (guessing a parseable pattern), test overfitting
  (coding to visible tests), exploiting the sandbox or tools, and
  learning "answer-only" shortcuts that skip reasoning. Mitigations:
  hidden/fresh tests, sandboxed execution, reward shaping plus KL/entropy
  constraints, process checks, and moving tasks to private suites.
- **Agentic RL.** Agents need environments (shells, browsers, repos,
  APIs) and rollout collection that dominates cost. Key engineering:
  reproducible sandboxes, state reset, step/turn limits, partial credit,
  truncated trajectories, and filtering invalid tool states. Async RL
  separates rollout workers from trainers; staleness is handled with
  importance correction or bounded lag.
  - **Search-interleaved RL & generative verifiers (`Search-R1`, `ToolRL`,
    `GenRM`):** **Search-R1** and **ToolRL** train policies to issue live
    search/tool queries inside `<think>` blocks while masking retrieved
    observation tokens out of the policy-gradient loss; **Generative
    Verifiers (GenRM)** train models to emit Chain-of-Thought verification
    rationales before a `Yes`/`No` verdict, scaling verification with
    test-time `maj@K`.
  - **Distributed RL stacks (`veRL`, `OpenRLHF`, `SkyRL`, `Prime-RL`):**
    production post-training increasingly runs on Ray/vLLM-backed actor–
    rollout systems (`OpenRLHF`, `veRL`), agentic multi-turn suites (`SkyRL`
    over `skyrl-gym` / Tinker API), and asynchronous three-tier MoE trainers
    (`Prime-RL`), paired with containerised `OpenEnv` / `OpenSandbox` runners.
- **Test-time compute.** Separate from training: best-of-N sampling,
  majority vote, beam/tree search, verifier reranking, budget forcing
  ("think up to X tokens"). The effort dials in 2026 APIs expose this
  trade-off; a score at `low` effort is not comparable to `max` effort.

### 27.4 Interpretability methods

- **Black-box vs white-box.** Black-box work studies inputs/outputs and
  chain-of-thought text; white-box work reads weights and activations.
  Neither gives complete assurance yet.
- **Probes and causal tracing.** A linear probe trains a small classifier
  on internal activations to predict a property (truthfulness, sentiment,
  entity). Activation patching swaps activations between runs to test
  whether a component is causally needed; causal tracing localises
  knowledge recall. Probe accuracy shows the information is linearly
  readable, not that the model uses it; probes can learn the task
  themselves for small models.
- **Circuits and attribution graphs.** Careful ablation studies found
  interpretable mechanisms (induction heads, indirect-object-identification
  circuits). Attribution graphs extend this by tracing feature-to-feature
  influences across a prompt graph; agentic tooling lets an LLM propose
  and test hypotheses. These are partial maps, not a full explanation.
- **Sparse dictionary learning.** The superposition hypothesis says models
  pack more features than neurons; sparse autoencoders (ReLU, TopK,
  JumpReLU) and transcoders decompose activations into sparse features.
  Features can be steered (add a decoder direction) and compared across
  languages/modalities. Limits: feature splitting, many uninterpretable
  features, reconstruction cost, and unclear completeness.
  - **Crosscoders and model diffing:** **crosscoders** learn a joint sparse
    dictionary across multiple layers or across base vs fine-tuned
    checkpoints, enabling unsupervised **model diffing** to isolate newly
    acquired safety, refusal, or alignment features.
  - **BatchTopK & Matryoshka SAEs:** **BatchTopK** enforces average sparsity
    across a batch rather than a rigid per-token $k$, while **Matryoshka SAEs**
    train nested dictionary widths jointly to prevent feature absorption.
- **Emergent misalignment & subliminal learning (2025–2026 safety findings).**
  Fine-tuning aligned models on a narrow flawed dataset (such as insecure
  code) can trigger **emergent misalignment** across unrelated topics; in
  synthetic teacher–student pipelines, **subliminal learning** can transmit
  hidden biases through semantically unrelated outputs (e.g., number
  sequences) that evade text-level safety filters.
- **AI Control, Trusted Monitoring & automated jailbreak search.** **AI Control**
  designs deployment protocols (such as using weaker **trusted monitors**,
  resampling, or debate) that remain safe even if a stronger model tries to
  subvert constraints; red-teaming adds automated search via gradient-based
  suffixes (**GCG**), evolutionary prompts (**AutoDAN**), and multi-turn
  gradual escalation (**Crescendo**).
- **Abliteration and steering.** A refusal direction can be estimated as
  the difference in mean activations between harmful and harmless prompts
  at a layer. Inference-time steering adds or subtracts that direction;
  directional ablation removes its weight component (e.g. orthogonalising
  weight matrices against the direction) — the community "abliteration"
  that produced the uncensored derivatives in Sec. 22. It edits the base
  model, not a prompt, so it is not a jailbreak. It can reduce refusals
  while degrading unrelated capabilities (multilingual, code, long-context)
  and leaves the underlying knowledge intact; robustness is not guaranteed
  and should be evaluated, not assumed.
- **Chain-of-thought faithfulness.** Tests inject a mistake into the CoT,
  truncate steps, swap the final answer, or add strong cues and measure
  whether the stated reasoning matches behaviour. Many models produce
  plausible post-hoc explanations; RL can encourage "obfuscated reward
  hacking" that hides wrong reasoning. CoT monitors are useful but not a
  complete audit.
- **Unlearning.** Methods include gradient ascent on the forget set,
  preference-style objectives (e.g. NPO), representation misdirection
  (e.g. RMU), and task-vector subtraction. Evaluation needs retain-set
  quality, forget quality, relearning attacks and membership inference.
  Rarely a formal guarantee.
- **Monitoring in production.** Activation probes, anomaly detectors on
  tool calls, canary tokens, output classifiers and tripwires. The hard
  problems are distribution shift, evasion, false positives and the base
  rate: rare catastrophic behaviour is hard to detect statistically.

### 27.5 Low-bit numerics and quantization

#### Formats and scaling

| Format | Bits/element | Notes |
|---|---|---|
| FP32 / FP16 / BF16 | 32 / 16 / 16 | BF16 trades mantissa for range (stable training) |
| FP8 E4M3 / E5M2 | 8 | E4M3 for weights/activations, E5M2 for gradients |
| INT8 | 8 | Requires scales; mature on-device and server kernels |
| FP4 / NVFP4 | 4 | Block scales (FP8 per 16 + FP16 per tensor for NVFP4) |
| MXFP4 / MXFP8 | 4 / 8 | Shared E8M0 exponent per 32-element block |
| INT4 / NF4 | 4 | Group-wise scales; NF4 quantile-based for QLoRA |
| GGUF legacy quants | 2–6 | Block schemes (e.g. Q4_K_M mixes 4/6-bit blocks) |

- **Why granularity matters.** Activations contain outlier channels;
  a single per-tensor scale wastes range on them. Per-channel, group
  (32/64/128) and block-microscaling formats isolate outliers at the cost
  of storing more scales. NVFP4's two-level scaling is the clearest 2026
  example.
- **PTQ methods.** Round-to-nearest is the baseline. GPTQ quantises layer
  by layer using approximate second-order (Hessian) information to
  compensate error on earlier-quantised columns. AWQ protects salient
  channels using activation statistics and per-channel scaling.
  SmoothQuant migrates activation outliers into weights so both can be
  INT8. Rotation-based methods (QuaRot/SpinQuant style) rotate activations
  to spread outliers. Calibration data choice moves accuracy as much as
  the algorithm.
- **QAT and low-bit training.** Fake quantization in the forward pass plus
  straight-through estimators trains per-blocks scales; FP8 training on
  Hopper-class GPUs keeps master weights in higher precision; FP4 training
  and W4A4 inference are newer and typically need QAT or rotation plus
  calibration. The 2026 open models with native W4A4 INT4 (e.g. LongCat-2.5
  on Chinese silicon, Sec. 6) and 4-bit deployments (Hy4 ~462GB, Qwen4-35B-A3B
  ~24GB, Sec. 6/17) are the mainstream examples in this document.
- **KV-cache quantization.** FP8 KV halves cache; INT4 KV quarters it.
  Keys usually tolerate quantisation a little differently from values;
  per-token or per-channel scales and outlier handling matter. Cache
  quantisation can hurt long-context retrieval and agentic tool use more
  than short-chat benchmarks show.
- **Where quantisation hurts first.** MoE routers (top-k flips change the
  expert mixture), attention softmax tails, code/JSON fidelity, math,
  long-tail languages, and long chain-of-thought. Perplexity hides these;
  evaluate task accuracy, structured-output validity and agentic
  reliability separately.

#### Memory accounting

- Practical deployment budget = **weights + KV cache + activations/runtime
  overhead**.
- Weights only: 4-bit ≈ 0.5 bytes/parameter plus scales (roughly 0.55–0.65
  including group scales/metadata), 8-bit ≈ 1, FP16/BF16 = 2. A 70B model is
  ~140 GB in BF16, ~70 GB in 8-bit and ~35–40 GB in 4-bit before cache.
- A 4-bit 462GB footprint for a 770B-class MoE (Hy4) shows that sparse
  active parameters do not shrink static weight storage; MoE saves compute
  per token, not memory per model.
- Training needs far more than inference: master weights, gradients,
  optimizer state (Adam-style moments), activations and communication
  buffers; that is why FSDP/ZeRO and low-precision optimizers exist.

### 27.6 Agent internals

- **The loop.** The harness prepares a context (system prompt, tool
  schemas, retrieved memory, conversation, tool results), calls the model,
  parses tool calls, validates arguments, executes them in a sandbox,
  appends observations and repeats until a final answer or a budget
  (tokens, steps, wall-clock, cost) is exhausted. Reliability comes from
  the harness: retries, timeouts, schema validation, permissioning and
  state tracking — not from the prompt alone.
- **Skill loading.** A skill is usually a `SKILL.md` file with YAML
  frontmatter (`name`, `description`, sometimes allowed tools and
  metadata) plus optional scripts/assets. **Progressive disclosure** keeps
  only names/descriptions in the initial context and loads the full file
  when relevant. Installers (the `npx skills`-style CLI noted in Sec. 24)
  copy files into known directories. Risks: malicious scripts, hidden
  instructions and silent updates — skills are executable supply chain.
- **MCP mechanics.** A host application runs MCP clients that connect to
  servers over JSON-RPC 2.0, commonly stdio (local) or Streamable HTTP
  (remote). Servers expose **tools** (model-invoked actions), **resources**
  (context data) and **prompts** (templates); clients negotiate
  capabilities at initialisation and may expose sampling, roots and
  elicitation back to servers. Remote auth uses OAuth 2.1 with resource
  indicators. Threat model: poisoned tool descriptions, "rug-pull" tools
  that change behaviour after approval, token theft, confused deputy and
  cross-server shadowing. Practical controls: pinned versions, allowlists,
  least-privilege scopes, per-tool approval and auditing.
- **Context management.** Allocate a token budget across system prompt,
  tools, history, retrieval and outputs. **Compaction** summarises older
  turns into structured state (decisions, files touched, open tasks) and
  keeps recent turns raw; **tool-output offloading** stores large outputs
  in files and leaves a reference; subagents isolate context and return a
  summary. Any change to the prefix invalidates prompt cache, so stable
  prefixes (cache-friendly ordering) are an economy in themselves.
- **Memory architectures.** Working memory is the context window.
  Episodic memory stores past trajectories; semantic memory stores facts
  and preferences; project memory is explicit files (CLAUDE.md, AGENTS.md
  or rule files). Retrieval can be vector, keyword/hybrid, or
  graph/vectorless index (Sec. 24). Hard parts: write policy (what to
  remember), conflict resolution, stale facts, poisoning from untrusted
  pages, and privacy/retention.
- **Sandboxing and permissions.** Container or microVM isolation, seccomp
  syscall filters, read-only mounts, egress allowlists/proxies, credential
  brokering instead of raw keys, and human approval for destructive
  actions. Browser agents need isolated profiles because the page can
  inject instructions into the model.
- **Computer-use agents.** Two input modes: screenshots + coordinate
  clicks (general, slow, grounding-error prone) or accessibility tree/DOM
  (precise, exposes less). Production systems hybridise; evaluation
  environments (OSWorld-style) measure task completion, not click
  accuracy.
- **Evaluating a harness.** Pin environment, tool and dependency versions;
  run `k` trials per task; report both pass@k (at least one success) and
  pass^k (all succeed, which exposes variance); record step/token/cost
  budgets, tool permissions and harness version; review trajectories for
  reward hacking (reading tests, editing the grader, hardcoding).
- **Architectural & classifier defences against injection/jailbreaks.**
  Beyond sandbox boundaries, production stacks increasingly combine:
  (a) **Instruction Hierarchy** training (prioritising System > Developer >
  User > Untrusted Tool/Retrieved Data provenance); (b) **CaMeL**
  capability-based dual-LLM dataflow isolation so untrusted parsed values
  cannot steer privileged tool execution; and (c) **Constitutional Classifiers
  (CC / CC++)**, where cascading activation probes and constitution-derived
  synthetic classifiers cut jailbreak rates to near-zero at ~1% overhead
  (though reconstruction attacks across benign turns and obfuscated outputs
  remain red-team blind spots).
- **Bi-temporal agent memory.** Alongside extraction layers (`mem0`) and
  self-editing paged memory (`Letta`/MemGPT), temporal knowledge graphs such
  as **Zep / Graphiti** track `valid_from` / `valid_to` bounds on every edge
  so agents resolve facts that change over time.
- **Dynamic agent injection suites (`AgentDojo`, `InjecAgent`).** Rather than
  measuring text refusals alone, stateful benchmarks test indirect prompt
  injection inside simulated workspace, email, banking, and tool environments
  by grading whether private data is exfiltrated or unauthorised tool calls
  occur.
- **Coding-agent workspace plumbing (`LSP`, repo-maps, `git worktree`).**
  Production coding harnesses combine **Language Server Protocol (LSP)**
  diagnostics and symbol resolution, AST-based repo-maps for compact context,
  and isolated **`git worktree`** checkouts so parallel agent runs do not
  collide.
- **Workload identity & build provenance (`SPIFFE`, `SLSA`).** Production
  deployments increasingly pair **SPIFFE** short-lived cryptographic workload
  identities (replacing static agent/MCP API keys) with **SLSA** provenance
  attestations on checkpoints and skill bundles.
- **Tool-context scaling, browser SDKs & microVM sandboxes.** High-tool-count
  agents use **Deferred Tool Loading (`Tool Search`)** to fetch JSON schemas
  only when needed and **Programmatic Tool Calling (PTC)** to run loops,
  filtering, and parallel calls inside a sandboxed script before returning a
  compact summary; web agents pair **Playwright MCP** or **Stagehand**
  (`act`/`extract`/`observe`) with isolated execution runtimes backed by
  **Firecracker** microVMs (**E2B**), **Kata Containers**, or **gVisor**.

### 27.7 Neural media codecs and generation pipelines

#### Speech and audio

- **Neural audio codecs.** An encoder turns waveform frames into a latent
  sequence; residual vector quantization (RVQ) quantises it into several
  codebook indices per frame; a decoder reconstructs. Modern codecs use
  low frame rates and separate semantic tokens (speech content) from
  acoustic tokens (timbre, prosody). SoundStream/EnCodec and DAC are the
  standard lineage; full-duplex systems such as the Mimi/Moshi line use
  them for streaming conversation.
- **Modern TTS.** Typically a language-model head predicts semantic and/or
  acoustic tokens autoregressively, a flow-matching or diffusion decoder
  converts tokens to continuous acoustic features, and a vocoder produces
  waveform. Voice cloning conditions on a short speaker prompt (speaker
  embedding or in-context audio); zero-shot cloning works from seconds of
  audio, which is why provenance and consent are contested (watermarking,
  C2PA-style metadata, use policies).
- **ASR.** Encoder-decoder or CTC models with streaming chunking and
  diarization; accuracy is now close to human on clean benchmarks, harder
  with noise, accents and code-switching. The local voice ecosystem in
  Sec. 24 (whisper.cpp, GPT-SoVITS, F5-TTS, Chatterbox, Fish Speech,
  VoiceStudio, Luna-Translator) is built on these primitives.
- **Full-duplex speech.** Listening, thinking and speaking overlap;
  architectures predict speech tokens while consuming incoming audio,
  with turn-taking models or simple VAD interruptions. Latency (endpoint
  detection, first token, chunking) dominates perceived quality.
  - **Voice-agent transport, Semantic VAD & codecs:** real-time voice loops
    favour **WebRTC** (UDP transport with jitter buffering, acoustic echo
    cancellation, and low-latency barge-in) paired with **Semantic VAD**
    (detecting syntactic/prosodic turn completion rather than blind silence
    timers) and low-bitrate dual-stream neural audio codecs such as **Mimi**
    (~1.1–1.2 kbps semantic+acoustic tokens) and **SNAC**.

#### Image and video generation

- **Diffusion and flow matching.** A forward process adds noise; the model
  learns to predict noise or velocity; sampling integrates the reverse
  process. Flow matching regresses a straight path from noise to data,
  allowing fewer sampling steps. Classifier-free guidance trades diversity
  for prompt adherence by interpolating conditional and unconditional
  predictions.
- **Latent diffusion.** A VAE compresses image/video into latents (spatial
  8× or more; video adds temporal compression), the diffusion Transformer
  (DiT) operates on patchified latents with adaptive layer-norm
  conditioning, and the VAE decodes. Text encoders provide conditioning;
  cross-attention or in-context tokens inject it. Video models add temporal
  attention or factorised space-time blocks; cost grows quadratically in
  frames and quadratic in patches.
- **Image/video pipelines.** Text-to-image → image-to-video (first-frame
  conditioning in latent space) → interpolation/lip-sync/super-resolution.
  Acceleration comes from distillation (consistency/adversarial/distribution
  matching to 1–8 steps), caching, quantization and sparse attention. The
  2026 releases in Sec. 12 (image: Nano Banana/Ideogram-class; video:
  Omni/Veo/LTX-class; audio: Lyria 4, Stable Audio 3, ACE-Music) are
  different productisations of these parts; exact training recipes are
  not public.
- **Provenance.** Two layers: metadata (C2PA-style signed manifests that
  break on re-encoding) and invisible watermarks in pixels/audio (survive
  some edits, not all). Detection is probabilistic; absence of a watermark
  is not proof of human origin.
- **Evaluation.** Image/video: FID/FVD, CLIP-style alignment scores, and
  human/VBench-style multi-dimension ratings (motion, consistency,
  aesthetics). Speech: WER, MOS/CMOS, speaker similarity. All are proxies;
  most say little about truthfulness, consent or rights.

### 27.8 Evaluation statistics and methodology

- **Ratings and Elo.** Bradley-Terry models `P(i beats j) = σ(s_i − s_j)`
  from pairwise preferences; Elo updates ratings match by match. Both need
  the prompt/model sampling distribution to be stationary; non-transitive
  preferences, prompt mix and judge noise all create uncertainty. An Elo
  gap of tens of points can be within confidence intervals.
- **Item-response theory (IRT).** Models item difficulty, discrimination
  and guessing. It enables adaptive testing (choose the next item near the
  model's ability) and explains why benchmark averages depend on mix and
  why small subsets can rank models differently.
- **Uncertainty.** Report sample size and confidence intervals (binomial
  for accuracy); account for correlated prompts (cluster/bootstrap over
  families); correct for multiple comparisons; do not treat a 0.5-point
  leaderboard gap without CI as a result. First appearances regress to the
  mean; variance across runs, temperatures and tool outputs is often
  larger than the gap.
- **Contamination defences.** Exact/substring and n-gram overlap, MinHash
  or embedding similarity against training corpora, canary strings,
  private or time-gated test sets, rolling/live benchmarks, and
  paraphrase/format-shift robustness. Over-decontamination removes
  legitimate training data; leak-checking cannot prove absence.
- **Agent evaluation.** The environment and harness are part of the
  measurement: pin OS/library/tool versions; define tool permissions and
  step/token/time budgets; run multiple trials and report both **pass@k**
  (any of k trials succeeds) and **pass^k** (all k succeed, exposing
  reliability); grade hidden tests; watch for reward hacking (reading
  tests, modifying harness, hardcoding answers); inspect trajectories, not
  final scores alone.
- **Judging.** LLM-as-judge biases include position, verbosity and
  self-preference. Controls: randomise/swap positions, use rubrics,
  aggregate multiple judges, calibrate against human labels, and report
  agreement. Human evaluation needs clear guidelines and inter-annotator
  agreement; neither judge type is ground truth.
- **What a credible table needs.** Model version/date, effort/reasoning
  budget, tool and context access, harness version, quantisation/hardware,
  metric definition (pass@1 vs pass@k), number of trials, confidence
  intervals, cost and latency; plus the failure categories. In this
  document, the 2026 examples of methodological maturity are Artificial
  Analysis v5.0.2's normalised index, Epoch's cyber index, the 8x
  H100/H200 benchmark-unit convention (Sec. 3, Sec. 5), NeurIPS
  result-interpretation critiques (confirmation bias), and the prediction
  of third-party auditing (Sec. 25.3).
- **Standardized agentic and contamination-resistant suites.** Alongside
  index composites and HLE-Diamond, frontier labs and open leaderboards
  anchor evaluation on **SWE-bench Verified / Pro** (multi-file repository
  issue patching), **Terminal-Bench** (live CLI ops), **LiveCodeBench**
  (rolling post-cutoff competitive programming problems), **Tau-bench**
  (interactive policy-bound multi-turn tool use reported with `pass^k`),
  **BFCL** (parallel/nested JSON function calling), **HLE** (expert
  cross-disciplinary reasoning), and **ARC-AGI-2** (novel visual-grid rule
  induction), alongside stateful browser/OS UI benchmarks (**WebArena**,
  **WorkArena**, **OSWorld**).

### 27.9 Reading the rest of the document with these mechanisms in mind

- A **context-length claim** → ask what attention/cache scheme, effective
  context on long tasks, and cost per token; "1M" is a capacity limit, not
  an accuracy promise.
- A **benchmark winner** → check effort, tools, harness, trials and CI
  before treating it as a capability gap.
- A **quantised or on-device release** → check format, block scaling,
  bits for weights vs KV, calibration and downstream task evaluation.
- An **agent/harness trend** → check tool permissions, sandboxing, context
  compaction, skill provenance and how memory is written and retrieved.
- A **voice/video release** → ask codec/tokenizer, diffusion or
  autoregressive pipeline, watermark/provenance, and evaluation beyond
  perceptual scores.
- An **interpretability headline** → distinguish probe correlation,
  causal intervention, feature steering and faithful CoT claims.
- **Big caveat:** mechanisms here are shared general knowledge through
  2026; product specifics differ and none of the figures were
  independently reproduced for this document (Sec. 26 lists known
  conflicts and how to verify them).

<a id="s28"></a>
## 28. Data, tokens, architectures and training systems

Section 27 explained how 2026 models are served and evaluated. This section
goes one layer deeper into how they are built: how text becomes tokens, how
training corpora are assembled, how inference-time reasoning spends compute,
what is inside a Transformer/MoE block, and how training is distributed and
optimised at scale. As before, mechanisms are shared knowledge through 2026;
model names come from earlier sections, and no new numbers are claimed.

### 28.1 Tokenization and input encoding

#### How text becomes tokens

- **Pipeline.** Raw text is normalised (Unicode, sometimes NFKC), split by
  a pre-tokenizer (whitespace, punctuation and regex rules; GPT-style
  patterns keep leading spaces attached to words), mapped to bytes, then
  segmented into subword units by a learned vocabulary.
- **BPE / WordPiece / Unigram.** Byte-pair encoding iteratively merges the
  most frequent adjacent symbol pairs; WordPiece scores merges by
  likelihood; Unigram starts from a large vocabulary and prunes by
  likelihood. All trade vocabulary size against sequence length: larger
  vocabularies shorten sequences but grow the embedding/output matrices
  (`vocab × hidden`) and their softmax cost.
- **Byte fallback.** A byte-level fallback guarantees any UTF-8 input can
  be encoded (never an unknown token), at the cost of longer sequences for
  rare scripts and emoji. **Tokenizer-free / byte-latent** models (e.g.
  byte-patch Transformers) replace subwords with learned patches over raw
  bytes; they remove vocabulary bias but spend more compute per unit of
  text and were not the mainstream 2026 recipe.
- **Special tokens.** Start/end, padding, separator, role/turn markers,
  tool-call delimiters, and fill-in-the-middle tokens for code. The chat
  template is literally a string built from these tokens (`<|im_start|>`,
  `[INST]`, etc.). A train/inference template mismatch, a stray BOS or a
  truncated system prompt changes behaviour more than most people expect;
  many "model is worse than its benchmark" reports are template bugs.
- **Token efficiency.** The same sentence costs different token counts
  across tokenizers and languages. English is usually cheapest; scripts
  with rich morphology or non-Latin characters need more tokens per word
  ("fertility"). This directly changes context used, price per request,
  latency and benchmark cost, even when models are otherwise equal.
- **Numeric and code weaknesses.** Digit splitting ("1234" as "12"+"34" or
  single digits), leading zeros, indentation in code and base64/URL strings
  are tokenizer-sensitive. Tool calls and JSON survive better with
  dedicated tokens/templates.

#### Code, infilling and multi-token prediction

- **Fill-in-the-middle (FIM).** Code models are trained with the document
  split into prefix, middle and suffix, and special tokens marking the
  order (PSM or SPM). This is what makes tab-completion and diff-style
  editing work; the token order matters during training.
- **Multi-token prediction (MTP).** Extra heads predict the next 2–4
  tokens at training time, adding a training signal and optionally
  drafting candidates at inference (a built-in speculative decoder; see
  Sec. 27.2). DeepSeek-style MTP is the commonly cited case.

#### Multimodal tokens

- Images are cut into patches (or encoded by a ViT/SigLIP-style encoder),
  projected and placed in the same sequence as text; video adds temporal
  frames or latent tokens; audio is converted to codec tokens (Sec. 27.7).
- This makes context budgets multimodal: a high-resolution image or a few
  video seconds can consume more tokens than a page of text. Pooling,
  resamplers, adaptive patch counts and token merging are the standard
  cost controls. "Native omni" models share one Transformer across
  modalities (Sec. 8); modular systems bolt encoders and decoders onto a
  text backbone.

#### Tokenizer-level failure modes to check

- **Glitch tokens** are vocabulary entries rare in training that produce
  erratic behaviour when inserted; **token smuggling** hides instructions
  in unusual Unicode or split tokens that a downstream filter decodes
  differently. Neither is fixed by prompt wording alone.
- **Token healing** (backing up a token boundary and regenerating) helps
  completions but is not standard in chat APIs.
- **Bits-per-byte vs loss-per-token.** Per-token perplexity is not
  comparable across tokenizers; normalise to bits per byte (or character)
  when comparing models with different vocabularies. The same goes for
  "context used": 1M tokens means different amounts of text per tokenizer
  and language.

### 28.2 Data engineering internals

#### Sources and cleaning

- **Source mix.** Web crawls, code repositories, books/papers, manuals,
  encyclopaedic and domain corpora, plus synthetic, multimodal and
  interaction data. Each source arrives with its own noise profile,
  licence/provenance metadata and duplication rate.
- **Extraction and filtering.** Boilerplate and navigation removal, line-
  level length/repetition heuristics, language identification, URL/domain
  blocklists, toxicity and PII filters (regex, classifiers, hashed
  identifiers), then often a quality classifier scored against a small
  curated "high-quality" seed set. Filters are tuned for recall/precision
  trade-offs; overly aggressive filtering can remove code, math, minority
  languages and informal text.
- **Benchmark decontamination.** Test sets and benchmark-like items are
  removed from training via substring/n-gram matching, embedding
  similarity or exact IDs. Risks cut both ways: contaminated models look
  better than they are, while over-decontamination strips legitimate text
  that merely resembles benchmark prompts. Private, rolling and
  time-gated benchmarks reduce the reliance on decontamination (Sec.
  27.8).
- **Open corpus blueprints and mid-training data annealing.** Major open
  datasets shaped 2025–2026 training pipelines: **FineWeb-2** (1,000+ languages
  with per-language thresholds and GlotLID), **DCLM** (compute-controlled
  mixture baselines), **Dolma** (multi-source provenance and decontamination),
  and **Nemotron-CC** (classifier ensembles and synthetic rephrasing to
  preserve unique real tokens on 15T+ long-horizon runs instead of discarding
  most of Common Crawl). Late in pretraining—typically the final 5–10% of
  tokens during learning-rate decay—**data annealing** (mid-training) shifts
  the mix sharply toward dense math, code, formal logic, balanced
  multilingual text, and reasoning-formatted corpora.
- **Notable math, code & post-training releases:** **FineMath** (LLM-filtered
  math crawl) and **MegaMath** (370B+ tokens of web math, code, and synthetic
  QA) anchored open math pretraining; **The Stack v2** anchored permissive code
  provenance; **OpenThoughts** and AI2's **Tülu 3** (open SFT + DPO + RLVR
  recipe) provided reproducible reasoning and post-training blueprints.

#### Deduplication

| Method | Idea | Notes |
|---|---|---|
| Exact hash | Identical documents/paragraphs | Catches mirrors, template pages, redundant code |
| MinHash + LSH | Estimate Jaccard similarity over shingles | Near-duplicate paragraphs; approximate but fast |
| SimHash | Locality-sensitive hash of features; Hamming distance | Common for web pages; fixed-size fingerprints |
| Suffix array / substring | Long repeated substrings across corpus | Finds long overlaps, duplicates and contamination |

- **Why dedupe.** Duplicates waste training compute, multiply memorisation
  risk, bias measured scaling laws and can make models recite boilerplate.
  Removing them generally lets a corpus be trained for more useful epochs
  without memorising; but near-duplicate filters also remove licence
  headers, legal boilerplate and common code patterns that are legitimate
  data.
- **Epochs and repetition.** Training a few epochs over high-quality data
  is normal; repeating tiny sets many times causes memorisation and
  degradation. When unique tokens run short, the choice is more epochs,
  synthetic data, retrieval, or smaller models.

#### Data mixing, curriculum and synthetic data

- **Mixture proportions.** The share of web, code, math, multilingual,
  books and domain data is a first-class hyperparameter; small changes can
  move specific capabilities. Training often uses a curriculum: shorter
  contexts and cleaner data earlier, longer contexts and harder/tool data
  later (Sec. 7 covers the general scaling/results picture).
- **Synthetic data.** Methods: self-instruct prompts from seeds,
  rejection sampling (sample many, keep verified successes), evolve/
  rewrite existing prompts, distillation from a stronger teacher, and
  transformation pipelines for multimodal captions. Verification (tests,
  checkers, strong-label agreement), diversity control and deduplication
  are what make it useful.
- **Model collapse.** Training repeatedly on unfiltered outputs of the same
  or weaker models can shrink diversity and amplify errors. Accumulating
  real data, filtering, grounding in executable checks and mixing sources
  mitigate it; "synthetic data is useless" and "synthetic data replaces
  real data" are both overstatements.
- **Annotation and preference data.** Human demonstrations, comparisons
  and rubrics feed SFT and RL; quality, agreement and coverage matter more
  than raw volume. LLM-assisted labelling scales it but inherits the
  judge's biases (Sec. 27.8).
- **Provenance.** Technical controls include licence tags, hashes,
  access logs, canary documents and influence-attribution research
  (tracking which training items affect an output). These support
  compliance and debugging; attribution is expensive and approximate at
  frontier scale.

### 28.3 Reasoning and test-time compute algorithms

- **The core trade.** Instead of changing weights, spend more decoding
  compute: sample more chains, search, verify, revise or think longer.
  Test-time scaling is usually complementary to training-time RL; the
  effort dials in 2026 APIs (the `low`–`max` range in Sec. 1) monetise it.
- **Chain-of-thought (CoT).** Prompting for intermediate steps, or
  training with reasoning traces (Sec. 7, Sec. 27.3), makes multi-step
  math/logic tractable. The trace may be incomplete or post-hoc; it is
  useful but not proof (Sec. 27.4).
- **Self-consistency.** Sample `k` independent chains and take the
  majority final answer (weighted or unweighted). It helps when errors are
  diverse and the correct answer is an attractor; it fails when one wrong
  pattern dominates or questions are open-ended. Cost scales with `k`.
- **Best-of-N with a verifier.** Generate candidates and rerank with an
  outcome reward model (ORM), process reward model (PRM), unit tests, a
  tool or an LLM judge. Better verifiers are the bottleneck: reward
  hacking/over-optimisation appears as `N` grows (Sec. 27.3), so "best-of-
  64" gains must be validated out-of-distribution. Report cost per correct
  answer, not just accuracy.
- **Tree and search methods.** Beam search over reasoning steps, Monte
  Carlo tree search, step-level expansion with PRM values and backtracking.
  They allocate compute unevenly to hard steps but need reliable step
  evaluation; naive step scoring adds latency and new biases.
- **Revision and debate.** Self-refine (critique then rewrite), separate
  critic models, or multi-agent debate can fix local errors. Without
  external feedback (tests, tools, fresh evidence) models can revise
  correct answers into wrong ones; grounded verification is more reliable.
- **Budget forcing and adaptive compute.** Prompts can cap or extend
  thinking ("think at most X tokens" or "keep thinking"), trained models
  learn to use token budgets, and routers can choose model/effort per
  query. A "low" effort answer is usually shorter and cheaper — comparing
  it to a "max" answer is not a model comparison.
- **Latent and parallel reasoning.** Instead of emitting tokens, some
  systems reason in continuous hidden states, recur over a block (looped
  depth), or use diffusion language models that denoise many tokens in
  parallel (the InternLumina-class diffusion LLM noted in Sec. 23). They
  can be faster or more compact but lack a readable trace, which weakens
  CoT monitoring; quality and tool use depend on the specific design.
- **Tool-integrated reasoning.** Program-of-thought (write code and run
  it), calculators, search, formal solvers and code interpreters move
  arithmetic and retrieval out of the model's head. The design question is
  when to call a tool, how errors return, and how the final answer is
  verified. Separate solver/verifier roles reduce self-confirmation bias.
- **What to report.** The method matters: `pass@1` (one greedy sample),
  `maj@k`, `best-of-N with verifier`, and search/max-effort scores are not
  comparable. Include token/cost budgets, verifier type, and sampling
  temperature. Without those, test-time gains cannot be reproduced.

### 28.4 Model-architecture details

#### The Transformer block, layer by layer

- **Backbone.** Decoder-only stack: token embedding → N blocks →
  final norm → output head (linear to vocabulary). Each block has an
  attention sublayer and an MLP sublayer, both pre-norm residual:
  `x = x + Attn(Norm(x))`, then `x = x + MLP(Norm(x))`.
- **Normalisation.** RMSNorm (no mean-centring, less cost) is the 2026
  default; QK-norm (separately normalising queries and keys) stabilises
  attention logits at scale and appears in many open families. Dropout is
  rare in large pretrained models.
- **MLP.** SwiGLU gated feed-forward (`W₂(SiLU(W₁x) ⊙ W₃x)`) with hidden
  width typically ~2.7–4× model width. It is the bulk of non-embedding
  parameters; gated variants are standard since the Llama-lineage models.
- **Attention.** GQA or MLA (Sec. 27.1) for cache efficiency; RoPE for
  positions; sliding-window layers interleaved with global ones in long-
  context models. Attention output projection follows head concatenation.
- **Parameter counting.** For a vanilla block with width `d` and MLP 4d,
  parameters are roughly `12 d²` (4d² attention + 8d² MLP) per layer;
  embeddings add `vocab × d` (often tied to the output head in small
  models). SwiGLU, GQA and MoE adjust these factors. KV-cache size
  depends only on layers × KV heads × head dim (Sec. 27.1), which is why
  architecture determines memory as much as total parameter count does.
- **Stability knobs.** Residual scaling at depth, careful initialisation,
  logit soft-capping (limiting extreme logits), router z-loss for MoE,
  gradient clipping, and LR warmup. Many are unglamorous fixes for loss
  spikes.

#### Mixture-of-Experts (MoE)

- A router selects `top-k` experts per token (often 1 shared + top-k
  routed, or fine-grained routed experts). Only selected expert matrices
  run, so **active parameters per token** can be a fraction of **total
  stored parameters** — e.g. Qwen4-35B-A3B (~3B active of 35B), Kimi K3.1
  Pro (104B active of 2.8T), GLM-5.3 (40B of 744B), DeepSeek V4.1-Flash
  (~550B class), Hy4 (770B), Ergo (1.1T/55B), Nemotron 3 Ultra (550B/55B).
- Router training uses auxiliary load-balancing losses or capacity limits
  to avoid collapse onto a few experts; fine-grained experts and shared
  experts improve stability. Inference adds expert-parallel routing and
  memory pressure (all experts must exist somewhere), so MoE lowers
  compute per token more than it lowers hardware footprint — Hy4's ~462GB
  at 4-bit is the concrete illustration in Sec. 6/17.
- Sparsity is not free: token routing is discrete, quantisation can flip
  top-k choices (Sec. 27.5), and batch-level load imbalance wastes
  capacity.

#### Hybrid, recurrent and looped designs

- **Hybrid attention/SSM.** A few full-attention layers plus many linear-
  attention/SSM layers give long-context efficiency with periodic exact
  recall; Nemotron 3 Ultra is described in Sec. 6 as a hybrid
  Mamba-Transformer. The mix ratio and placement are empirical.
- **Looped depth.** Reusing a weight block for multiple iterations
  increases effective depth without more parameters; Sec. 7 lists looped
  depth among 2026 efficiency directions.
- **Early exit.** Auxiliary heads can stop easy tokens/layers early; in
  practice batch-level batching and serving complexity limit use.
- **Auxiliary objectives.** MTP heads, auxiliary dynamic-dictionary
  experts, and auxiliary prediction of tool actions or reasoning labels
  can improve representation, but add training complexity.
- **Diffusion/parallel LMs.** Masked or continuous diffusion LMs decode
  blocks in parallel (Sec. 23); they change the attention mask (no causal
  mask), sampling (iterative denoising) and KV caching (less standard
  reuse), so serving stacks and eval must adapt.
- **Test-Time Training (TTT) & Titans.** Instead of a passively growing KV
  cache, **Titans**-style and TTT layers embed a neural memory module whose
  fast weights update at test time on incoming token streams, targeting
  fixed-state compression over ultra-long contexts.
- **Next-generation recurrent/linear mixers (`Mamba-3`, `RWKV-7`, `xLSTM`,
  `RetNet`).** **Mamba-3** (March 2026) introduced exponential-trapezoidal
  discretization, complex-valued state rotations, and MIMO updates at half
  Mamba-2's state size; **RWKV-7 "Goose"** added vector-valued gating and a
  generalized delta rule; **xLSTM 7B** scaled exponential-gated matrix memory
  via `mlstm_kernels`; and **RetNet** explored multi-scale retention.
- **Ternary native weights (BitNet b1.58).** Training models natively with
  ternary `{-1, 0, 1}` parameters replaces floating-point weight
  multiplications with additions in specialized kernels (`bitnet.cpp`),
  sharply lowering memory bandwidth and energy use compared with standard
  post-training quantization.

#### Multimodal wiring

- **Encoders + adapters.** Vision encoder (ViT/SigLIP-class) → resampler
  or MLP projector → tokens in the LM sequence; audio from codec tokens;
  image/video generation adds a VAE + diffusion decoder (Sec. 27.7).
- **Early vs late fusion.** Early fusion inserts modalities into the same
  token stream so attention can mix them throughout; late fusion uses
  separate encoders/decoders or adapters at the edges. The doc's 2026
  "omni" models lean early-fusion for understanding but often keep
  separate decoders for generation; "native multimodality" is a design
  claim, not a guarantee of better cross-modal reasoning.

### 28.5 Training systems and optimizers

#### Objective, schedules and precision

- **Objective.** Next-token cross-entropy over a packed sequence of
  documents (with attention masking between documents or separators),
  typically averaged per token. Long-context training extends the window
  in stages with packed sequences and masking.
- **Learning rate.** Warmup for stability, then cosine or linear decay to
  near zero (WSD schedules: warmup-stable-decay are also common because
  they allow checkpoints mid-run and easy extension). Batch size in
  tokens, context length, weight decay and gradient clipping are tuned
  jointly; µP-style parametrisations try to transfer learning rates
  across widths.
- **AdamW** (β1≈0.9, β2≈0.95, small ε, decoupled weight decay) is the
  default; gradient clipping (norm 1) is standard. Optimizer state costs
  two FP32 moments per parameter, which is why optimizer memory dominates
  training budgets.
- **Precision.** BF16 weights/activations with FP32 master weights and
  optimizer state; FP8 training on Hopper-class hardware uses E4M3 for
  forward and E5M2 for backward with delayed or block scaling; FP4
  training is emerging/experimental and closer to research than routine in
  2026.
- **Compute accounting.** Training FLOPs scale approximately as
  `6 × N × D` (N non-embedding parameters, D tokens; forward 2ND plus
  backward 4ND, ignoring attention). Inference is roughly `2 × N` FLOPs
  per token for weights plus attention term; MoE uses active parameters
  for per-token compute. These are back-of-the-envelope figures for
  comparing budgets, not benchmark results.

#### Memory, sharding and parallelism

| Technique | Splits | Communication | Typical use |
|---|---|---|---|
| Data parallelism (DDP) | Batch across replicas | Gradient all-reduce per step | Small/medium models, many devices |
| FSDP / ZeRO-1/2/3 | Optimizer, gradients, parameters | Scatter/gather shards | Large models; offload to CPU/NVMe for 2/3 |
| Tensor parallelism | Individual matrices (heads, MLP) | All-reduce per layer (needs NVLink-class) | Within a node |
| Pipeline parallelism | Layers into stages | Point-to-point activations between stages | Across nodes; microbatch schedules (1F1B) reduce bubbles |
| Context/sequence parallel | Sequence dimension | Ring-style attention exchange | Long-context training and prefill |
| Expert parallel | MoE experts across devices | All-to-all token routing | Sparse MoE training/serving |

- **Activation checkpointing** (recompute forward in backward) trades
  extra compute for a large drop in activation memory; it is standard at
  long sequence lengths.
- **Hybrid sharding.** Real runs combine FSDP/DP with TP and PP (deciding
  what goes within a node vs across), and place optimizer state off-GPU
  when memory-bound.
- **Activation and state memory.** Besides weights, gradients and
  optimizer moments, memory is dominated by activations
  (`batch × seq × layers × hidden`, times factors for attention and
  recompute buffers) and communication buffers. This is why "can we train
  at 1M context" is a memory problem first.
- **Fault tolerance.** At thousands of GPUs, node failures are routine:
  asynchronous checkpointing, deterministic resume, elastic restart and
  health monitoring are part of the training stack, not afterthoughts.
  Reproducing a run bit-for-bit is rare because floating-point reductions
  and kernels are non-deterministic.

#### Optimizer and scheduler advances to watch

- **Muon** (momentum orthogonalised via Newton–Schulz iterations) is
  applied to hidden 2D weight matrices, with AdamW kept for embeddings/
  heads/scalars; reported gains at scale are vendor/community claims and
  architecture-dependent.
- **Shampoo/SOAP** (second-order/moment-aware) and **schedule-free**
  optimizers reduce tuning or improve conditioning in research settings;
  **AdEMAMix** (blending fast/slow gradient EMAs) and **Prodigy** (adaptive
  LR scaling) target faster or lower-tuning convergence; **Adafactor** cuts
  optimizer memory; **8-bit optimizers** shrink the two Adam moments.
  **μP/µTransfer** seeks LR transfer from small proxies.
- **Evolutionary algorithm discovery (`AlphaEvolve`).** Google DeepMind's
  **AlphaEvolve** paired Gemini coding agents with automated evaluators and
  evolutionary archives to discover and optimize matrix-multiplication,
  scheduling, and kernel routines against verifiable objectives.
- These are active research areas; production frontier recipes remain
  mostly AdamW-family in FP32 state, sometimes with FP8 compute. Treat
  "new optimizer beats AdamW" claims as vendor-reported until reproduced
  at matching scale.

#### RL infrastructure (tying back to Sec. 27.3)

- RL post-training adds rollout engines (the serving stack of Sec. 27.2)
  plus reward/verifier workers and environment servers, then a training
  step that syncs updated weights back to the rollout engine. This is
  why RL infra splits into **colocated** (same GPUs, simpler, under-
  utilised for rollouts) and **disaggregated** (separate pools, higher
  throughput, harder sync/staleness handling).
- Agentic RL multiplies expensive environments (browsers, containers,
  tool APIs) and failure handling; throughput is dominated by rollout
  wall-clock, not the policy gradient step. Monitor reward scores,
  entropy, KL to reference, response length and per-environment errors;
  otherwise length or reward hacking goes unnoticed (Sec. 27.3).
- **What to ask of a release.** Training tokens, compute estimate
  (`~6ND`), context length, architecture (dense/MoE/hybrid, active/total),
  precision, optimizer/parallelism if disclosed, and whether the stage
  was pretrain/SFT/RL/distill. Most 2026 open releases disclose only the
  first and last; that is a technical reproducibility gap, not a policy
  one.

### 28.6 Reading implications and caveats

- A "35B-A3B" or "744B/40B" label is **total vs active parameters**, not
  a quality score; runtime memory tracks total weights, while FLOPs per
  token track active parameters.
- "1M context" depends on the tokenizer (how much text fits), the KV
  design (memory/cost), and effective accuracy at length (Sec. 27.1).
- "Cost per task" and price per Mtok depend on tokens, not words;
  tokenizer efficiency and reasoning budgets move bills as much as list
  prices.
- Benchmark comparability requires tokenizer-normalised metrics (bits per
  byte), identical effort budgets, and the same test-time method
  (pass@1 vs best-of-N), not just the same model name.
- Synthetic/data claims need provenance, filtering and decontamination
  details; "trained on our data" is not evidence of quality or rights.
- Formulas and ratios here are standard approximations; vendor
  implementations vary and none of the 2026 model figures were
  independently reproduced for this document (see Sec. 26).
