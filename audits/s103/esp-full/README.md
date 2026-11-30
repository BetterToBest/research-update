# Full-seed ESP check on an always-on machine (S103, D43)

`run.sh` runs the check the S103 part-2 record left open (section 6): the ESP detector on every seed (1-500) of round 2's readings (part S, 6 folders) and financed rows (part F, 6 folders), on the study's engine `104691f` with the S103 patches (`patch.py`, `patch_esp.py`, `patch_trace.py`) and every switch off except the detector, by the published command (`--procs=4`), in pieces of 25 seeds. With no fix on, every value must equal the published one; the detector logs each year the ESP pool had no wage weight (the v5.9.23 defect). About 105 hours of a 4-core x86 machine (68 for part S, 37 for part F); on an Ampere ARM machine perhaps 4 to 6 days.

**Parity first.** Before anything else it reruns the published main rows (Reference, 20 years, all 500 seeds, one shard, as published) and compares every value with the published folder. On a machine of another architecture (ARM) this is the test that it reproduces the published numbers exactly; if any value differs, it stops and nothing else runs.

Inputs are pinned: Node 22.22.0 (SHA-256 from nodejs.org, x64 and arm64), the engine commit, the job scripts at compassionism-simulation `0d10e44`, and the 13 published folders from OSF project 7v5ur (`published.txt`: SHA-256 of each tarball, then each folder's own `SHA256SUMS`). It needs no keys and no login: everything it fetches is public, and it sends nothing anywhere.

Each piece writes `state/<folder>.<seeds>.json` (values compared, differing values, seeds with an ESP year, seconds), so a stop or reboot loses at most the piece in progress; `start` resumes. A `@reboot` crontab line restarts it and is removed when the run ends. The result is `~/esp-check/esp-check-result.tar.gz` (pieces, ESP logs, call traces, machine, progress log, `SHA256SUMS`), and a short result block to copy back.

## Steps on Oracle Cloud (Always Free)

1. Console, Compute, Instances, **Create instance**. Image: **Canonical Ubuntu** (22.04 or 24.04). Shape: **Ampere, VM.Standard.A1.Flex, 4 OCPUs, 24 GB** (the whole Always Free allowance; the console marks it "Always Free-eligible"). Keep the default network with a public IP and the default boot volume. If it says "Out of capacity", choose another availability domain or try again later.
2. SSH key, without any key leaving Oracle: open **Cloud Shell** (the `>_` icon at the top right of the console) and run
   `ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519 && cat ~/.ssh/id_ed25519.pub`
   and paste the line it prints into the instance form under **Paste public keys**.
3. When the instance is running, copy its public IP from its page and, in Cloud Shell: `ssh ubuntu@PUBLIC_IP`
4. On the machine:
   `git clone --depth 1 https://github.com/BetterToBest/research-update && bash research-update/audits/s103/esp-full/run.sh start`
   It sets up (a few minutes), starts the run detached, and prints "started". The window can be closed.
5. Any time later (Cloud Shell, `ssh ubuntu@PUBLIC_IP`): `bash research-update/audits/s103/esp-full/run.sh status`
   The parity check takes roughly 15 to 30 minutes; after it, status shows an estimate of the hours left.
6. When status says finished (or stopped on a failure): `bash research-update/audits/s103/esp-full/run.sh summary` and paste the block between the two marker lines into a session. It holds no secrets. Keep the instance until that session has read the block; then terminate it (Instances, the instance, Terminate).

## Reading the result
- Every folder with `differing 0` and `seeds with an ESP year 0`: the ESP defect reaches no seed of round 2's readings or financed rows; no figure moves. The record's note "checked on seeds 1-2 only" becomes "every seed".
- `seeds with an ESP year` above 0 with `differing 0`: those seeds reach the defect; the corrected rows (with `S103_ESPFIX=1`, the part-2 method) are then a short rerun of the reached points only, on the session machine; the call traces in the result file map the log to points.
- Any `differing` above 0, or a parity failure: the machine does not reproduce the published values; nothing from it is used, and the check falls back to the default (leave it).

Local test (Nov 30, x86 session machine, `SEEDS=1-2`, two folders): see the S103 entry in `PLAN.md`.
