#!/usr/bin/env bash
# Extra columns for followup.py, from the survey files fetch.sh already downloaded, and local price levels from the US Bureau of Economic Analysis.
# Usage: bash fetch_followup.sh DATA_DIR        (no hardship answer is extracted here)
set -euo pipefail
export D=$1
extra() { y=$1; z=$D/pu$y.zip; f=$(unzip -Z1 "$z" | grep -i '\.csv$' | head -1)
  c=$(unzip -p "$z" "$f" 2>/dev/null | head -1 | tr -d '\r"' | tr '|' '\n' | grep -n -i -E '^(SSUID|PNUM|SPANEL|MONTHCODE|SHHADID|TSNAP_AMT|TEHC_ST|TEHC_METRO|TMOVER|EPNSPOUSE|EPNCOHAB_EHC|EJB[1-7]_JBORSE|TPEARN|THTOTINC|TUC1AMT|RHLTHMTH|RHNUMPER|RHNUMU18|TRENTMORT|ETENURE|THDEBT_USEC|THVAL_BANK|EEDUC|ESEX|ERACE|EORIGIN|EHLTSTAT|RDIS_ALT|TMDPAY|THIPAYC|TLMPAMT)$' | cut -d: -f1 | paste -sd, || true)
  unzip -p "$z" "$f" | cut -d'|' -f"$c" | gzip -1 > "$D/extra$y.gz"; }
export -f extra
printf '%s\n' 2018 2019 2020 2021 2022 2023 2024 2025 | xargs -P4 -I{} bash -c 'extra {}'
for f in PARPP SARPP; do curl -sSfL "https://apps.bea.gov/regional/zip/$f.zip" -o "$D/$f.zip"; unzip -o -q "$D/$f.zip" -d "$D/bea"; sha256sum "$D/$f.zip" | sed "s|$D/||"; done
