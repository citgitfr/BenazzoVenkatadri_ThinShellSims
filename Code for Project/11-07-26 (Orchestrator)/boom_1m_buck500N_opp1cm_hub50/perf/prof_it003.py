"""Where does one step-A scan step go on the it003 model (317k DOFs)? Timing of: model build, analysis
creation (numberer + system), one Newton step (iterations), eigen (genBandArpack)."""
import os, sys, time, json, math
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(v, '1')
from pathlib import Path
SK = Path(r'C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\.claude\skills\shell-buckling')
sys.path.insert(0, str(SK))
import boom_buckling as bb, shell_buckling as sb
import openseespy.opensees as ops

idir = Path(sys.argv[1])
os.chdir(idir)
case = json.loads((idir / 'buckling.json').read_text())
step = -case['A']['step']
T = {}
t = time.perf_counter(); ctrl = bb.build_case(case, 'ShellNLDKGQ')[1]; T['build'] = time.perf_counter() - t
sb._setup(1e-6, 30); ops.algorithm('KrylovNewton')
for k in range(2):
    ops.integrator('DisplacementControl', ctrl['node'], ctrl['dof'], step)
    t = time.perf_counter(); ops.analysis('Static'); T[f'analysis_create_{k}'] = time.perf_counter() - t
    t = time.perf_counter(); ok = ops.analyze(1); T[f'step_{k}'] = time.perf_counter() - t
    T[f'step_{k}_iters'] = ops.testIter(); T[f'step_{k}_ok'] = ok
    print(T, flush=True)
# a step WITHOUT re-creating the analysis
t = time.perf_counter(); ok = ops.analyze(1); T['step_reuse'] = time.perf_counter() - t; T['step_reuse_iters'] = ops.testIter()
print(T, flush=True)
ops.integrator('LoadControl', 0.0); ops.analysis('Static')
t = time.perf_counter(); mu = sb.tangent_eigen(3); T['eigen_genBandArpack'] = time.perf_counter() - t
T['mu'] = [float(x) for x in mu]
print(T, flush=True)
(idir.parent.parent / 'perf' / os.environ.get('PROF_OUT', 'prof_it003.json')).write_text(json.dumps(T, indent=1))

