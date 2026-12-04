#!/bin/bash
# Orchestrator helper: run study iterations on TOP[0] (via study.py only) until record asks for
# something other than the next candidate (convergence, verification, sanity flag, stop).
cd "C:/Users/fbenazzo/Desktop/ME295/BenazzoVenkatadri_ThinShellSims" || exit 1
PY="C:/Users/fbenazzo/Desktop/ME295/envs/shells312/Scripts/python.exe"
S="$PY .claude/orchestrator/tools/study.py"
N=${1:-30}
for k in $(seq 1 $N); do
  line=$($S candidates --n 1 2>&1 | awk '/^TOP/{f=1;next} f&&NF>5&&$1!="design"{print;exit}')
  [ -z "$line" ] && { echo "NO CANDIDATE LEFT"; break; }
  set -- $line
  des=$1; mass=$4; kcal=$5; fhub=${10}
  IFS=/ read M Y G <<< "$des"
  reason="Lightest untried TOP design ($mass kg) of the 40 N/mm screen; calibrated k $kcal N/mm vs 40 required, F_hub $fhub (material $M, geometry $G, layup $Y fixed by this TOP row). Mass is the objective, so the lightest predicted-feasible design is tested first; the FE result updates the calibration for the next pick."
  echo "=== choose $des"
  $S choose --material $M --geometry $G --layup $Y --reason "$reason" 2>&1 | tail -2
  i=$($S status --brief 2>&1 | grep -o -E "iter [0-9]+" | head -1 | awk '{print $2}')
  $S run $i --step all 2>&1 | grep -E "ABD check|report node|GOVERNING|tip twist|skipped|FAIL|Error|REFUSED" | cut -c1-300
  out=$($S record $i 2>&1)
  echo "$out" | grep -E "recorded|sanity|NEXT|STOP" | cut -c1-400
  echo "$out" | grep -q "NEXT: study.py candidates" || { echo "PAUSE: record asked for something else"; break; }
done
echo SWEEP_DONE
