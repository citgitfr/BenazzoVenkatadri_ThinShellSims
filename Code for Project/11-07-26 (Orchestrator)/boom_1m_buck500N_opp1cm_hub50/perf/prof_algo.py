"""Newton vs KrylovNewton iteration counts and step size on the it001 model (ProfileSPD)."""
import json, sys, time, os
from pathlib import Path
root = Path(r"C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims")
sys.path.insert(0, str(root / ".claude/skills/shell-buckling"))
os.chdir(root / "Code for Project/11-07-26 (Orchestrator)/boom_1m_buck500N_opp1cm_hub50/iterations/it001")
import boom_buckling as bb
import shell_buckling as sb
import openseespy.opensees as ops

case = json.loads(Path("buckling.json").read_text())
element, algo, nsteps, step = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
pflag = int(sys.argv[5]) if len(sys.argv) > 5 else 0
tol = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-8
solver = sys.argv[7] if len(sys.argv) > 7 else "ProfileSPD"
mesh, ctrl = bb.build_case(case, element)
ops.system(solver); ops.numberer("RCM"); ops.constraints("Transformation")
ops.test("NormDispIncr", tol, 100, pflag); ops.algorithm(*algo.split(":"))
ops.integrator("DisplacementControl", ctrl["node"], ctrl["dof"], -step)
ops.analysis("Static")
for k in range(nsteps):
    t1 = time.perf_counter(); ok = ops.analyze(1); t2 = time.perf_counter()
    print(f"{element} {algo} step {k+1} d={step}: ok={ok} iters={ops.testIter()} {t2-t1:.1f}s "
          f"u={ops.nodeDisp(ctrl['node'], 1):.5g} lf={ops.getLoadFactor(1):.6g}", flush=True)
if element == "ShellNLDKGQ":
    ops.integrator("LoadControl", 0.0); ops.analysis("Static")
    print("mu", sb.tangent_eigen(3), flush=True)
