# jp-pr-calculator

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21650248.svg)](https://doi.org/10.5281/zenodo.21650248)




An unofficial calculator for the **drafted** 2026 tightening of Japan's permanent-residency
(永住許可) requirements. Trilingual — 日本語 / 繁體中文 / English — in a single self-contained HTML
file: no build step, no dependencies, no external network requests.

**Live:** <https://www.samyip.net/jp-pr-calculator/>

> **This is not law.** It models the draft revised guideline published by the Immigration
> Services Agency on 4 August 2026 (e-Gov consultation case 315000140, closing 4 September
> 2026). The draft is a consultation document, not settled law, and its revision date is still
> blank. Figures for the income level are not
> published, and the government has not said which income statistic "the average Japanese
> household" is meant to track. Treat every figure as a rough guide and consult an immigration
> specialist about your own case.

## What it models

Two gates, both adjustable:

1. **Income gate** — is your annual income at or above the average Japanese household?
   Default benchmark: 国民生活基礎調査 全世帯平均所得 **¥5,752,000** (2024 income, published
   2026-07-15). Other candidate statistics are selectable, because the reporting does not say
   which one applies.

2. **Pension gate** — does your projected public pension reach what a 30-year 厚生年金 enrollee
   on that same average income would receive? Any shortfall is converted into a financial-asset
   figure.

It also ships quick-reference tables (enrollment years → minimum income; age on arrival → the
general 10-year route), routes by residence status, the full formula set, every source with
verbatim quotations, and a **1080×1350 PNG export** of your inputs and results.

### Key parameters

| Parameter | Value | Source |
| --- | --- | --- |
| Benchmark household income (default) | ¥5,752,000 | 厚生労働省 国民生活基礎調査 (2024 income) |
| 基礎年金 満額 FY2026 | ¥847,296 | 日本年金機構 |
| 報酬比例 乗率 | 5.481 / 1000 | 日本年金機構 |
| 標準報酬月額 cap | ¥650,000 | 日本年金機構 |
| 標準賞与額 cap | ¥1,500,000 | 日本年金機構 |

All displayed figures come from a single embedded parameter block with its citations attached;
the arithmetic is deterministic and mirrored by a separate generator, so the tables and the
interactive result cannot drift apart.

### Assumptions that are the author's, not the government's

- **Y_cap** — the conversion from an annual pension shortfall to a required asset holding
  (default 25 years) is an **author's assumption**, flagged as such everywhere it appears. The
  reporting gives no conversion rule.
- **P1 / P2** — how the benchmark treats a 30-year enrollee's *basic* pension is genuinely
  ambiguous, so both readings are selectable: P1 (default) counts 360/480 months; P2 assumes the
  full amount.
- Transitional additions, dependent additions, the earnings test for working pensioners,
  wage/price indexation, social-security totalization and lump-sum withdrawals are out of scope.
  Nominal income is held constant. Standard-remuneration grades are approximated as continuous.
- Verbatim quotations from the source reporting **stay in Japanese in all three languages** — a
  translated quotation would no longer be the evidence.
- The Yomiuri and Asahi accounts of the *effective timing* differ. That discrepancy is real, is
  quoted verbatim in the tool, and is deliberately left unreconciled.

## What's in here

```
index.html                     the tool — one self-contained file, no build step, no dependencies
params/params.json             every displayed figure, with publisher, URL and verbatim quotation
params/fastview.json           the reference tables, generated (never hand-edited)
scripts/generate_fastview.py   deterministic generator; mirrors the in-page maths independently
research/RESEARCH.md           the verified findings behind params.json, with confidence markings
CITATION.cff · .zenodo.json    citation and deposit metadata
LICENSE · LICENSE-CONTENT.md   MIT (code) · CC BY 4.0 (data and prose)
```

### Reproducing the figures

The arithmetic exists twice, on purpose: once in the page and once in Python. Re-derive the
reference tables from the parameters and check them against what the tool ships:

```sh
python3 scripts/generate_fastview.py     # rewrites params/fastview.json and prints the tables
git diff --exit-code params/fastview.json   # no diff = the published tables reproduce exactly
```

The generator carries sanity anchors (the required income at exactly 360 months must equal the
benchmark itself; the curve must be monotonic), so a silent break in the maths fails loudly.

## Usage

Open `index.html` in a browser, or drop it on any static host — it is one file. Nothing is
uploaded: every calculation runs locally, and the PNG export is drawn client-side on a canvas.

Fonts (Manrope, Fira Code) are embedded as base64 `@font-face`, so the page also renders
correctly offline and inside a strict Content-Security-Policy.

### No analytics, no network calls

This build contains **no analytics, no telemetry and no third-party scripts**, and makes **zero
network requests** — fonts are embedded, so the page is fully functional offline and under a
strict Content-Security-Policy. Nothing you type is transmitted anywhere, and the PNG export is
drawn locally on a canvas.

The copy deployed at samyip.net additionally carries the author's site-analytics tag; this
repository is built without it, so a fork can be deployed as-is.

## Updating the parameters

The draft publishes no monetary figures, so the income levels in the
embedded `params-data` JSON block need to be refilled and the reference tables regenerated. Until
then the tool substitutes published statistics and labels every substitution.

## Licence

Dual-licensed, because this repository mixes software with researched content:

- **Code** — the HTML, CSS and JavaScript: [MIT](LICENSE).
- **Content and data** — the compiled parameter set, the reference tables, and the prose:
  [CC BY 4.0](LICENSE-CONTENT.md).

The underlying government figures are not themselves copyrightable; the licence covers the
compilation, curation and documentation. No source publisher endorses this tool or anything
derived from it.

Embedded fonts are third-party and carry their own terms: **Manrope** and **Fira Code** are both
under the SIL Open Font License 1.1.

## Citation

See [`CITATION.cff`](CITATION.cff). Concept DOI: [10.5281/zenodo.21650248](https://doi.org/10.5281/zenodo.21650248). Releases are archived on Zenodo; cite the **concept DOI**,
which always resolves to the newest version, unless you specifically mean the draft-stage
snapshot you are reading.

> **If you cite this, cite what it is.** Version 2.0.0 models the *published draft* of
> 4 August 2026, read from the primary text. It is not the final guideline. A
> version reflecting the official text will follow once that text is published.

## Author

Sam Yip (葉錦龍) — [samyip.net](https://www.samyip.net/) ·
[@hksamyip](https://x.com/hksamyip) · [Patreon](https://www.patreon.com/cw/samyip)
