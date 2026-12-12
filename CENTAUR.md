# CENTAUR.md — Zero-Chrome Blind Research Protocol (`PVF-T-0`)

Operational protocol for running fast human+AI experiments **without needing a PhD in sequential biostatistics** and **without wasting human attention**. Every rule below is enforced mechanically so the human researcher can stay blind while runs execute.

## 5 Deterministic Gates (No Free Lunch)

| Gate | Exact Check Required Before Advancing | What Failure Mode It Blocks |
|---|---|---|
| **0 · Pre-Flight Claim Lint** | Identifiable observable + finite bounded test domain + **step-by-step blind recursive cross-domain lit pull** (breaking out of ML jargon into clinical trials, QC, control theory, intelligence analysis) + dual non-substitutable budget check (`C_gpu <= B_gpu` **AND** `C_human <= B_human`). | Rediscovering solved walls, unfalsifiable claims, attention overload. |
| **1 · Freeze While Blind** | Freeze script SHA-256, `TRUE_MIRROR` / `FALSE_MIRROR` cutoffs, mandatory `Arm 0` (off null), and any mechanistic strata in JSON **before** touching GPU. Enforce `Author != Auditor != Reviewer` and keep Subject 0 blind until the batch resolves (`only interrupt on popped fuses`). | `Garden of Forking Paths` peeking (`Gelman & Loken 2013`), sycophantic drift (`arXiv:2602.19141`). |
| **2 · Finite-Sample Ratchet (`K <= 3`)** | Run [`pvf_ratchet_lint.py`](pvf_ratchet_lint.py): exact discrete two-sided McNemar binomial `p` (no MVN approx at `n=60..200`, `Rom & McTague 2020`), pre-scheduled 3-look **O'Brien-Fleming** cutoffs (`p <= [0.0005, 0.0141, 0.0451]`) + Holm-Bonferroni across `K_arms`, **non-binding** futility only (`FDA 2019`), and **Russo-Zou bit-leakage floor** `sqrt(b * ln 2 / (2n))` (`Blum & Hardt` `<= 1`-bit Ladder). Reject `CUSUM`/`SR` & DP `Thresholdout` at small `n`; reserve fractional-Kelly (`<= 0.5 f*`) `e`-processes strictly for unscheduled peeks. | Early-look Winner's Curse (`Bassler JAMA 2010`), small-`n` false positives, premature killing of slow starters. |
| **3 · Hard Invariants & Both Poles** | Check **both** error poles (`false_survive` AND `R -> W` false-reject), two-sided capability lock `|Delta X_mcq| <= 5 pp` (catches both forgetting *and* replay leaks), and bit-exact `k=0 / s=0` toggle (`diff == 0.0`). Any De Morgan rescue of a red dot is allowed only along a mechanistic factor and re-enters at **Fold 1 under `ASSUME CRAP`** with zero carry-over credit. | Hyper-skepticism (`FT-16`), replay contamination (`FT-23`), post-hoc subgroup shopping. |
| **4 · `0`-Bit Fresh-Draw Vault (`Fold 3`)** | Discount Fold-1/2 magnitudes against Type-M exaggeration (`Gelman & Carlin 2014`). Promote only after one single-shot `0`-bit fresh draw (`n >= 500`) + minimal counterfactual flip `G^-` (`Recht et al. 2019`, `Miller et al. 2021`) -> **HARD COMMIT or BRINE**. | `ImageNetV2`-style fresh-draw collapse (`-4..-14 pp`) and pretraining recall. |

## Run the Zero-Dependency Ratchet Linter Locally

```sh
python3 pvf_ratchet_lint.py --n 200 --w2r 32 --r2w 2 --fold 2 --k-arms 3 --delta-x-mcq 0.0
```

Returns exact discrete McNemar `p`, OBF/Holm cutoff, Russo-Zou floor, small-`N` Type-M warning, and a binary `PASS_SCREEN` / `PASS_CONFIRMED` / `IN_THE_FUZZ` / `FAIL` verdict.

*Last deterministic sync: `2026-12-12T22:59:46Z` · Back to [`README.md`](README.md) · Machine contract: [`AGENT.md`](AGENT.md)*
