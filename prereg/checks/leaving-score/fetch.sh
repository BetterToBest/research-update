#!/usr/bin/env bash
# Downloads the public SIPP files from the US Census Bureau and keeps only the columns the check needs.
# Usage: bash fetch.sh DATA_DIR        (about 5 GB of downloads; the large files can be deleted afterwards)
# Hardship answers go to separate files (hard<year>.gz), so everything else can be built without opening them.
set -euo pipefail
export D=$1; mkdir -p "$D"; export B=https://www2.census.gov/programs-surveys/sipp/data/datasets
main() { y=$1; z=$D/pu$y.zip; [ -s "$z" ] || curl -sSf "$B/$y/pu${y}_csv.zip" -o "$z"
  f=$(unzip -Z1 "$z" | grep -i '\.csv$' | head -1)
  cols() { unzip -p "$z" "$f" 2>/dev/null | head -1 | tr -d '\r"' | tr '|' '\n' | grep -n -i -E "^($1)$" | cut -d: -f1 | paste -sd, ; }
  K='SSUID|PNUM|SPANEL|MONTHCODE'
  a=$(cols "$K|SHHADID|SWAVE|WPFINWGT|TAGE|RHNUMPER|RHNUMU18|RMESR|ETENURE|TPTOTINC|THTOTINC|TPEARN|TUC1AMT|THVAL_BANK|THVAL_STMF|THVAL_BOND|TRENTMORT|TUTILS|EJB[1-7]_(RSEND|JOBID|EMONTH|JBORSE)|TJB[1-7]_MSUM|A(JS|JO|O)(CHK|SAV|MM|CD)VAL" || true)
  h=$(cols "$K|EAWBMORT|EAWBGAS|RFOODS|RFOODR|AAWBMORT|AAWBGAS|AFOOD[1-3]" || true)
  dec() { awk -F'|' 'NR==1{for(i=1;i<=NF;i++)if(toupper($i)=="MONTHCODE")m=i;print;next} $m==12'; }
  unzip -p "$z" "$f" | tee >(cut -d'|' -f"$h" | dec | gzip -1 > "$D/hard$y.gz") | cut -d'|' -f"$a" | gzip -1 > "$D/main$y.gz"
  sha256sum "$z" | sed "s|$D/||"; }
reps() { y=$1; [ -s "$D/rw$y.gz" ] && return 0; z=$D/rw$y.zip; curl -sSf "$B/$y/rw${y}_csv.zip" -o "$z"
  unzip -p "$z" "$(unzip -Z1 "$z" | grep -i '\.csv$' | head -1)" | awk -F'|' 'NR==1{for(i=1;i<=NF;i++)if(toupper($i)=="MONTHCODE")m=i;print;next} $m==12' | gzip -1 > "$D/rw$y.gz"
  sha256sum "$z" | sed "s|$D/||"; }
export -f main reps
printf '%s\n' 2018 2019 2020 2021 2022 2023 2024 2025 | xargs -P3 -I{} bash -c 'main {}'
printf '%s\n' 2018 2019 2022 2023 2024 | xargs -P3 -I{} bash -c 'reps {}'
