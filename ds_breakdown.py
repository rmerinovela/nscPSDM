"""EAL by damage state (response to Reviewer 1, Section 4.3 / FEMA P-58 comparison).

For every archetype-direction and floor, the EAL is split into the contributions of DS1, DS2, DS3 and collapse,
whose sum is the EAL of the paper:
  - benchmark (direct counting of the NLTHA results, EALreal in Functions.ipynb);
  - story-level PSDM with EDPfloor = PFA, SaF(Ta), SaF,avg (EALCalc; columns 1-3 of EAL_<arch>.txt);
  - FEMA P-58 (EALCalc_FEMA in PSDM_Test_M01y_PFA.ipynb; one damage state: loss of lateral restraint
    capacity = NSC collapse of the paper, replacement cost).
The PSDMs and collapse models are refitted with the code of the notebooks; every total is checked against
EAL_<arch>.txt and EAL_FEMA.txt before it is used.
Inputs: EDP_cache/EDPa_<arch>.npz (python cache_edp.py), RCFrames floor spectra, PSDM_Test_<arch>_PFA.ipynb
(archetype parameters). Output: EAL_by_DS.csv (EAL in % of the replacement cost).
Run from this folder:  python ds_breakdown.py
"""
import os
import re
import json
import glob
import numpy as np
import pandas as pd
import scipy as scp
import scipy.optimize
from scipy.stats import lognorm, mstats
from sklearn.linear_model import LogisticRegression

HERE = os.path.dirname(os.path.abspath(__file__))
FRS = 'C:/Users/rmeri/Documents/UCL/Surrogate_Modelling/RCFrames/FRS'
g = 9.805
T = np.linspace(0, 10, 1000)
NT = (2, 4, 6, 8)
LAMBDA_I = 1e-2/150                   # lambda_T / 150 records
DLR = [0, 0.1, 0.5, 0.7, 1]           # DS0, DS1, DS2, DS3, collapse
MUA = np.array([1, 2, 3])             # ductility thresholds of DS1-DS3
PARTS = ['DS1', 'DS2', 'DS3', 'collapse']
EDPS = ['PFA', 'SaF(Ta)', 'SaF,avg']


def arch_params(arch):
    """Dy [mm], Saya [g], iTa of the archetype, from the parameter cell of its PFA notebook."""
    nb = json.load(open(os.path.join(HERE, f'PSDM_Test_{arch}_PFA.ipynb'), encoding='utf8'))
    env = {'np': np, 'g': g, 'T': T}
    for c in nb['cells']:
        s = ''.join(c['source'])
        if 'Saya =' in s and 'Dy =' in s:
            for l in s.splitlines():
                if re.match(r'\s*\w+\s*=', l) and not l.strip().startswith('iTa'):
                    exec(l.strip(), env)
            break
    Ta = 2*np.pi*(env['Dy']/(env['Saya']*g*1000))**0.5
    return env['Dy'], env['Saya'], abs(Ta - T).argmin()


def read_pfa_spectra(nt):
    Saf = np.zeros((len(T), 150, nt))
    for i in range(150):
        Saf[:, i, :] = np.loadtxt(f'{FRS}/s1BS{nt}storey/Acceleration/FSA_{i+1}.txt')[:, :nt]
    return Saf


def floor_edps(Saf, iTa):
    """(150, nt) arrays of PFA, SaF(Ta), SaF,avg (EDPstruct of the PFA notebooks)."""
    e1 = Saf[0]
    e2 = Saf[iTa]
    e3 = mstats.gmean(Saf[int(0.9*iTa):int(1.55*iTa)], axis=0)
    return e1, e2, e3


def fit_psdm(edp, mu_edp, Saya, Dy):
    """FitModel of Functions.ipynb: ln(EDPa/Dy) = ln a + b ln(EDP/Saya), least squares (lm)."""
    fun = lambda x, s, a: np.log(x[0]) + x[1]*np.log(s) - np.log(a)
    r = scp.optimize.least_squares(fun, np.array([1, 1]), args=(edp/Saya, mu_edp/Dy), method='lm')
    beta = (np.sum(r.fun**2)/(len(r.fun) - 2))**0.5
    return r.x[0], r.x[1], beta


def fit_collapse(col, edp, Saya):
    if np.all(col == 0):
        return -np.inf, 0.0
    m = LogisticRegression(solver='liblinear', random_state=0)
    o = np.argsort(edp)
    m.fit(np.log(edp[o]/Saya).reshape(-1, 1), col[o])
    return m.intercept_[0], m.coef_[0, 0]


def sigmoid(x, a0, a1):
    return 1/(1 + np.exp(-(a0 + a1*np.log(x))))


def eal_psdm_parts(a, b, beta, a0, a1, Saya, edp):
    """EALCalc split by damage state: DS_j = sum lambda P(DS_j)(1 - P_C) DLR_j, collapse = sum lambda P_C."""
    sc = a*(edp/Saya)**b
    F = [lognorm.cdf(m, beta, scale=sc) for m in MUA]
    P = [F[1] - F[0], F[2] - F[1], 1 - F[2]]
    PC = sigmoid(edp/Saya, a0, a1)
    out = [LAMBDA_I*np.sum(P[k]*(1 - PC))*DLR[k+1] for k in range(3)]
    return out + [LAMBDA_I*np.sum(PC)*DLR[4]]


def eal_real_parts(EDPa, Dy):
    """EALreal split by damage state (direct counting; collapse: EDPa > 50 mm)."""
    mu = EDPa/Dy
    n = [np.sum((mu > MUA[0]) & (mu <= MUA[1])), np.sum((mu > MUA[1]) & (mu <= MUA[2])),
         np.sum((mu > MUA[2]) & (EDPa <= 50)), np.sum((mu > MUA[2]) & (EDPa > 50))]
    return [LAMBDA_I*n[k]*DLR[k+1] for k in range(4)]


def eal_fema_parts(pfa):
    """EALCalc_FEMA: one damage state. FEMA P-58 loss of lateral restraint capacity (median PFA 1.5 g, beta 0.4) is
    the state the paper calls NSC collapse, so it takes the replacement cost (DLR 1); FEMA's second state (the
    pipe falls, 2.25 g) lies beyond it and adds no loss. Until 2026-12-09: restraint loss -> DLR 0.7 (as DS3),
    2.25 g -> 1 (backup_paper_rule_2026-12-08/before_fema_1DS_2026-12-09)."""
    P1 = lognorm.cdf(pfa, 0.4, scale=1.50)
    return [0.0, 0.0, 0.0, LAMBDA_I*np.sum(P1)*DLR[4]]


if __name__ == '__main__':
    archs = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, 'M[0-9][0-9][xy].py')))
    Saf = {nt: read_pfa_spectra(nt) for nt in NT}
    rows = []
    fema_done = False
    for arch in archs:
        Dy, Saya, iTa = arch_params(arch)
        EA = np.load(os.path.join(HERE, 'EDP_cache', f'EDPa_{arch}.npz'))
        ref = np.loadtxt(os.path.join(HERE, f'EAL_{arch}.txt'))
        k = 0
        for nt in NT:
            edps = floor_edps(Saf[nt], iTa)
            for j in range(nt):
                EDPa = EA[f's{nt}'][:, j]
                col = (EDPa > 50).astype(float)                       # FindCol of Functions.ipynb:
                keep = (EDPa > 1) & (EDPa <= 50)                      # collapse > 50 mm, <= 1 mm excluded
                cm = EDPa > 1
                base = dict(arch=arch, building=f'{nt}-storey', floor=j+1, row=k)
                rows.append({**base, 'method': 'benchmark', **dict(zip(PARTS, eal_real_parts(EDPa, Dy)))})
                for e, name in enumerate(EDPS):
                    a, b, beta = fit_psdm(edps[e][keep, j], EDPa[keep], Saya, Dy)
                    a0, a1 = fit_collapse(col[cm], edps[e][cm, j], Saya)
                    rows.append({**base, 'method': name, **dict(zip(PARTS,
                                 eal_psdm_parts(a, b, beta, a0, a1, Saya, edps[e][:, j])))})
                if not fema_done:
                    rows.append({**base, 'arch': 'FEMA', 'method': 'FEMA P-58',
                                 **dict(zip(PARTS, eal_fema_parts(edps[0][:, j])))})
                k += 1
        fema_done = True
        # check the totals against the saved EAL of the paper
        d = pd.DataFrame([r for r in rows if r['arch'] == arch])
        d['EAL'] = d[PARTS].sum(axis=1)
        for c, m in enumerate(['benchmark'] + EDPS):
            v = d[d.method == m].sort_values('row').EAL.to_numpy()
            err = np.max(np.abs(v/ref[:, c] - 1))
            flag = '' if err < 1e-6 else '  <-- MISMATCH'
            print(f'{arch} {m:9s}: max rel. diff vs EAL_{arch}.txt col {c} = {err:.1e}{flag}', flush=True)
    df = pd.DataFrame(rows)
    df['EAL'] = df[PARTS].sum(axis=1)
    f = df[df.method == 'FEMA P-58'].sort_values('row').EAL.to_numpy()
    print('FEMA P-58: max rel. diff vs EAL_FEMA.txt =', f'{np.max(np.abs(f/np.loadtxt("EAL_FEMA.txt") - 1)):.1e}')
    for c in PARTS + ['EAL']:
        df[c] *= 100                                               # % of the replacement cost
    df.to_csv(os.path.join(HERE, 'EAL_by_DS.csv'), index=False)
    print('written EAL_by_DS.csv')
