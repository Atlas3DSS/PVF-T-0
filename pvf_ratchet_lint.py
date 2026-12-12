#!/usr/bin/env python3
"""Zero-Chrome Deterministic Statistical Ratchet Linter (PVF-T-0).

Operationalizes the exact finite-sample bounds converged on across clinical biostatistics,
adaptive data analysis, industrial QC, and metascience — zero dependencies beyond Python stdlib:
  - Exact two-sided discrete binomial McNemar p-value (Rom & McTague 2020; Baas et al. 2025)
  - 3-look O'Brien-Fleming alpha-spending cutoffs (O'Brien & Fleming 1979; Lan & DeMets 1983)
  - Holm-Bonferroni multiplicity threshold across simultaneous active arms
  - Russo-Zou mutual-information adaptive bias floor sqrt(b * ln(2) / (2 * n)) (Russo & Zou 2020)
  - Small-N Type-M / winner's-curse warning (Bassler JAMA 2010; Gelman & Carlin 2014)
  - Two-sided general capability lock |Delta X_mcq| <= 0.05
"""
from __future__ import annotations

import argparse
import json
import math
from typing import Any

OBF_3LOOK_P = {1: 0.0005, 2: 0.0141, 3: 0.0451}  # Two-sided alpha=0.05, equally spaced K=3


def exact_mcnemar_p(w2r: int, r2w: int) -> float:
    n_d = w2r + r2w
    if n_d <= 0:
        return 1.0
    k = min(w2r, r2w)
    tail = sum(math.comb(n_d, i) for i in range(k + 1)) / (2.0 ** n_d)
    return min(1.0, 2.0 * tail)


def russo_zou_bias_floor(n: int, bits_leaked: float) -> float:
    if n <= 0 or bits_leaked <= 0.0:
        return 0.0
    return math.sqrt(bits_leaked * math.log(2.0) / (2.0 * n))


def lint_result(
    n: int,
    w2r: int,
    r2w: int,
    fold: int = 1,
    k_active_arms: int = 1,
    bits_leaked: float | None = None,
    delta_x_mcq: float = 0.0,
    s0_logit_diff: float = 0.0,
    unscheduled_peek: bool = False,
) -> dict[str, Any]:
    if fold not in (1, 2, 3):
        raise ValueError("Hard cap violated: fold must be in {1, 2, 3}.")
    b = float(fold) + math.log2(max(1, k_active_arms)) if bits_leaked is None else float(bits_leaked)
    delta = (w2r - r2w) / max(1, n)
    p_exact = exact_mcnemar_p(w2r, r2w)
    obf_p = OBF_3LOOK_P[fold]
    holm_p = obf_p / max(1, k_active_arms)
    rz_floor = russo_zou_bias_floor(n, b)
    worst_se = 0.5 / math.sqrt(max(1, n))

    hard_fails: list[str] = []
    warnings: list[str] = []
    if abs(delta_x_mcq) > 0.05:
        hard_fails.append(f"TWO_SIDED_X_MCQ_LOCK_FAILED: |delta_x_mcq|={abs(delta_x_mcq):.4f} > 0.05")
    if abs(s0_logit_diff) > 0.0:
        hard_fails.append(f"BIT_EXACT_K0_FAILED: s0_logit_diff={s0_logit_diff}")
    if delta <= 0.0:
        hard_fails.append(f"NON_POSITIVE_NET_DELTA: w2r={w2r} <= r2w={r2w} (delta={delta:+.4f})")
    if r2w > 0 and (w2r / max(1, r2w)) < 1.5:
        warnings.append(f"BOTH_POLES_TAX: high false-reject ratio r2w={r2w} vs w2r={w2r}")
    if n < 500:
        warnings.append(f"SMALL_N_TYPE_M_WARNING: n={n} < 500 (SE<= {worst_se:.3f}); discount effect magnitude until 0-bit fresh draw n>=500 (Bassler 2010; Gelman & Carlin 2014)")
    if unscheduled_peek:
        warnings.append("UNSCHEDULED_PEEK: pre-scheduled OBF invalid; require predictable fractional-Kelly (<=0.5 f*) e-process E_t >= 20 (Waudby-Smith & Ramdas 2024)")

    clears_p = p_exact <= holm_p
    clears_rz = delta >= rz_floor
    if hard_fails:
        verdict = "FAIL"
    elif clears_p and clears_rz and not unscheduled_peek:
        verdict = "PASS_SCREEN" if n < 500 else "PASS_CONFIRMED"
    else:
        verdict = "IN_THE_FUZZ"

    return {
        "verdict": verdict,
        "n": n,
        "fold": fold,
        "k_active_arms": k_active_arms,
        "w_to_r": w2r,
        "r_to_w": r2w,
        "net_delta": round(delta, 4),
        "exact_mcnemar_p": round(p_exact, 6),
        "obf_holm_alpha_cutoff": round(holm_p, 6),
        "clears_exact_obf_holm": clears_p,
        "bits_charged": round(b, 3),
        "russo_zou_bias_floor": round(rz_floor, 4),
        "clears_russo_zou_floor": clears_rz,
        "worst_case_bernoulli_se": round(worst_se, 4),
        "hard_fails": hard_fails,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="PVF-T-0 Zero-Chrome Statistical Ratchet Linter")
    ap.add_argument("--self-test-only", action="store_true")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--w2r", type=int, default=0)
    ap.add_argument("--r2w", type=int, default=0)
    ap.add_argument("--fold", type=int, default=1)
    ap.add_argument("--k-arms", type=int, default=1)
    ap.add_argument("--bits-leaked", type=float, default=None)
    ap.add_argument("--delta-x-mcq", type=float, default=0.0)
    ap.add_argument("--s0-diff", type=float, default=0.0)
    ap.add_argument("--unscheduled-peek", action="store_true")
    args = ap.parse_args()

    if args.self_test_only:
        r_fuzz = lint_result(n=200, w2r=12, r2w=4, fold=1, k_active_arms=3)
        r_pass = lint_result(n=200, w2r=32, r2w=2, fold=2, k_active_arms=3)
        r_leak = lint_result(n=200, w2r=32, r2w=2, fold=2, k_active_arms=1, delta_x_mcq=0.25)
        assert r_fuzz["verdict"] == "IN_THE_FUZZ"
        assert r_pass["verdict"] == "PASS_SCREEN"
        assert r_leak["verdict"] == "FAIL"
        print(json.dumps({"self_test_ok": True, "fuzz_case": r_fuzz["verdict"], "pass_case": r_pass["verdict"], "leak_case": r_leak["verdict"]}, indent=2))
        return 0

    res = lint_result(
        n=args.n, w2r=args.w2r, r2w=args.r2w, fold=args.fold,
        k_active_arms=args.k_arms, bits_leaked=args.bits_leaked,
        delta_x_mcq=args.delta_x_mcq, s0_logit_diff=args.s0_diff,
        unscheduled_peek=args.unscheduled_peek,
    )
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
