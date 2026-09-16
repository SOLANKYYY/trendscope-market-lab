# TrendScope — Market Data Lab

A historical-price exploration lab with local CSV import, linear trend visualization, and chronological holdout evaluation.

**By Solanki Om Narendra · [SOLANKYYY](https://github.com/SOLANKYYY)**

[Original repository](https://github.com/SOLANKYYY/Stock-Analysis-Code) · [Dataset notes](DATASET.md) · [Deployment](DEPLOYMENT.md) · [Repository settings](REPOSITORY-DETAILS.md)

## Explore the website

Open `OPEN-TrendScope.html` for the self-contained main page, or serve the complete website:

```powershell
python -m http.server 8000
```

Visit http://localhost:8000/docs/ . The exported model is bundled; Python training is not needed to view the site. No npm installation, API key, database or backend is required.

## What you can do

- The sample is fictional. CSV columns: date or timestamp, plus close or adjusted_close. No live market feed.
- Inspect dataset facts, evidence and limitations.
- Follow the method from input to output.
- Read the source snapshots and reproduce supported experiments.

## Evidence and evaluation

No dataset benchmark is claimed. The default series is fictional. Imported CSV metrics are computed locally in the browser with a chronological split.

New evaluations use scikit-learn 1.8.0. Full metrics and model conditions, where applicable, are recorded in `research/evaluation.json`. New runs are distinct from historical notebook outputs.

## Tools and architecture

Original: Python, pandas, requests, mplfinance and scikit-learn. Showcase: JavaScript OLS and local CSV parsing.

Website: semantic HTML, responsive CSS, vanilla JavaScript and inline SVG. Inference and calculations run inside the browser. User inputs are not stored or uploaded by this code. The hosting provider may retain ordinary access logs.

## Reproduce

The site uses deterministic JavaScript calculations. No model installation or API key is required.

Optional verification (Node.js required):

```powershell
node tests/test.cjs .
```

After editing HTML, CSS, JavaScript or model data, regenerate the one-file preview with `python scripts/build_standalone.py`.

## Project structure

| Path | Purpose |
| --- | --- |
| `docs/` | Deployable website |
| `docs/logic.js` | Pure calculation functions |
| `docs/data.js` | Exported model/data or empty configuration |
| `scripts/` | Reproduction and standalone-page builder |
| `research/original/` | Original code/data snapshots |
| `research/` | Provenance and evaluation notes |
| `tests/` | Numeric parity and interaction checks |
| `OPEN-TrendScope.html` | Self-contained main-page preview |

Original root-level code in your GitHub repository is preserved when this kit is copied over it. The supplied source snapshots are in `research/original/`. Run historical code only with its original dependencies; the showcase requirements cover the new exporters.

## Interpretation and limitations

### Is this a stock forecast or live quote service?

No. The demo provides educational trend extrapolation. It has no live feed, trading execution, confidence interval or investment recommendation.

### What does the original Python script do?

It requests Alpha Vantage daily adjusted data, draws candlesticks and fits a line over the full series. It has no holdout evaluation.

### What needs attention in the original script?

Use io.StringIO instead of pd.compat.StringIO, keep API keys outside source code, and handle network/API errors. The adjusted-daily endpoint can require a premium plan; see provider documentation.

## Deploy and present

Deploy `docs` as a static site. Follow [DEPLOYMENT.md](DEPLOYMENT.md), then place the actual deployed URL in the GitHub About panel. Suggested repository name: `trendscope-market-lab`. The name is a suggestion, not a completed rename.

## Attribution and licensing

Original project: SOLANKYYY. Existing code and dataset licenses, where present, continue to apply. This kit does not assign a new license to third-party data or imply that undocumented data is unrestricted. Review upstream provenance before redistributing data independently.
