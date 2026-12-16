# GitHub repository details

Display name: **Price Trend Analysis with OLS**

Repository name: `ols-price-trend-analysis`

Description (paste in About):

A historical-price exploration lab with local CSV import, linear trend visualization, and chronological holdout evaluation.

Topics (enter separately):

`time-series data-visualization linear-regression stock-analysis pandas scikit-learn javascript`

Website: paste your actual Vercel deployment URL after deploying. A suggested slug is not a reserved or deployed domain.

In About, keep Deployments enabled. Show Releases or Packages only if you use those features.

## Rename after pushing

In the existing GitHub repository, open Settings → General → Repository name. Enter `ols-price-trend-analysis` and choose Rename. Then, inside your local Git clone:

```powershell
git remote set-url origin https://github.com/SOLANKYYY/ols-price-trend-analysis.git
python scripts/update_repo_links.py ols-price-trend-analysis
python scripts/build_standalone.py
git add .
git commit -m "Update repository links after rename"
git push
```

Update the connected repository in Vercel if necessary and check the live Source link. This package has not changed your remote repository.
