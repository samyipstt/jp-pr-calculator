#!/usr/bin/env python3
"""Deterministic fast-view table generator for jppr-cal.

Reads params/params.json (verified reference figures with citations),
computes minimum-income and asset-shortfall tables per DESIGN.md §3,
writes params/fastview.json (consumed by the HTML tool) and prints a
markdown preview. No LLM in the math path.

Run: python3 scripts/generate_fastview.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARAMS = ROOT / "params" / "params.json"
OUT = ROOT / "params" / "fastview.json"


def load_params():
    with open(PARAMS, encoding="utf-8") as fh:
        return json.load(fh)


def pensionable_annual(x, cap_m, cap_b, n_bonus):
    """Approximate annual pensionable compensation under 標準報酬 caps."""
    return min(x, 12 * cap_m + n_bonus * cap_b)


def b_month(x, p):
    """Annual 報酬比例 pension accrued per enrolled month at annual income x."""
    a = pensionable_annual(x, p["cap_m"], p["cap_b"], p["n_bonus"]) / 12.0
    return a * p["k"]


def benchmark(p, h, mode):
    """B: pension of the reference person (30y kosei at income h). DESIGN §3.3"""
    basic = p["F"] * (360.0 / 480.0) if mode == "P1" else p["F"]
    return basic + b_month(h, p) * 360.0


def x_min(months, p, h, mode):
    """Minimum annual income so that continuous enrollment for `months`
    (all kosei+basic) meets the benchmark. DESIGN §3.6.
    Returns (x_required, feasible_below_cap)."""
    if months <= 0:
        return None, False
    basic_self = p["F"] * min(months, 480) / 480.0
    need_earnings = benchmark(p, h, mode) - basic_self
    if need_earnings <= 0:
        return h, True  # pension gate free; income gate binds
    x = need_earnings * 12.0 / (p["k"] * months)
    x = max(x, h)  # income gate still binds
    cap_annual = 12 * p["cap_m"] + p["n_bonus"] * p["cap_b"]
    return x, x <= cap_annual


def shortfall_assets(months, income, p, h, mode):
    """Annual pension shortfall at `income` for `months`, and asset lump sum."""
    basic_self = p["F"] * min(months, 480) / 480.0
    proj = basic_self + b_month(income, p) * months
    s = max(0.0, benchmark(p, h, mode) - proj)
    return s, s * p["y_cap"]


def build(p):
    h = p["H_default"]

    # sanity anchors (DESIGN §5.2)
    x360, ok = x_min(360, p, h, "P1")
    assert ok and abs(x360 - h) < 1.0, f"anchor failed: X_min(360)={x360} != H={h}"
    prev = None
    for m in range(120, 481, 12):
        x, _ = x_min(m, p, h, "P1")
        if prev is not None:
            assert x <= prev + 1e-6, "monotonicity violated"
        prev = x

    table_a = []  # by total years enrolled at 65
    for years in (10, 15, 20, 25, 30, 35, 40):
        m = years * 12
        row = {"years": years}
        for mode in ("P1", "P2"):
            x, feasible = x_min(m, p, h, mode)
            s_at_h, assets_at_h = shortfall_assets(m, h, p, h, mode)
            row[mode] = {
                "x_min": round(x) if feasible else None,
                "feasible": feasible,
                "shortfall_at_H": round(s_at_h),
                "assets_at_H": round(assets_at_h),
            }
        table_a.append(row)

    table_b = []  # arrival age -> apply at +10y (general route), enroll to 65
    for arrive in (22, 25, 28, 30, 33, 35, 38, 40, 43, 45, 48, 50, 53, 55):
        years_to_65 = 65 - arrive
        m = years_to_65 * 12
        x, feasible = x_min(m, p, h, "P1")
        s_at_h, assets_at_h = shortfall_assets(m, h, p, h, "P1")
        table_b.append({
            "arrival_age": arrive,
            "apply_age": arrive + 10,
            "years_by_65": years_to_65,
            "x_min": round(x) if feasible else None,
            "feasible": feasible,
            "shortfall_at_H": round(s_at_h),
            "assets_at_H": round(assets_at_h),
        })

    return {
        "generated_from": "scripts/generate_fastview.py",
        "H_used": h,
        "benchmark_P1": round(benchmark(p, h, "P1")),
        "benchmark_P2": round(benchmark(p, h, "P2")),
        "table_a": table_a,
        "table_b": table_b,
    }


def fmt_man(v):
    return "—" if v is None else f"{v/10000:,.0f}万"


def main():
    p = load_params()["calc"]
    out = build(p)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Benchmark P1 (prorated basic): {fmt_man(out['benchmark_P1'])}円/年")
    print(f"Benchmark P2 (full basic):     {fmt_man(out['benchmark_P2'])}円/年")
    print("\n| 65歳までの加入年数 | 最低年収 (P1) | 最低年収 (P2) | 年収=平均時の不足→必要資産 (P1) |")
    print("|---|---|---|---|")
    for r in out["table_a"]:
        a = r["P1"]
        print(f"| {r['years']}年 | {fmt_man(r['P1']['x_min'])} | {fmt_man(r['P2']['x_min'])} | "
              f"{fmt_man(a['shortfall_at_H'])}/年 → {fmt_man(a['assets_at_H'])} |")
    print("\n| 来日年齢 | 申請可能(10年) | 65歳時加入年数 | 最低年収 (P1) | 年収=平均時の必要資産 |")
    print("|---|---|---|---|---|")
    for r in out["table_b"]:
        print(f"| {r['arrival_age']} | {r['apply_age']}歳 | {r['years_by_65']}年 | "
              f"{fmt_man(r['x_min'])} | {fmt_man(r['assets_at_H'])} |")
    print(f"\nWrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
