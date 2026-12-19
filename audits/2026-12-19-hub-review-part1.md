# Hub v2 fresh-eyes review, part 1: the automated pass (S44)

Dec 19, 2026. A script pass over the Research Hub checkout on main (37 pages including wiki and papers). The human-style reading of each page for wording and figures is still to do; this part covers what a program can check.

## Checked and clean
- Every internal link and image that resolves inside the repository (site-absolute links under `/research-hub/` checked against the files): 3 problems of about 250 links.
- Every `<img>` has alt text.
- Every live page has a title; every live page except the Google verification stub has a meta description and a `lang` attribute.
- No PDF is older than its HTML page by more than a day.
- The reader-text check reports no internal codes on the Hub or the root site.

## Found
1. `wiki/index.html` linked its two machine-readable alternates under `/research-hub/`, where they do not exist: fixed (research-hub, step S44 link fix).
2. `papers/corporate-transformation.html` loads `styles.css` from its own folder and there is none: the page is a 10 KB stub next to the real page at the Hub root. Left as it is; decide whether to redirect it or remove it (a URL change, so Duke's call).
3. The machine-readable files lagged the Hub badly (4 of 25 pages in `llms.txt`): fixed (bettertobest.github.io, step S42).
4. **2,892 of 23,118 figures on the Hub still await a correction, relabel or removal, and 2,260 have no basis found** (`data/claims-by-page.md`, new). They concentrate in the drug-policy paper (287 with no basis), the economic modeling paper (276), the independent-financing and government-integration papers (about 60 each) and the BLEI page (51). This is the work list for the paper-bodies step (S25), which edits one paper per session.

## Not done in this part
- A page-by-page reading of wording and figures against their basis class.
- A check that every figure on a page appears in `data/claims.csv` (the ledger was built Nov 28; pages edited since may carry figures it lacks). Rebuild with `tools/extract_claims.py` before relying on it.
