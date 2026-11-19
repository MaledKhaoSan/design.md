# Eval Blog

**Best for:** a benchmark or evaluation write-up: a ranked leaderboard first, then model comparison, then the article that explains it. Trigger words: "Eval Blog", "eval page", "leaderboard page", "compare models".

This is a **page assembled from components**, not an SVG diagram. Do not redesign layout per request. Pick components, build, then fill every `[EDIT]`.

```bash
python3 scripts/build-eval-blog.py leaderboard-table compare-specs compare-scores -o eval.html
python3 scripts/build-eval-blog.py --list
```

Components live in `assets/eval-blog/`. `base.html` is the shell (tokens, header, article, footer). Every other file is one component: a `<style>` block plus an HTML fragment, standalone and independent. Components render in the order given. `assets/template-eval-blog.html` is the default build (`leaderboard-bar` + `compare-table` + `article-cards`).

## Pick components

| Need | Component |
|---|---|
| Simple ranking, one score | `leaderboard-bar`: rank chip, name, score bar, Δ vs previous |
| Ranking as a picture, 4–8 items | `leaderboard-columns`: vertical bars left to right, top one accent |
| Many models (8–30) in one picture, brand colors, logo under each bar, hatched = no public API | `leaderboard-bench`: height = score / max, `--c` sets the brand color, `.nopi` hatches the bar |
| Dense ranking, many metrics (tokens, cost, speed), tabs and score key | `leaderboard-table`: score bar inside the cell, All/Open/Closed filter, NEW tag, Deploy button |
| Verdict cards + pros/cons per model, Thai prose explanations | `compare-table`: 3 highlight cards, then models as columns with Accuracy, ข้อดี, ข้อเสีย, ความเร็ว, ค่าใช้จ่าย |
| Spec sheet: organization, license, context, pricing, capability checks | `compare-specs`: property rows, group rows, `—` for no data, `✓` for yes |
| Related posts / other evals as cards: line illustration, date, title, byline (renders below the article) | `article-cards`: 2–4 pastel cards, variants lilac (default), sky, mint, blush |
| Scores per task with ± error and cost, nested categories | `compare-scores`: score bar per cell, `.subrow` mini bars, `td.best` highlights the winner |

Typical combos: OCR or text eval → `leaderboard-bar` + `compare-table`. Vendor model eval → `leaderboard-table` + `compare-specs` + `compare-scores`.

## Rules

- **Order:** header, leaderboard, compare, article (white document frame), article cards, footer. Header and article come from `base.html`.
- **Leaderboard sorted descending.** Bar width or height = score / 100 (or score / max; say so in the subtitle). If lower is better (CER, latency), sort ascending and state "lower is better" in the subtitle. Never invert a bar silently.
- **One accent:** only rank 1 uses `accent`. Pastel fills are surfaces behind `ink` text, never data encoding by color alone.
- **Score key colors:** ≥75 good, 40–74 mid, <40 low, always with the number printed in the cell.
- **Missing data:** `—` with a screen-reader label, never blank, never `0`.
- **Color is never the only signal:** deltas carry ▲ ▼, pros/cons carry + and −, checks carry ✓.
- **Every cell may hold prose or a list**, so explanations always fit. Add or remove rows and 3–5 model columns freely.
- **Charts and diagrams** go in a `<figure>` in the article, from the other types in this skill, same skin.
- **Thai first:** `lang="th"`, Sarabun is in every font stack. Thai labels use sans with no tracking and no uppercase. Floor of 14px for body copy.
- Dark mode is built in (`prefers-color-scheme` and `data-theme`). Do not hardcode colors outside the `:root` tokens, except the fixed pastel fills noted in each component.
- **Adding a component:** create `assets/eval-blog/<name>.html` as `<style>` + fragment (scope selectors with a unique prefix so it cannot leak into others), then run `--list`.

## Icons

Saved locally in `assets/eval-blog/icons/` (96px PNG) with sources in `icons/icons.json`: `gemini`, `typhoon`, `azure`, `openthai`. `paddle` is registered but has no file yet. Use an icon by writing `<img src="{{icon:gemini}}" alt="">` in a component; `build-eval-blog.py` inlines it as a data URI, so the built page works anywhere with no hotlinks. To add one, save `icons/<name>.png` (square, about 96px) and add its entry to `icons.json`. Icons sit on a pastel tile, so transparent and white-background logos both work.
