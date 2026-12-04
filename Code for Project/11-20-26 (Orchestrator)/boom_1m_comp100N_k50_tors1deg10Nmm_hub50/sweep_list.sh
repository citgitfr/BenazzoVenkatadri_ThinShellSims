#!/bin/bash
# Orchestrator helper: run the listed TOP designs (M/Y/G) in order via study.py; pause when record asks for more.
cd "C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims" || exit 1
PY="C:/Users/fbenazzo/Desktop/ME295/envs/shells312/Scripts/python.exe"
S="$PY .claude/orchestrator/tools/study.py"
for des in "$@"; do
  IFS=/ read M Y G <<< "$des"
  row=$($S candidates --n 60 2>&1 | awk -v d="$M/$Y/$G" '$1==d{print $4, $5, $10}')
  [ -z "$row" ] && { echo "$des not in TOP, skipped"; continue; }
  set -- $row
  reason="Remaining TOP survivor (mirror layup of a design already run; run to exhaust the screen list, expected identical to its mirror) (k_cal $2 N/mm vs 50 required, mass $1 kg, F_hub $3); mirror layups of already-run designs on these mirror-symmetric sections are skipped (it004 vs it005 identical to 1e-10). Run to establish whether any catalog survivor reaches 50 N/mm (calibration after it001-it006: FE/estimate 0.906-0.977)."
  echo "=== choose $des"
  $S choose --material $M --geometry $G --layup $Y --reason "$reason" 2>&1 | grep -E "iteration|REFUSED"
  i=$($S status --brief 2>&1 | grep -o -E "iter [0-9]+" | head -1 | awk '{print $2}')
  $S run $i --step all 2>&1 | grep -E "ABD check|GOVERNING|skipped|FAIL|Error|REFUSED|B LOWER|buckling" | cut -c1-250
  out=$($S record $i 2>&1)
  echo "$out" | grep -E "recorded|sanity|NEXT|STOP" | cut -c1-400
  echo "$out" | grep -q "NEXT: study.py candidates" || { echo "PAUSE: record asked for something else"; break; }
done
echo SWEEP_DONE
