# Kaggle notebook (script) for one slice of S113's regeneration of the corrected reruns: runs regen.sh with ONLY (folders), stops after
# LIMIT hours so outputs are saved, and copies every result (shards, ESP logs, progress, .done markers) to /kaggle/working/regen.
# make.py fills the two values below.
import os, subprocess, shutil, glob
ONLY, LIMIT = "@ONLY@", "@LIMIT@"
W = "/tmp/regen-w"; os.environ.update(W=W, ONLY=ONLY)
sh = lambda c: subprocess.run(c, shell=True)
sh("nproc; free -g | head -2; grep -m1 'model name' /proc/cpuinfo")
sh("cd /tmp && rm -rf research-update && git clone -q --depth 1 https://github.com/BetterToBest/research-update && git -C research-update rev-parse HEAD")
sh(f"timeout {LIMIT}h bash /tmp/research-update/audits/s103/regen/regen.sh run; echo exit $?")
out = "/kaggle/working/regen"; os.makedirs(out, exist_ok=True)
for f in glob.glob(f"{W}/regen/*"): shutil.copy(f, out)
sh(f"cat {W}/regen/progress.log; ls -la {out}")
