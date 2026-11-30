# S103 part 2: the scripts as run (Nov 29, 2026)

Run on the session machine from a scratch folder (`SCRATCH`, the session's scratchpad `s103p2/`): `eng/<commit>` (the folder's engine, `git archive COMMIT index.html harness.js package.json data dev/tools`, compassionism-simulation `runner/` beside it, the S103 patches applied), `pub/` (the published folders from OSF project 7v5ur, checked), `out/` (the runs), `tab/` (tables), `corr82/` (corrected copies). The paths inside the scripts name that scratch folder; change `S=` to rerun elsewhere.

- `reach.sh`: round 2's readings, seed 1, the store's log and the ESP detector, one process per piece of the published split. `reach_map.py` maps it to points (two engine calls per point, checked with the trace).
- `pieces.sh`: any job, one process per piece, switches from the environment; `map.py` maps a piece's log to points or rows with the call trace (`patch_trace.py`).
- `cmp.sh`, `s82.sh`, `f.sh`, `scr.sh`: the queues (reach, the ESP detector on seed 2, the paths-only comparison on seeds 1-10) for the readings, the supply study, the financed rows and the screen; `cmp_sum.py`, `fsum.sh` summarise a comparison.
- `tail.sh`, `tail2.sh`, `tail3.sh`, `tail4.sh`: the ESP corrections (the supply study's rows 47-51; the financed rows' bound points 116-125 at 40 and 20 years), then the readings' comparison on seeds 11-100.
- `espcheck.py`: a corrected rerun against the published shards, seed by seed (unreached seeds must be identical); `splice.py`: a corrected copy of a published folder; `sumdiff.py`: two summary files leaf by leaf.
- `resume.sh`, `resume2.sh`: the same bound-point corrections and comparison, restarted after the session machine paused (about 16:29 to 20:55; the runs of that time were deleted and rerun whole) and after a background task's two-hour limit (Stress 20 years deleted and rerun whole). `resume2.sh` ran detached, with a waiting task keeping the machine active.
- `corr_r2.sh`: round 2's corrected set (parts M, B and S and the published tables unchanged; the six part F folders spliced with points 116-125) and `dev/tools/s64_tables.py` on it.
- `mesp.sh`: the ESP detector on every seed of round 2's main rows (part M), the published command.
