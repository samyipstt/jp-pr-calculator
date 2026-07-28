# jppr-cal — Verified Research Findings (2026-07-25)

Method: 4 web-grounded agents; primary go.jp sources fetched and read (PDFs pulled with curl
and parsed with pdftotext where WebFetch garbled Shift-JIS); verbatim quotes retained in
`raw-findings-20260725.json`. Confidence levels are the agents' own honest markings.

## A. Income benchmarks (「日本人世帯の平均収入」candidates)

| # | Statistic | Value | Year | Source | Confidence |
|---|---|---|---|---|---|
| 1 | 国民生活基礎調査 全世帯平均所得 | **575.2万円** | 2024所得, 公表2026-07-15 | MHLW k-tyosa25/dl/03.pdf | fetched-and-read |
| 2 | 同 中央値 | 451万円 | 2024所得 | same | fetched-and-read |
| 3 | 同 児童のいる世帯平均 | 857.3万円 | 2024所得 | same | fetched-and-read |
| 4 | 同 高齢者世帯以外平均 | 700.7万円 | 2024所得 | same | fetched-and-read |
| 5 | 同 高齢者世帯平均 | 336.1万円 | 2024所得 | same | fetched-and-read |
| 6 | 同 平均以下の世帯割合 | 61.5% | 2024所得 | same | fetched-and-read |
| 7 | 同 前年値（参考） | 536.0万円 (+7.3%は調査開始以来最高の伸び) | 2023所得 | same | fetched-and-read |
| 8 | 国税庁 民間給与実態統計 平均給与 | 478万円 | 令和6年分 | NTA minkan2024/pdf/R06_001.pdf | fetched-and-read |
| 9 | 家計調査 勤労者世帯実収入 | 653,901円/月 (年換算784.7万は当方計算) | 2025平均 | stat.go.jp fies_gaikyo2025.pdf | fetched-and-read |

**No official source defines which statistic the new guideline means.** The phrase appears in
no official text as of 2026-07-25; it exists only in Yomiuri/Asahi/Kyodo reporting.

## B. Pension parameters

| # | Item | Value | Source | Confidence |
|---|---|---|---|---|
| 10 | 老齢基礎年金満額 令和8年度 (≤67歳) | 70,608円/月 = **847,296円/年** | nenkin.go.jp 2026/202604/0401 | fetched-and-read |
| 11 | 同 令和7年度 | 69,308円/月 = 831,700円/年 | nenkin.go.jp 2025/202504/040102 | fetched-and-read |
| 12 | 報酬比例（平成15年4月以後） | 平均標準報酬額 × 5.481/1000 × 月数 | nenkin.go.jp yougo/hagyo/hoshuhirei | fetched-and-read |
| 13 | 標準報酬月額上限 | 65万円 (32等級); 2027/9→68万, 2028/9→71万, 2029/9→75万 (2025改正法) | 社労士系二次資料が一致 (MHLW PDF 取得不能) | secondary-converging |
| 14 | 標準賞与上限 | 150万円/回 (厚年法24条の4) | 二次資料 | secondary |
| 15 | 基礎年金比例 | 満額 × 納付月数/480 | 制度共通 (二次で検算) | secondary (uncontroversial) |
| 16 | モデル年金 令和8年度 (夫婦2人) | 237,279円/月 | nenkin.go.jp | fetched-and-read |
| 17 | 20〜59歳の全居住者は国籍を問わず公的年金加入義務 | 厚生年金 or 国民年金 | nenkin.go.jp gaikoku_nenkin | fetched-and-read |

## C. The reported guideline revision

- **Asahi 2026-07-24** (scoop): income above 日本人世帯平均 + pension expectation at the level
  a 30-year 厚生年金 enrollee **at that income level** would receive. Revision dated
  2026-10-01; applies to applications from 2027-04; **income level also applied to
  applications from 2026-04 onward**.
- **Yomiuri 2026-07-25**: same two gates; pension shortfall coverable by financial assets
  (「不足分を賄えるだけの資産」); 「年収要件は10月、その他は来年4月から適用」; spouse special
  route 婚姻3年→5年・在留1年→3年; negative evaluation for 義務教育不就学 and 制度・慣習への
  理解不足; background = 生活保護 receipt after PR.
- **Kyodo 2026-07-25** independently corroborates (徳島新聞・沖縄タイムス掲載).
- **Timing discrepancy is real** (verbatim quotes differ); Asahi/Kyodo wording was fetched
  twice independently; Yomiuri text came via proxy fetch (yomiuri.co.jp blocks direct fetch).
- NHK/Mainichi/Jiji own-version articles: **not located** as of 2026-07-25 (not proof of absence).
- No e-Gov パブコメ for this revision (the guideline is 審査基準, pubcomm may not be required).
  The only open ISA pubcomm (2026-07-03) is the separate **fee increase** 政令案
  (永住申請 1万→約20万円, 施行目標2026-10-01; figures from secondary source).

## D. Current guideline baseline (令和8年2月24日改訂, in force)

- Three statutory requirements verbatim confirmed; **no numeric thresholds** anywhere.
- Routes confirmed verbatim: 原則10年(就労等5年, 技能実習・特定技能1号除外) / 配偶者 婚姻3年+
  在留1年・実子等1年 / 定住者5年 / 難民・補完的保護 認定後5年 / 高度専門職 70点3年・80点1年 /
  特別高度人材(J-Skip)1年 / 地域再生法案件3年 / 我が国への貢献5年.
- **Spouses/children of Japanese・PR・special-PR are exempt from requirements (1) and (2)**
  (independent livelihood) under the current text — how the new income gate interacts with
  this exemption is unreported.
- 公的義務 (税・年金・保険料・届出) compliance already required; late payment negatively
  evaluated even if settled by application time.
- 在留期間3年を「最長期間」とみなす経過措置は2027-03-31まで。
- 高度専門職ポイント特例 affected? **Open question — no outlet addresses it.**
- Practitioner heuristics for current income practice (explicitly unofficial): 300万〜400万円
  + 扶養1人 50〜80万円 (officeohno.com / eijuu.kyoka-ok.com / visa-sos.com).

## E. Context

- 2026-07-24 関係閣僚会議: two new WGs under the existing 有識者会議 (量的管理 WG chaired by
  大橋弘; 日本語・生活オリエンテーション WG chaired by 高橋進); basic policy due FY2026-end;
  ISA staffing +230; foreign residents ~412万 (end-2025). Meeting details are media-sourced
  (kantei/cas.go.jp primary pages not yet locatable).
- Policy trajectory since Nov 2025 (Nikkei): language requirements, naturalization 5→10年
  under review since Jan 2026.


---

> **Note added for the public release.** `raw-findings-20260725.json`, the raw multi-agent research
> log referenced above, is **not** included in this repository. Every figure it supports is carried
> in `params/params.json` together with its publisher, source URL and, where applicable, a verbatim
> Japanese quotation. Nothing in the tool depends on the omitted file.
