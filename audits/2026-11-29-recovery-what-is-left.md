# Recovery of the disabled results repository: what is done, what is left (Nov 29, 2026)

Written so that a later session can carry on if GitHub does not reinstate `BetterToBest/compassionism-sim-results`. Start here, then `audits/2026-11-28-s111-recovery.md` (the full record) and `audits/s111/` (survey script, prompts, name lists).

## Where the recovered results are
- **Zenodo.** Record 10.5281/zenodo.24615619 (published Nov 28; concept DOI 10.5281/zenodo.24615618): 55 folders and the job scripts. **Version 2** (draft 24636474, reserved DOI 10.5281/zenodo.24636474, **full: 100 files, 12.4 GiB, the limit**): everything in version 1 plus the 13 large release folders, the visual suite, the small table folders, the corrected wage decomposition and automation trace, `s171-cfc3322`, and 8 bundle archives holding 228 older folders (the 192 older studies and the 36 older-engine variants). 311 folders in all. **Published by Duke on Nov 29, 2026** (`https://doi.org/10.5281/zenodo.24636474`; Zenodo's record shows publication date 2026-11-28, the date of the first version's metadata). The manifest marks it published, and the pages, reports and specifications in compassionism-simulation (PR 196) and the Hub (PR 45) cite this DOI. A later version needs a new draft, which carries these 100 files forward, so it would have to drop or bundle files to add any.
- **OSF** project 7v5ur: folder `zenodo-24615619` (version 1) and `recovered-results-2026-11-28` (every recovered folder except the 55 of version 1, one tarball each, 242 entries with the checksum list `SHA256SUMS-osf-*.txt`, version 4). The bundles are in Zenodo only.
- **Manifest.** compassionism-simulation `data/results-manifest.json` lists 311 folders with each file's SHA-256, the archive that holds it and the record. `python3 dev/tools/deposit.py check` fails if a page cites a folder the manifest lacks. Folders inside a bundle are added with `deposit.py add-bundle`.
- **Job scripts.** `runner.tar.gz` in the record (S108 checks them).

## What is known to be missing
- **No folder that a page or report cites is missing.** The manifest's `cited_not_deposited` is empty (311 deposited).
- **Caveats on what was recovered:**
  - `s171-cfc3322`: `status.txt` differs from its listed hash (the run's progress log, written after the sums); the archive's `SHA256SUMS` lists 51 of its 103 files.
  - Three older folders had no `SHA256SUMS` of their own (`neec-outside-review`, `v54-fe88599`, `s165-5bf5bcc`); the bundle's `BUNDLE-SHA256SUMS.txt` covers their files.
  - Eleven small table folders (`r2-tables`, `r2-erosion`, `s82-tables`, `s85-tables`, `s93-c3`, `s93-release-tables`, `s94-tables`, `s100-tables` and the visual suite `x2`-`x4`, all `-50bc51d`) list their data files in `SHA256SUMS` but not `run.txt`, `DONE` or `analysis.txt`.
  - Every recovered copy is the one on the `origin/main` of the recovering clone (Nov 23 for the three S93 clones). Anything pushed to the old repository after that and never read by a session is not covered (see the tree comparison below).
- **Unknown unknowns.** The manifest knows only names that pages cite. The two folders `neec-outside-review` and `v54-fe88599` were found in a clone's tree although no page names them, so other uncited folders may exist. **Tree comparison (Nov 29).** Two clones listed the old repository's whole top level: S93 part 3's (origin/main 64b615d, Nov 23 03:20 PST, 309 entries) and the first S93 session's (67a2ed8, Nov 23 12:41 PST, 315 entries; the union is 315). Against the manifest at the time (275 folders): 36 older-engine results folders that no page cites were missing and were complete in part 3's clone (the `f` and `s` variants of round two on `104691f`, S82 on `aa2a4e0`, `eb0969c` and `ab11c05`, S85 on `503fa48`, S94 on `c5682f9`; about 5.6 GB raw); **they are now deposited** in `bundle-older-engine-variants.tar.gz` (2.36 GB, 36 folders, 1,782 files, verified after download). The rest of the 315 are `.github` (the workflow that ran studies on Actions: not wanted), `README.md`, `runner` (deposited as `runner.tar.gz`) and a 65-byte smoke-test file. **So everything in the old repository's tree up to Nov 23 12:41 PST is accounted for.** **Not covered:** anything pushed to the old repository after that (Nov 23 afternoon to Nov 26) and read by no session. Candidates: results folders of the S93 part 5 session (Nov 26) and later pull requests of that day; the sessions that made them are in the table below (ask them for their `git ls-tree --name-only origin/main`, which only lists what their clones fetched).

## If GitHub reinstates the repository
1. Take **one read-only copy** (`git clone --filter=blob:none --no-checkout`, then `git ls-tree --name-only origin/main`). Never run anything there again (no Actions, no study).
2. Compare the top-level names with the manifest's `folders`; deposit every folder not in it as a new version of the record (`deposit.py newversion --record <latest>`, `pack`, `upload`, `add`). Remember Zenodo's limit of 100 files per record version: bundle (`audits/s111/` has the bundle layout) or open a second record.
3. Check each folder against its own `SHA256SUMS`; compare any folder in the manifest with the reinstated copy by its file hashes (`files` in the manifest) to prove the recovered copies equal the originals.

## If GitHub does not reinstate it
1. **Finish the comparison below**: the tree list from the clones gives the names of everything the repository held at the clones' commits. Anything on the list and not in the manifest is the remaining recovery work.
2. **Ask the sessions that still hold clones** (read-only survey first: `audits/s111/survey.sh`; uploads only with Duke's confirmation in that session's chat, into a new-version draft with room under the 100-file limit):

| Session | Clone | Holds |
|---|---|---|
| `session_0141DSHApxEsDbgDAVC33CzR` S93 part 3 | `/home/user/compassionism-sim-results`, `.git` 13 GB, origin/main 64b615d (Nov 23) | the tree of the whole repository at that commit, most folders as git objects |
| `session_0141DSHC9jcwZAXWaEKh9qDJ` S93 part 4 | blob-less clone, origin/main 4c037ed | the small table folders and the visual suite |
| `session_0141DSHA5sQEHFxs422upTMN` S93 part 4 (second) | origin/main 8aebb95 | the automation trace and the wage decomposition |
| `session_0141DSHACr6tCZHFR2E3humt`, `session_0141DSHDq2nscd8LKYCyxZeh` S93 | Duke's earlier prompts | the first 55 folders |
Their machines are kept for days, not forever: the oldest answered at five days. Wave 2 of `audits/2026-11-28-s111-recovery.md` lists older sessions (Oct 13 to Nov 21) that may hold folders from the studies of that time; none has been asked.
3. **Rebuild what no session holds.** Studies are deterministic: the engine commit in the folder name and the command in `run.txt` (or `runner/jobs/*.js` with the manifest's job and seeds) reproduce a folder. Never on GitHub Actions; on the session machine or on the runner of S107.

## Lessons from the recovery
- Zenodo allows **100 files per record version**. Count the draft's files before every batch; read the draft's list after every upload (`deposit.py upload` does not raise on Zenodo's error reply).
- A session will not take a peer session's request to upload as Duke's word: Duke confirms in that session's chat. A read-only survey is accepted without that.
- A partial clone keeps blobs it once fetched as git objects after a folder leaves the sparse checkout; check with `git cat-file --batch-all-objects` and `GIT_NO_LAZY_FETCH=1`, never `git ls-tree -l`.
- Two sessions uploading the same file name to one draft overwrite each other: give each file to one session.
