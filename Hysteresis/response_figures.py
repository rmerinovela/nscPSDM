"""Figures R1 and R2 of the response to reviewers: Pinching4 model of the trapeze restraints vs. the cyclic tests.

The model is run under the displacement cycles of each test (hyst_tools.run_test_protocol), so every model
cycle has exactly the amplitude of the test cycle it is compared with.
  R1: loop overlays, first cycle at five representative amplitudes, Test 1, Channel L (top) and T (bottom).
  R2: equivalent viscous damping vs. amplitude, L and T.
Run from this folder:  python response_figures.py      (OpenSees.exe must be on the PATH)
Output: Response figures/FigR1_loops.tiff, FigR2_damping.tiff (300 dpi) and a .png preview of each.
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import matplotlib as mpl
from hyst_tools import cycle_starts, cycle_props, nearest_cycle, test_peaks, run_test_protocol

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'Response figures')
os.makedirs(OUT, exist_ok=True)
mpl.rc('font', family='Times New Roman')

# Displacement range reached in the analyses, shaded in R2: (lo, hi) in mm, or None
BAND = None

# channel: folder, model, test trims (start, end) as in the notebooks, r/u parameters, R1 amplitudes [mm]
CH = {
    'L': dict(folder='Channel L', model='SS2m2.tcl', trims={1: (3512, None), 2: (0, None)},
              pars=dict(rDispP='0.10', rForceP='0.45', uForceP='-0.4', rDispN='0.10', rForceN='0.45', uForceN='-0.4'),
              amps=(2.7, 7.1, 13.7, 26.7, 46.8), title='Longitudinal restraint (Channel L)'),
    'T': dict(folder='Channel T', model='SS1m2.tcl', trims={1: (503, 27500), 2: (180, 27000)},
              # envelope points 3-4 as in the paper's models (M*.py) and pipeROM (pinching4_C-TPS-T.csv):
              # 9000/9100 N at 17/36 mm; SS1m2.tcl has 8000/8100 N
              pars=dict(rDispP='0.10', rForceP='0.4', uForceP='-0.3', rDispN='0.10', rForceN='0.4', uForceN='-0.3',
                        ePf3='9000.0', ePf4='9100.0', eNf3='-9000.0', eNf4='-9100.0'),
              amps=(2.0, 5.5, 10.9, 21.3, 33.6), title='Transverse restraint (Channel T)'),
}

data = {}
for c, p in CH.items():
    folder = os.path.join(HERE, p['folder'])
    data[c] = {}
    for t in (1, 2):
        h = np.loadtxt(os.path.join(folder, f'Test{t}.txt'))
        d, F = h[:, 0], h[:, 1]/2                                   # force per trapeze [kN]
        s = cycle_starts(d, tol=0.25, i0=p['trims'][t][0], i1=p['trims'][t][1])
        dm, Fm = run_test_protocol(os.path.join(folder, p['model']), test_peaks(d, s), f'Test{t}', p['pars'])
        sm = cycle_starts(dm, first=True)
        assert len(sm) == len(s)
        data[c][t] = dict(d=d, F=F, cyc=cycle_props(d, F, s), dm=dm, Fm=-Fm, cym=cycle_props(dm, -Fm, sm))

C_T1, C_T2, C_M = 'C0', 'C2', 'C1'

# ---- R1: loops -------------------------------------------------------------------------------------
fig, axs = plt.subplots(2, 5, figsize=(16, 6.6))
for r, c in enumerate('LT'):
    D = data[c][1]
    for k, A in enumerate(CH[c]['amps']):
        ax = axs[r, k]
        j = nearest_cycle(D['cyc'], A, rep=0)
        a, b = D['cyc']['i0'][j], D['cyc']['i1'][j]
        ax.plot(D['d'][a:b+1], D['F'][a:b+1], color=C_T1, lw=1.0, label='Test 1')
        a, b = D['cym']['i0'][j], D['cym']['i1'][j]
        ax.plot(D['dm'][a:b+1], D['Fm'][a:b+1], color=C_M, lw=1.4, label='Pinching4')
        ax.axhline(0, color='0.6', lw=0.6); ax.axvline(0, color='0.6', lw=0.6)
        ax.set_title(f"{D['cyc']['amp'][j]:.1f} mm", fontsize=13)
        ax.tick_params(labelsize=11)
        if r == 1:
            ax.set_xlabel('Displacement [mm]', fontsize=13)
    axs[r, 0].set_ylabel(CH[c]['title'].replace(' (', '\n(') + '\nForce [kN]', fontsize=13)
    axs[r, 0].legend(fontsize=10, loc='upper left', frameon=False)
plt.tight_layout(h_pad=2.0)
for ext in ('tiff', 'png'):
    fig.savefig(os.path.join(OUT, f'FigR1_loops.{ext}'), dpi=300 if ext == 'tiff' else 110,
                **({'pil_kwargs': {'compression': 'tiff_lzw'}} if ext == 'tiff' else {}))
plt.close(fig)

# ---- R2: equivalent viscous damping vs amplitude ----------------------------------------------------
fig, axs = plt.subplots(1, 2, figsize=(12, 5))
for col, c in enumerate('LT'):
    ax = axs[col]
    if BAND is not None:
        ax.axvspan(*BAND, color='0.92', zorder=0, label='Range in the analyses')
    for t, mk, ct in ((1, 'o', C_T1), (2, 's', C_T2)):
        ax.plot(data[c][t]['cyc']['amp'], data[c][t]['cyc']['ksi'], mk, ms=7, mfc='none', mec=ct, mew=1.2,
                label=f'Test {t}')
    for t, mk in ((1, 'x'), (2, '+')):
        ax.plot(data[c][t]['cym']['amp'], data[c][t]['cym']['ksi'], mk, ms=8, color=C_M, mew=1.4,
                label=f'Pinching4, Test {t} cycles')
    ax.set_xlim(left=0)
    ax.set_ylim(0, 0.30)
    ax.tick_params(labelsize=12)
    ax.grid(True, which='major', color='0.9', lw=0.6)
    ax.set_xlabel('Cycle amplitude [mm]', fontsize=14)
    ax.set_title(CH[c]['title'], fontsize=14)
axs[0].set_ylabel(r'Equivalent viscous damping, $\xi_{eq}$', fontsize=14)
axs[1].legend(fontsize=11, loc='lower right', frameon=False)
plt.tight_layout()
for ext in ('tiff', 'png'):
    fig.savefig(os.path.join(OUT, f'FigR2_damping.{ext}'), dpi=300 if ext == 'tiff' else 110,
                **({'pil_kwargs': {'compression': 'tiff_lzw'}} if ext == 'tiff' else {}))
plt.close(fig)
print('written to', OUT)

# ---- numbers quoted in the response: xi_eq differences and energy drop in repeated cycles -------------------
for c in 'LT':
    A = np.concatenate([data[c][t]['cyc']['amp'] for t in (1, 2)])
    kt = np.concatenate([data[c][t]['cyc']['ksi'] for t in (1, 2)])
    km = np.concatenate([data[c][t]['cym']['ksi'] for t in (1, 2)])
    m = (A >= 10) & (A <= 50)
    r = 100*(km[m]/kt[m] - 1)
    print(f'{c}: xi_eq 10-50 mm: {r.min():+.0f} to {r.max():+.0f} %, mean |diff| {np.abs(r).mean():.0f} %, '
          f'max abs diff {np.abs(km[m]-kt[m]).max():.3f}')
    for t in (1, 2):
        ct, cm = data[c][t]['cyc'], data[c][t]['cym']
        drops = [(ct['amp'][k], 100*(1-ct['E'][k+1]/ct['E'][k]), 100*(1-cm['E'][k+1]/cm['E'][k]))
                 for k in range(len(ct['amp'])-1)
                 if ct['amp'][k] >= 15 and abs(ct['amp'][k+1]/ct['amp'][k]-1) < 0.05]
        print(f'   Test {t}, repeated cycle >= 15 mm, energy drop test / model [%]:',
              ', '.join(f'{a:.0f} mm {dt:.0f}/{dm:.0f}' for a, dt, dm in drops))
