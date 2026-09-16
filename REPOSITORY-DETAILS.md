# GitHub repository details

Display name: **TrendScope — Market Data Lab**

Suggested repository name: `trendscope-market-lab`

Description (paste in About):

A historical-price exploration lab with local CSV import, linear trend visualization, and chronological holdout evaluation.

Topics (enter separately):

`time-series data-visualization linear-regression stock-analysis pandas scikit-learn javascript`

Website: paste your actual Vercel deployment URL after deploying. A suggested slug is not a reserved or deployed domain.

In About, keep Deployments enabled. Show Releases or Packages only if you use those features.

## Rename after pushing

In the existing GitHub repository, open Settings → General → Repository name. Enter `trendscope-market-lab` and choose Rename. Then, inside your local Git clone:

```powershell
git remote set-url origin https://github.com/SOLANKYYY/trendscope-market-lab.git
python scripts/update_repo_links.py trendscope-market-lab
python scripts/build_standalone.py
git add .
git commit -m "Update repository links after rename"
git push
```

Update the connected repository in Vercel if necessary and check the live Source link. This package has not changed your remote repository.
