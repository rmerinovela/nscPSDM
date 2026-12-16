"""Figure 2 of the paper: hysteretic behaviour of the channel-braced trapezes, test vs. Pinching4 model.
  a) longitudinal restraint (Channel L, model SS2m2.tcl), b) transverse restraint (Channel T, model SS1m2.tcl).

The Pinching4 parameters in SS1m2.tcl / SS2m2.tcl are those of the NLTHA scripts (M*x.py, M*y.py):
  T: 600/6000/9000/9100 N at 0.1/10/17/36 mm, r/u = 0.10/0.4/-0.3
  L: 600/7500/10000/11500 N at 0.1/12/24/61 mm, r/u = 0.10/0.45/-0.4;  no cyclic degradation (g* = 0)
The model runs under its own loading protocol (iDmax in the tcl). Test data: Perrone et al. (2019), Test 1,
force/2 (one trapeze).
Run from this folder:  python figure2.py      (OpenSees.exe must be on the PATH)
Output: Figure 2/Figure2.tiff (300 dpi) and Figure2.png.
"""
import os
import subprocess
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import matplotlib as mpl
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'Figure 2')
os.makedirs(OUT, exist_ok=True)
mpl.rc('font', family='Times New Roman')

# channel: folder, model, output folder, test trim (as in the notebooks), inset image
CH = {
    'L': dict(folder='Channel L', model='SS2m2.tcl', out='SS2-Output', trim=(0, None), inset='inset_L.tiff'),
    'T': dict(folder='Channel T', model='SS1m2.tcl', out='SS1-Output', trim=(503, 27500), inset='inset_T.tiff'),
}


def run_model(c):
    """Run the model under its own protocol; return deformation [mm] and force [kN] (sign as the test)."""
    folder = os.path.join(HERE, c['folder'])
    r = subprocess.run(['OpenSees.exe', c['model']], cwd=folder, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"OpenSees failed for {c['model']}:\n" + (r.stdout + r.stderr)[-2000:])
    d = np.loadtxt(os.path.join(folder, c['out'], 'def-Hist.out'))
    F = -np.loadtxt(os.path.join(folder, c['out'], 'Vbase.out')) / 1000
    return d, F


def clean_background(path):
    """Inset image with its near-white, low-saturation background set to pure white."""
    img = np.asarray(Image.open(path).convert('RGB')).astype(float) / 255.0
    v = img.max(axis=-1)
    s = (v - img.min(axis=-1)) / (v + 1e-6)
    img[(v > 0.9) & (s < 0.2)] = 1.0
    return img


fig, ax = plt.subplots(ncols=2, figsize=(16, 5))
for a, (key, lab) in zip(ax, (('L', 'a)'), ('T', 'b)'))):
    c = CH[key]
    h = np.loadtxt(os.path.join(HERE, c['folder'], 'Test1.txt'))
    i0, i1 = c['trim']
    dm, Fm = run_model(c)
    a.plot(h[i0:i1, 0], h[i0:i1, 1] / 2, color='k', label='Experimental')
    a.plot(dm, Fm, color='#365c8d', ls='-.', label='Numerical')
    a.set_xlim(-70, 70)
    a.set_ylim(-15, 15)
    a.tick_params(labelsize=18)
    a.plot((0, 0), (-15, 15), color='k', ls='--', lw=0.9)
    a.plot((-70, 70), (0, 0), color='k', ls='--', lw=0.9)
    a.legend(loc=4, fontsize=18)
    a.set_xlabel('Displacement (mm)', fontsize=24)
    a.set_ylabel('Force (kN)', fontsize=24)
    a.text(-70, 16, lab, fontsize=24)
    ab = AnnotationBbox(OffsetImage(clean_background(os.path.join(OUT, c['inset'])), zoom=0.04), (0, 1),
                        xycoords='axes fraction', box_alignment=(-0.1, 1.05), frameon=False)
    a.add_artist(ab)
    print(f"{key}: model peak force {Fm.max():.2f} / {Fm.min():.2f} kN, max |d| {np.abs(dm).max():.1f} mm")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'Figure2.tiff'), dpi=300, transparent=False)
plt.savefig(os.path.join(OUT, 'Figure2.png'), dpi=100)
