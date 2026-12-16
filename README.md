# Price Trend Analysis with OLS

The analysis fits a straight-line trend to historical closing prices. Explore the fictional sample or import a local CSV, then see how the fitted line performs on later dates.

**By Solanki Om Narendra · [SOLANKYYY](https://github.com/SOLANKYYY)**

**[Open OLS Trends and explore the historical trend](https://trendscope-market-lab.vercel.app/)** · [Dataset notes](DATASET.md) · [Validation](VALIDATION.md) · [Source history](research/SOURCE.md)

## Try the experiment

1. Explore the fictional series or import a CSV with a date and closing-price column.
2. Inspect the fitted trend and the observations it was trained on.
3. Compare the line with the later observations reserved for evaluation.

## Run locally

Open `OPEN-ols-price-trend-analysis.html` for a self-contained version. To browse the full site, run the following command from the repository root and open [the local website](http://localhost:8000/docs/).

```sh
python -m http.server 8000
```

## Evidence and evaluation

No dataset benchmark is claimed. The default series is fictional. Imported CSV metrics are computed locally in the browser with a chronological split.

The [browser tests](tests/test.cjs) check the calculation using known inputs and expected outputs.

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
| `docs/data.js` | Static configuration for the page |
| `scripts/` | Reproduction and standalone-page builder |
| `research/original/` | Original code/data snapshots |
| `research/` | Provenance and evaluation notes |
| `tests/` | Numeric parity and interaction checks |
| `OPEN-ols-price-trend-analysis.html` | Self-contained main-page preview |

The [original Python experiment](main.py) and the [browser calculation](docs/logic.js) are both available for inspection. The browser fits each series directly from its observations.

## Interpretation and limitations

### Is this a stock forecast or live quote service?

No. The demo provides educational trend extrapolation. It has no live feed, trading execution, confidence interval or investment recommendation.

### What does the original Python script do?

It requests Alpha Vantage daily adjusted data, draws candlesticks and fits a line over the full series. It has no holdout evaluation.

### What needs attention in the original script?

Use io.StringIO instead of pd.compat.StringIO, keep API keys outside source code, and handle network/API errors. The adjusted-daily endpoint can require a premium plan; see provider documentation.

## Hosting

The hosted site serves the static files in [docs](docs/). The [deployment guide](DEPLOYMENT.md) explains how to publish your own copy.

## Attribution and licensing

Original project: SOLANKYYY. Existing code and dataset licenses, where present, continue to apply. This kit does not assign a new license to third-party data or imply that undocumented data is unrestricted. Review upstream provenance before redistributing data independently.
