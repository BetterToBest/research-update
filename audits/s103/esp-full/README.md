# Full-seed ESP check on an always-on machine (S103, D43)

`run.sh` runs the check the S103 part-2 record left open (section 6): the ESP detector on every seed (1-500) of round 2's readings (part S, 6 folders) and financed rows (part F, 6 folders), on the study's engine `104691f` with the S103 patches (`patch.py`, `patch_esp.py`, `patch_trace.py`) and every switch off except the detector, by the published command (`--procs=4`), in pieces of 25 seeds. With no fix on, every value must equal the published one; the detector logs each year the ESP pool had no wage weight (the v5.9.23 defect). About 135 hours of 4 x86 cores at the local test's pace (about 7 hours per 20-year readings folder, 14 per 40-year one, 8 and 16 for the financed folders); on Oracle's ARM cores perhaps 6 to 8 days.

**Parity first.** Before anything else it reruns the published main rows (Reference, 20 years, all 500 seeds, one shard, as published) and compares every value with the published folder. On a machine of another architecture (ARM) this is the test that it reproduces the published numbers exactly; if any value differs, it stops and nothing else runs.

Inputs are pinned: Node 22.22.0 (SHA-256 from nodejs.org, x64 and arm64), the engine commit, the job scripts at compassionism-simulation `0d10e44`, and the 13 published folders from OSF project 7v5ur (`published.txt`: SHA-256 of each tarball, then each folder's own `SHA256SUMS`). It needs no keys and no login: everything it fetches is public, and it sends nothing anywhere.

Each piece writes `state/<folder>.<seeds>.json` (values compared, differing values, seeds with an ESP year, seconds), so a stop or reboot loses at most the piece in progress; `start` resumes. A `@reboot` crontab line restarts it and is removed when the run ends. The result is `~/esp-check/esp-check-result.tar.gz` (pieces, ESP logs, call traces, machine, progress log, `SHA256SUMS`), and a short result block to copy back.

## Steps on Oracle Cloud (Always Free): no SSH, no keys

1. Console, Compute, Instances, **Create instance**.
   - Image: **Canonical Ubuntu** (22.04 or 24.04).
   - Shape: **Ampere, VM.Standard.A1.Flex, 4 OCPUs, 24 GB** (the whole Always Free allowance; marked "Always Free-eligible").
   - Network and boot volume: the defaults. SSH keys: any choice; none is needed.
   - **Show advanced options**, tab **Management**, **Initialization script**, **Paste cloud-init script**, and paste:
     ```
     #!/bin/bash
     export HOME=/root
     command -v git >/dev/null || { apt-get update -qq; apt-get install -y -qq git; }
     cd /root && git clone --depth 1 https://github.com/BetterToBest/research-update && bash research-update/audits/s103/esp-full/run.sh start
     ```
   - **Create**. If it says "Out of capacity", choose another availability domain or try again later.
2. That is all. The machine sets itself up on first boot and starts the run; it restarts itself after a reboot.
3. To look at it (any time, in the browser): the instance's page, **Console history** (under Resources), **Capture console history**, then **View**. Lines that start `ESP-CHECK` are the run's progress: first `parity passed` (about half an hour after the machine starts), then one `ok` line per piece of 25 seeds (241 pieces).
4. When the last lines show the block between `----- ESP CHECK RESULT (copy from here) -----` and `----- end -----` (on success or on a failure), paste that block into a session. It holds no secrets. Keep the instance until that session has read it; then Terminate the instance.

With SSH instead (optional): `sudo bash /root/research-update/audits/s103/esp-full/run.sh status` shows progress and an estimate of the hours left; `... summary` prints the block.

## Reading the result
- Every folder with `differing 0` and `seeds with an ESP year 0`: the ESP defect reaches no seed of round 2's readings or financed rows; no figure moves. The record's note "checked on seeds 1-2 only" becomes "every seed".
- Part F's bound points (116-125) are already known to reach the defect and were corrected in part 2, so the part-F folders will show seeds with an ESP year; the call traces say whether any lie outside those points.
- `seeds with an ESP year` above 0 (outside those points) with `differing 0`: those seeds reach the defect; the corrected rows (with `S103_ESPFIX=1`, the part-2 method) are then a short rerun of the reached points only, on the session machine; the call traces in the result file map the log to points.
- Any `differing` above 0, or a parity failure: the machine does not reproduce the published values; nothing from it is used, and the check falls back to the default (leave it).

Local test (Nov 30, x86 session machine, `SEEDS=1-2`, `ONLY="s-ref-20 f-ref-40"`): parity passed; every value equal (11,724 main-row, 17,736 readings, 23,344 financed values); ESP years only on the financed folder (its bound points, as known); 6, 101 and 238 seconds.

## S112: the round-2 screen and the supply study (`s112/`)
Same method for the two studies still checked on seeds 1-2 only: `s112/run.sh` (pieces; screen seeds 3-40 in pieces of 2, supply seeds 1-500 in pieces of 25 over rows 0-46 and 52-230, rows 47-51 having been rerun corrected), `notebook.py`, `make.py`, `manage.py` (Kaggle slices, at most two at a time; the first piece of a slice is its parity check, and any differing value stops everything). Engines by full commit id (supply `aa2a4e0c...`, screen `8b96cdd1...`), job scripts at compassionism-simulation `02fe302`, published folders pinned in `s112/published.txt`. Local test, Dec 16: screen block F seed 3 (points 0-7), block S seed 3 (677 s), supply 40-year reference seed 3 (rows 0-3, 52-53): every value equal, no ESP year.
