"""Time one path step of the it001 buckling model with different OpenSees linear solvers."""
import json, sys, time, os
from pathlib import Path
root = Path(r"C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims")
sys.path.insert(0, str(root / ".claude/skills/shell-buckling"))
os.chdir(root / "Code for Project/11-07-26 (Orchestrator)/boom_1m_buck500N_opp1cm_hub50/iterations/it001")
import boom_buckling as bb
import shell_buckling as sb
import openseespy.opensees as ops

case = json.loads(Path("buckling.json").read_text())
element = sys.argv[1]
systems = sys.argv[2].split(",")
for sysname in systems:
    t0 = time.perf_counter()
    mesh, ctrl = bb.build_case(case, element)
    tb = time.perf_counter() - t0
    try:
        ops.system(*sysname.split(":"))
    except Exception as e:
        print(f"{sysname}: system() failed {e}", flush=True); ops.wipe(); continue
    ops.numberer("RCM"); ops.constraints("Transformation")
    ops.test("NormDispIncr", 1e-8, 100, 0); ops.algorithm("KrylovNewton")
    ops.integrator("DisplacementControl", ctrl["node"], ctrl["dof"], -case["A"]["step"])
    ops.analysis("Static")
    t1 = time.perf_counter()
    ok = ops.analyze(1)
    t2 = time.perf_counter()
    it1 = ops.testIter()
    ok2 = ops.analyze(1)
    t3 = time.perf_counter()
    print(f"{element} {sysname}: n={ops.systemSize()} build {tb:.1f}s, step1 ok={ok} iters={it1} {t2-t1:.1f}s, "
          f"step2 ok={ok2} iters={ops.testIter()} {t3-t2:.1f}s, lf={ops.getLoadFactor(1):.5g}", flush=True)
    if element == "ShellNLDKGQ" and ok == 0:
        ops.integrator("LoadControl", 0.0); ops.analysis("Static")
        t4 = time.perf_counter(); mu = sb.tangent_eigen(3); t5 = time.perf_counter()
        print(f"   eigen {t5-t4:.1f}s mu={mu}", flush=True)
    ops.wipe()
