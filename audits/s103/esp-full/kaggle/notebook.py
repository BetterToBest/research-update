# Kaggle notebook (script) for one slice of the full-seed ESP check (S103, D43): runs ../run.sh in the foreground on SEEDS of
# the folders in ONLY (parity first on the same seeds), stops itself after LIMIT hours so the outputs are saved, and copies the
# result (pieces, ESP logs, traces, progress, summary) to /kaggle/working. make.py fills the three values below.
import os, subprocess, shutil, glob
SEEDS, ONLY, LIMIT = "@SEEDS@", "@ONLY@", "@LIMIT@"
W = "/tmp/esp-check"; lo = int(SEEDS.split("-")[0]); os.environ.update(W=W, SEEDS=SEEDS, ONLY=ONLY, CHUNK="25", PARITY_SEEDS=f"{lo}-{min(lo + 24, int(SEEDS.split('-')[1]))}")
sh = lambda c: subprocess.run(c, shell=True)
sh("nproc; free -g | head -2; grep -m1 'model name' /proc/cpuinfo")
sh("cd /tmp && rm -rf research-update && git clone -q --depth 1 https://github.com/BetterToBest/research-update && git -C research-update rev-parse HEAD")
sh(f"timeout {LIMIT}h bash /tmp/research-update/audits/s103/esp-full/run.sh run; echo exit $?")
sh("bash /tmp/research-update/audits/s103/esp-full/run.sh summary")
out = "/kaggle/working/esp-check"; os.makedirs(out + "/state", exist_ok=True)
for f in ["summary.txt", "esp-check-result.tar.gz", "progress.log", "machine.txt"]:
    if os.path.exists(f"{W}/{f}"): shutil.copy(f"{W}/{f}", out)
for f in glob.glob(f"{W}/state/*.json"): shutil.copy(f, out + "/state")
sh(f"cat {W}/progress.log; ls -la {out}")
