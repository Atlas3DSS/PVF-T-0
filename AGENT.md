# AGENT.md — Machine Contract, Invariants & Reproduction (`PVF-T-0`)

Audience: coding/research agents, automated verifiers, and external dashboards consuming this repository.

## 1. Deterministic Data Contract

- **Canonical point index:** [`live_points.json`](live_points.json) (`schema: atlas_phase4_live_dashboard/v1`)
  - `points[]`: list of `{"id", "fold", "label", "model", "regime", "metric", "init_val", "land_val", "delta", "x_mcq_init", "x_mcq_land", "status", "verdict", "fouls", "json_relpath", "github_blob_url", "sha256", "extra"}`
  - `horizon_512a_points[]`: Regime 1 pure-neural `0`-CoT multipliers vs `8.75x` target.
  - `cmm_curves[]`: Diminishing-return touch-probe curves (`k = 0..3` loops and `t = 0..2` Boolean probes); empty until Fold-2 JSONs land (never fabricated).
- **Pre-committed gate ledger:** [`evidence/MICRO_SHANNON_LEDGER.json`](evidence/MICRO_SHANNON_LEDGER.json)
- **Raw run evidence:** `evidence/*.json` (sanitized of local machine filesystem prefixes only; zero numerical alteration).
- **Non-off-the-shelf weights, LoRAs & micro-aLoRAs:** [`Atlas3D/PVF-T-0`](https://huggingface.co/Atlas3D/PVF-T-0) · **Full HF Collection (custom adapters + pinned stock base models):** [https://huggingface.co/collections/Atlas3D/pvf-t-0-6b1da3be12c6bd26d1593d44](https://huggingface.co/collections/Atlas3D/pvf-t-0-6b1da3be12c6bd26d1593d44).
- **Cryptographic integrity:**

```sh
sha256sum -c SHA256SUMS.txt
```

## 2. Hard Invariants Checked Automatically

1. **Zero invented data:** Every `LANDED` dot must resolve to an existing file in `evidence/` whose SHA-256 matches `live_points.json` and `SHA256SUMS.txt`. In-flight runs are explicitly marked `status = "IN_FLIGHT"`, `verdict = "PENDING"`, `land_val = null`.
2. **Two-sided capability lock (`|Delta X_mcq| <= 0.05`):** Catches both catastrophic forgetting (`X_mcq` drop) and replay contamination (`X_mcq` inflation).
3. **Bit-exact `k = 0` / `s = 0` toggle:** Adapter/loop interventions must prove `max_abs_logit_diff_vs_frozen_base == 0.0` when disabled.
4. **Sterility lock:** Export fails closed if any local host path, private user ID, or credential token pattern appears in any emitted JSON, SVG, HTML, or Markdown file.
5. **Explicit statistical & contamination limits:** Fast screening sample sizes (`X_mcq` `n = 60`, synthetic `n = 12–16/depth`, real benchmarks `n = 160–200`) carry finite-sample variance (`±1.67 pp` per item on `X_mcq`), and public `GSM8K`/`MBPP` distributions overlap with web pretraining. Promotion past screening requires `n >= 500` held-out validation and dynamic counterfactual flip tests (`G^-`).

## 3. Upstream Peer Credits

All individual components build on or benchmark directly against published literature:
- **No-CoT time-horizon scaling:** Gould et al., *Think Fast* (`arXiv:2606.07157`, 2026)
- **Negative-eigenvalue / Householder linear RNNs:** Grazzi et al. (`arXiv:2411.12537`, 2024); Siems et al., *DeltaProduct* (`arXiv:2502.10297`, 2025)
- **KV-native & activated LoRA critics:** Kuang et al., *KV-PRM* (`arXiv:2607.09153`, 2026); IBM *aLoRA* (`arXiv:2504.12397`, 2025); Jeon et al., *LRAgent* (ICML 2026)
- **Weak/amateur hard-negative generation:** Sheng et al., *Regularized Contrastive Decoding* (EMNLP 2025); Wang et al., *CARE* (`arXiv:2512.19554`)
- **Recurrent depth & fast/slow routing:** Geiping et al., *Huginn* (`arXiv:2502.05171`, 2025); Su et al., *Dualformer* (`arXiv:2410.09918`, 2024); Chen et al., *ReConcile* (2024); *T1* (`arXiv:2504.04718`, ICLR 2026); Deng et al., *iCoT-SI* (`arXiv:2405.14838`, 2024)
- **Epistemic loops, sycophancy, ACH & premortem:** Chandra, Kleiman-Weiner, Ragan-Kelley & Tenenbaum, *Sycophantic Chatbots Cause Delusional Spiraling, Even in Ideal Bayesians* (`arXiv:2602.19141`, 2026); Cheng, Lee, Khadpe, Yu, Han & Jurafsky, *Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence* (*Science*, `10.1126/science.aec8352` / `arXiv:2510.01395`); *InvThink* (`arXiv:2510.01569`); *ContextCraft* (OpenReview); Heuer, *Analysis of Competing Hypotheses* (1999); Platt, *Strong Inference* (*Science*, 1964)
- **Sequential stopping, adaptive holdouts & finite-sample bounds:** O'Brien & Fleming (*Biometrics*, 1979); Lan & DeMets (*Biometrika*, 1983); Bassler et al. (*JAMA*, 2010); Rom & McTague (2020); Baas, Jacko & Villar (2025); Russo & Zou (*IEEE TIT*, 2020 / `arXiv:1511.05219`); Blum & Hardt, *The Ladder* (ICML 2015); Dwork et al., *Thresholdout* (*Science*, 2015); Hardt & Ullman (FOCS 2014); Shafer (*JRSS-A*, 2021); Grünwald, de Heide & Koolen (*JRSS-B*, 2024); Ramdas et al. (*Stat. Sci.*, 2023); Waudby-Smith & Ramdas (*JRSS-B*, 2024); Wang & Ramdas (*JRSS-B*, 2022); Page (*Biometrika*, 1954); Jones, Champ & Rigdon (2004); Gelman & Loken (2013/2014); Gelman & Carlin (2014); Ioannidis (*PLoS Med.*, 2005); Recht et al. (*ImageNetV2*, ICML 2019); Miller et al. (*Accuracy on the Line*, ICML 2021); Kaufmann, Cappé & Garivier (*JMLR*, 2016)

*Last deterministic sync: `2026-12-13T02:58:49Z` · Back to [`README.md`](README.md) · Centaur protocol: [`CENTAUR.md`](CENTAUR.md)*
