"""Cycle detection and test-protocol runs for the trapeze hysteresis comparison (Channel L / Channel T).
Same functions as cells 1-2 of the Hysteretic Model L/T notebooks."""
import os, re, subprocess
import numpy as np

# --- Automatic cycle detection (replaces the hand-picked indices) --------------------------------
# A full cycle runs from one upward zero crossing of the displacement to the next. A crossing counts
# only after the displacement has gone below -tol, so noise around zero in the tests (tol ~ 0.25 mm)
# cannot create spurious cycles; exact zeros in the model output are handled as well.

def cycle_starts(d, tol=0.0, i0=0, i1=None, first=False):
    """Start indices of the full cycles of displacement history d, within samples [i0, i1).
    The last index closes the last complete cycle, so cycle k = samples inx[k] ... inx[k+1].
    first=True also counts the first excursion from rest (d = 0) as a cycle: use it for the model."""
    d = np.asarray(d)
    i1 = len(d) if i1 is None else min(i1, len(d))
    s = []
    if first:
        nz = np.nonzero(np.abs(d[i0:i1]) > 1e-9)[0]
        if len(nz) > 0 and d[i0+nz[0]] > 0:
            s.append(max(i0 + nz[0] - 1, i0))
    armed = False
    for i in range(i0 + 1, i1):
        if d[i] < -tol:
            armed = True
        elif armed and d[i] >= 0.0 and d[i-1] < 0.0:
            s.append(i)
            armed = False
    return s

def cycle_props(d, F, s):
    """Per-cycle start/end index, amplitude, mean peak force, dissipated energy and equivalent viscous
    damping. d, F: displacement [mm] and force [kN], with F > 0 for d > 0 (i.e. -Fm for the model).
    Returns a dict of arrays with one entry per cycle [s[k], s[k+1]]."""
    d = np.asarray(d); F = np.asarray(F)
    out = {k: [] for k in ('i0', 'i1', 'amp', 'Fav', 'E', 'ksi')}
    for a, b in zip(s[:-1], s[1:]):
        dd, ff = d[a:b+1], F[a:b+1]
        E = np.sum(0.5*(ff[1:] + ff[:-1])*np.diff(dd))       # loop area (trapezoidal rule)
        amp = 0.5*(dd.max() - dd.min())
        Fav = 0.5*(ff.max() - ff.min())
        out['i0'].append(a); out['i1'].append(b)
        out['amp'].append(amp); out['Fav'].append(Fav); out['E'].append(E)
        out['ksi'].append(E/(2*np.pi*Fav*amp))
    return {k: np.array(v) for k, v in out.items()}

def nearest_cycle(c, amp, rep=0, rtol=0.05):
    """Index of the cycle in c with amplitude closest to amp (rep = 0, 1... picks the repetition)."""
    j0 = int(np.argmin(np.abs(c['amp'] - amp)))
    lev = np.nonzero(np.abs(c['amp'] - c['amp'][j0]) <= rtol*c['amp'][j0])[0]
    return int(lev[min(rep, len(lev)-1)])

def match_cycle(cm, k, ce, rtol=0.05, max_mismatch=0.25):
    """Test cycle (index in ce) paired with model cycle k (index in cm): the test amplitude closest
    to the model one, same repetition (1st with 1st, 2nd with 2nd...). None if the closest test
    amplitude differs by more than max_mismatch (the two loading protocols are not the same)."""
    a = cm['amp'][k]
    j0 = int(np.argmin(np.abs(ce['amp'] - a)))
    if abs(ce['amp'][j0] - a) > max_mismatch*a:
        return None
    rep = int(np.sum(np.abs(cm['amp'][:k] - a) <= rtol*a))      # repetition number of model cycle k
    return nearest_cycle(ce, a, rep, rtol)

# --- Model run under the displacement cycles of a test ------------------------------------------
# The model is driven through exactly the cycles of a test: same order, same positive and negative
# peaks as measured (0 -> +peak -> 0 -> -peak -> 0 per cycle), so model cycle k <-> test cycle k.
# Backbone and hysteresis are read from the model tcl; its own loading protocol (iDmax) is not used.

def test_peaks(d, s):
    """(+peak, -peak) [mm] of each test cycle [s[k], s[k+1]] of displacement history d."""
    d = np.asarray(d)
    return [(d[a:b+1].max(), d[a:b+1].min()) for a, b in zip(s[:-1], s[1:])]

def run_test_protocol(model_tcl, peaks, tag, params=None, dstep=0.05, nmin=20, exe='OpenSees.exe'):
    """Run the model of model_tcl through the cycles in peaks; return spring deformation [mm] and
    base reaction [kN] histories (same convention as def-Hist.out and Vbase.out/1000, so plot -Fm).
    params: {'rDispP': '0.10', ...} overrides the 'set <name> ...' lines of the model.
    dstep: displacement step [mm] (at least nmin steps per half cycle).
    Writes <model>_<tag>.tcl and the output folder <dataDir>-<tag> next to model_tcl."""
    folder = os.path.dirname(os.path.abspath(model_tcl))
    lines = open(model_tcl).read().splitlines()
    cut = next(i for i, l in enumerate(lines) if 'characteristics of cyclic analysis' in l)
    lines = lines[:cut]
    for i, l in enumerate(lines):
        m = re.match(r'\s*set dataDir\s+(\S+?);', l)
        if m:
            outdir = m.group(1) + '-' + tag
            lines[i] = f'\tset dataDir {outdir};'
        for name, val in (params or {}).items():
            if re.match(rf'\s*set {name}\s', l):
                lines[i] = f'set {name} {val};'
    targets = ' '.join(f'{p:.4f} 0.0 {n:.4f} 0.0' for p, n in peaks)
    lines += ['', '# ---- loading: the cycles of ' + tag + ' (written by run_test_protocol) ----',
              'set Dincr 0.01',
              'pattern Plain 200 Linear { load 2 0.0 1.0 0.0 }',
              'source LibAnalysisStaticParameters.tcl',
              'set D0 0.0',
              f'foreach Dt {{{targets}}} {{',
              f'  set n [expr max({nmin}, int(ceil(abs($Dt - $D0)/{dstep})))]',
              '  integrator DisplacementControl $IDctrlNode $IDctrlDOF [expr ($Dt - $D0)/$n]',
              '  for {set i 0} {$i < $n} {incr i} {',
              '    set ok [analyze 1]',
              '    if {$ok != 0} { algorithm Newton -initial; set ok [analyze 1]; algorithm Newton }',
              '    if {$ok != 0} { algorithm NewtonLineSearch 0.8; set ok [analyze 1]; algorithm Newton }',
              '    if {$ok != 0} { puts "PROBLEM at [nodeDisp $IDctrlNode $IDctrlDOF] mm"; exit 1 }',
              '  }',
              '  set D0 $Dt',
              '}',
              'puts "DONE"', 'wipe']
    fname = os.path.splitext(os.path.basename(model_tcl))[0] + f'_{tag}.tcl'
    with open(os.path.join(folder, fname), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    r = subprocess.run([exe, fname], cwd=folder, capture_output=True, text=True)
    if r.returncode != 0 or 'DONE' not in r.stdout + r.stderr:
        raise RuntimeError(f'OpenSees failed for {fname}:\n' + (r.stdout + r.stderr)[-2000:])
    d = np.loadtxt(os.path.join(folder, outdir, 'def-Hist.out'))
    F = np.loadtxt(os.path.join(folder, outdir, 'Vbase.out'))/1000
    d = np.r_[0.0, d]; F = np.r_[0.0, F]           # add the initial state (not recorded)
    d[np.abs(d) < 1e-9] = 0.0                       # round-off at the zero targets
    return d, F
