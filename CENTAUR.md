# CENTAUR.md — Human + AI Experimental Protocol (`PVF-T-0`)

This repository is the live output of a **Centaur** workflow: a human researcher supplying fast structural hypotheses and adversarial reality checks paired with AI agents executing literature collision audits, pre-committed falsification gates, and GPU runs.

## Operating Rules

1. **Prior = `ASSUME CRAP`:** Every mechanism starts as assumed ineffective (`p = 0.5`, `H_b = 1.0` bit) until GPU evidence clears a matched control and null test.
2. **Pre-committed TRUE / FALSE mirror gates:** Exact pass (`TRUE_MIRROR`, `bit = 1`) and fail (`FALSE_MIRROR`, `bit = 0`) thresholds are frozen in [`evidence/MICRO_SHANNON_LEDGER.json`](evidence/MICRO_SHANNON_LEDGER.json) **before** GPU runs land. No post-hoc goalpost moves.
3. **Bounded `3 × 3` dyad:**
   - **Thought side (`<= 3` folds):** Intuition &#x2192; literature & failure-wall check &#x2192; pre-committed TRUE/FALSE gate &#x2192; stop theorizing and run on GPU.
   - **Glass side (`<= 3` folds):** `Fold 1` assume-crap baseline &#x2192; `Fold 2` surgical 1-change counter-test + marginal-gain knee &#x2192; `Fold 3` final confirmation &#x2192; hard commit or retire.
4. **Hard capability & regime locks:**
   - General capability drift must stay within `|Delta X_mcq| <= 5 pp` (two-sided: both forgetting drops *and* evaluation-set replay leaks fail the gate — see red dot `C5_GSM_4B`, where our gate immediately caught an `X_mcq` replay leak and blocked it from contaminating `Fold 2`).
   - **Regime 1 (Pure Neural `0`-CoT)** is plotted strictly separately from **Regime 2 (Tool / Verifier / Scaffold)** so test-time compute is never misrepresented as zero-thought depth.
5. **Show failures alongside wins:** Every red dot stays in the chart with its exact foul string and raw JSON link so other teams do not repeat dead ends.

*Last deterministic sync: `2026-12-12T21:37:45Z` · Back to [`README.md`](README.md) · Machine contract: [`AGENT.md`](AGENT.md)*
