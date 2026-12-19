# PVF-T-0 — Live Empirical Glass Tracker (`4B` Core)

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

**Live Click-a-Dot Dashboard:** [https://atlas3dss.github.io/PVF-T-0/](https://atlas3dss.github.io/PVF-T-0/) · **HF Artifacts & LoRAs:** [`Atlas3D/PVF-T-0`](https://huggingface.co/Atlas3D/PVF-T-0) ([Collection](https://huggingface.co/collections/Atlas3D/pvf-t-0-6b1da3be12c6bd26d1593d44)) · **Human+AI Method:** [`CENTAUR.md`](CENTAUR.md) · **Agent Contract:** [`AGENT.md`](AGENT.md)

## What You Are Looking At (10-Second Summary)

Every chart in this repository fills **deterministically** from raw GPU measurement JSONs as runs finish — wins and failures alike, with zero hand-edited numbers.

- **Question tested:** Can an off-the-shelf `4B` model (`Qwen3.5-4B` hybrid DeltaNet or `gemma-4-E4B-it` pure Transformer) extend its reasoning horizon and real-benchmark accuracy **without degrading general capability (`|Delta X_mcq| <= 5 pp`)** and without hiding test-time compute?
- **How to read every row:** Hollow circle (`○`) = **Init** (frozen baseline or exact matched control). Solid dot (`●`) = **Land** (measured GPU result). **Green** = passed pre-committed falsification gate (`TRUE_MIRROR`). **Red** = failed gate (`FALSE_MIRROR`, exact foul logged). **Amber** = running on GPU right now.
- **Current verified state (`2026-12-13T07:34:01Z`):** `22` landed tests (`10` green, `12` red), `0` in-flight on GPU.
- **Click any dot** in the [interactive GitHub Pages dashboard](https://atlas3dss.github.io/PVF-T-0/) or the index table below to open its exact SHA-256-verified JSON evidence file.
- **Honest screening limits:** Fast Fold-1/Fold-2 screening uses compact slices (`X_mcq` `n = 60`, `1.67 pp/item`; synthetic depths `n = 12–16/depth`; `GSM8K`/`MMLU-Pro` `n = 200`; `MBPP` `n = 160`) and public benchmarks (`GSM8K`/`MBPP`) overlap with web pretraining. Any Fold-3 finalist requires larger held-out verification (`n >= 500`) plus unseen counterfactual flips (`G^-`) to rule out variance and pretraining recall.

---

## 1. Init &#x2192; Land Across Active Tests (`Fold 1` & `Fold 2`)

![Init vs Land Dumbbell](init_vs_land.svg)

## 2. Strict `0`-CoT Horizon Multiplier (`Regime 1` Pure Neural vs `8.75x` Target)

![Figure 5.1.2.A Horizon](nocot_horizon_512a.svg)

## 3. Diminishing-Return Knee Curves (Marginal Gain per Extra Pass)

![CMM Touch-Probe Knee Curves](cmm_knee_curves.svg)

## 4. Clickable Dot Index (Click Any Dot &#x2192; Raw Evidence JSON)

| Dot | Fold | Test | Model | Metric | Init | Land | Delta | `X_mcq` (`Init -> Land`) | SHA-256 |
|---|---|---|---|---|---:|---:|---:|---|---|
| [🟢 `C1_HH10_D16`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c1_hh_ctrl_10k_4b.json) | F1 | C1 · Zero-Init HH 10K vs Matched Ctrl (Parity d=16) | `Qwen3.5-4B` | OOD Parity d=16 | 56.2% | 100.0% | +43.8 pp | 70.0% → 58.3% | `7d099b7be2` |
| [🔴 `C1_HH14_D32`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c1_hh_14k_lr25e3_4b.json) | F1 | C1b · Zero-Init HH 14K lr=2.5e-2 (Parity d=32) | `Qwen3.5-4B` | OOD Parity d=32 | 56.2% | 50.0% | -6.2 pp | 71.7% → 58.3% | `28caa7b26d` |
| [🟢 `C2_EH3_4B`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c2_earlyhalf_3seed_ood200_4b.json) | F1 | C2a · early_half aLoRA 3-Seed OOD MMLU-200 | `Qwen3.5-4B` | OOD MMLU-Pro AUROC | 42.0% | 66.3% | +24.3 pp | 70.0% → 70.0% | `b7ff5eebcf` |
| [🟢 `C2_EH2_G4`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c2_earlyhalf_2seed_ood200_gemma4.json) | F1 | C2b · early_half aLoRA 2-Seed OOD MMLU-200 | `gemma-4-E4B-it` | OOD MMLU-Pro AUROC | 55.2% | 62.8% | +7.6 pp | 70.0% → 70.0% | `b2e49255b3` |
| [🟢 `C3_PASS1_4B`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c3_alora_pass1_qwen4b.json) | F1 | C3 · Real GSM8K aLoRA -> Pass@1 (Qwen3.5-4B) | `Qwen3.5-4B` | GSM8K-200 Pass@1 | 31.0% | 33.0% | +2.0 pp | 70.0% → 70.0% | `aea0a33878` |
| [🟢 `C3_PASS1_G4`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c3_alora_pass1_gemma4.json) | F1 | C3 · Real GSM8K aLoRA -> Pass@1 (gemma-4-E4B-it) | `gemma-4-E4B-it` | GSM8K-200 Pass@1 | 34.0% | 37.5% | +3.5 pp | 70.0% → 70.0% | `1252ecb302` |
| [🟢 `C4_4B_WH_MMLU`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_qwen4b.json) | F1 | C4 · Water-Hammer lam=0.5 vs Hard-Ban (Qwen3.5-4B) | `Qwen3.5-4B` | MMLU-Pro-200 Noisy Acc | 44.0% | 49.5% | +5.5 pp | 0.0% → 0.0% | `c9bedf4be8` |
| [🟢 `C4_4B_PTRAP_MMLU`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_qwen4b.json) | F1 | C4 · P-Trap Clean Rollback vs Dirty Retry (MMLU, Qwen3.5-4B) | `Qwen3.5-4B` | MMLU-Pro Recovery | 10.0% | 26.0% | +16.0 pp | 0.0% → 0.0% | `c9bedf4be8` |
| [🔴 `C4_4B_PTRAP_MBPP`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_qwen4b.json) | F1 | C4 · P-Trap Clean Rollback vs Dirty Debug (MBPP, Qwen3.5-4B) | `Qwen3.5-4B` | MBPP-160 Pass@1 | 63.7% | 62.5% | -1.2 pp | 0.0% → 0.0% | `c9bedf4be8` |
| [🟢 `C4_G4_WH_MMLU`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_gemma4.json) | F1 | C4 · Water-Hammer lam=0.5 vs Hard-Ban (gemma-4-E4B-it) | `gemma-4-E4B-it` | MMLU-Pro-200 Noisy Acc | 31.5% | 36.0% | +4.5 pp | 0.0% → 0.0% | `2a8712b28e` |
| [🟢 `C4_G4_PTRAP_MMLU`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_gemma4.json) | F1 | C4 · P-Trap Clean Rollback vs Dirty Retry (MMLU, gemma-4-E4B-it) | `gemma-4-E4B-it` | MMLU-Pro Recovery | 14.0% | 30.0% | +16.0 pp | 0.0% → 0.0% | `2a8712b28e` |
| [🔴 `C4_G4_PTRAP_MBPP`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c4_real_plumbing_gemma4.json) | F1 | C4 · P-Trap Clean Rollback vs Dirty Debug (MBPP, gemma-4-E4B-it) | `gemma-4-E4B-it` | MBPP-160 Pass@1 | 43.1% | 11.9% | -31.3 pp | 0.0% → 0.0% | `2a8712b28e` |
| [🔴 `C5_GSM_4B`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c5_icot_replay_qwen4b.json) | F1 | C5 · iCoT-SI Real GSM8K Strict 0-CoT (Qwen3.5-4B) [FT-23 X-Leak] | `Qwen3.5-4B` | GSM8K-200 0-CoT Acc | 5.5% | 21.5% | +16.0 pp | 66.7% → 93.3% | `3456e6605c` |
| [🔴 `C5_GSM_G4`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_ac4b_c5_icot_replay_gemma4.json) | F1 | C5 · iCoT-SI Real GSM8K Strict 0-CoT (gemma-4-E4B-it) [FT-23 X-Leak] | `gemma-4-E4B-it` | GSM8K-200 0-CoT Acc | 17.0% | 21.0% | +4.0 pp | 70.0% → 93.3% | `db51b419d3` |
| [🔴 `phase4_fold2_within_host_2x2_gemma4_math`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_within_host_2x2_gemma4.json) | F2 | F2 · Within-Host 2x2 + Loop k<=3 (math, fold2_within_host_2x2_gemma4) | `gemma-4-E4B-it` | math Acc | 49.2% | 42.5% | -6.7 pp | 0.0% → 0.0% | `82f135e1ac` |
| [🔴 `phase4_fold2_within_host_2x2_gemma4_science`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_within_host_2x2_gemma4.json) | F2 | F2 · Within-Host 2x2 + Loop k<=3 (science, fold2_within_host_2x2_gemma4) | `gemma-4-E4B-it` | science Acc | 56.0% | 53.0% | -3.0 pp | 0.0% → 0.0% | `82f135e1ac` |
| [🔴 `phase4_fold2_within_host_2x2_qwen4b_math`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_within_host_2x2_qwen4b.json) | F2 | F2 · Within-Host 2x2 + Loop k<=3 (math, fold2_within_host_2x2_qwen4b) | `Qwen3.5-4B` | math Acc | 40.0% | 35.0% | -5.0 pp | 0.0% → 0.0% | `06d9475de5` |
| [🟢 `phase4_fold2_within_host_2x2_qwen4b_science`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_within_host_2x2_qwen4b.json) | F2 | F2 · Within-Host 2x2 + Loop k<=3 (science, fold2_within_host_2x2_qwen4b) | `Qwen3.5-4B` | science Acc | 56.0% | 60.0% | +4.0 pp | 0.0% → 0.0% | `06d9475de5` |
| [🔴 `phase4_fold2_loop_mode2_a_qwen4b`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_loop_mode2_a_qwen4b.json) | F2 | F2 · Mode-2 Silent early_half Loop K=3 vs K=1 (fold2_loop_mode2_a_qwen4b) | `Qwen3.5-4B` | Silent State Y_all | 38.2% | 49.0% | +10.8 pp | 68.3% → 61.7% | `5a05ba5b81` |
| [🔴 `phase4_fold2_loop_mode2_b_mirror_qwen4b`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_loop_mode2_b_mirror_qwen4b.json) | F2 | F2 · Mode-2 Silent early_half Loop K=3 vs K=1 (fold2_loop_mode2_b_mirror_qwen4b) | `Qwen3.5-4B` | Silent State Y_all | 31.2% | 41.0% | +9.7 pp | 68.3% → 66.7% | `01fe1eca99` |
| [🔴 `phase4_fold2_xor8_math_qwen4b`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_xor8_math_qwen4b.json) | F2 | F2 · 8-State (v0,v+,v-) + 16-Gate Bool (math) | `Qwen3.5-4B` | Error AUROC | 87.7% | 88.9% | +1.2 pp | 0.0% → 0.0% | `767132ab87` |
| [🔴 `phase4_fold2_xor8_science_qwen4b`](https://github.com/Atlas3DSS/PVF-T-0/blob/main/evidence/phase4_fold2_xor8_science_qwen4b.json) | F2 | F2 · 8-State (v0,v+,v-) + 16-Gate Bool (science) | `Qwen3.5-4B` | Error AUROC | 84.7% | 84.5% | -0.2 pp | 0.0% → 0.0% | `851000722d` |

---

**Verify every file locally:** `sha256sum -c SHA256SUMS.txt` · **Interactive site:** https://atlas3dss.github.io/PVF-T-0/
