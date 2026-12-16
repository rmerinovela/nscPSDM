# Pinching4 model of the trapeze restraints vs. cyclic tests

Comparison of the numerical hysteresis of the two trapeze restraints with the cyclic tests of Perrone et al. (2019):

- `Channel L`: longitudinal restraint (model `SS2m2.tcl`)
- `Channel T`: transverse restraint, single diagonal brace (model `SS1m2.tcl`)

The model is run through the displacement cycles of each test. The cycles have the same order and the same positive and negative peaks as measured, so model cycle k is compared with test cycle k at an identical amplitude. The backbone and hysteresis come from `SS*m2.tcl`. The loading protocol inside those files (`iDmax`) is used only for the reference run `dm0`/`Fm0`.

## Contents

| File | What it is |
|---|---|
| `Channel L/Hysteretic Model L.ipynb`, `Channel T/Hysteretic Model T.ipynb` | Full comparison: loops cycle by cycle, energy per cycle, ξ_eq, per-cycle table |
| `hyst_tools.py` | Cycle detection (`cycle_starts`, `cycle_props`) and the test-protocol runs (`run_test_protocol`); the same code as cells 1–2 of the notebooks |
| `figure2.py` | Figure 2 of the paper (test vs. model, L and T, model under its own `iDmax` protocol); writes `Figure 2/Figure2.tiff` |
| `response_figures.py` | Figures R1 (loops at five amplitudes) and R2 (ξ_eq against amplitude) of the response to reviewers |
| `Channel */Test1.txt`, `Test2.txt` | Test data: displacement [mm], force [kN] for two trapezes (the notebooks use force/2) |
| `Channel */SS*Data*.txt` | ξ_eq of the tests from the earlier damping study (amplitude [mm], ξ_eq) |
| `Channel */SS*m2.tcl` | OpenSees models; `SS*m.tcl` is the file the notebooks' parameter cell writes to |
| `Channel */Lib*.tcl` | OpenSees analysis libraries |

The Pinching4 parameters in `SS1m2.tcl` and `SS2m2.tcl` are those of the NLTHA scripts (`M*x.py`, `M*y.py`) of the study. T: 600/6000/9000/9100 N at 0.1/10/17/36 mm. L: 600/7500/10000/11500 N at 0.1/12/24/61 mm. There is no cyclic degradation (all g* = 0). Driven through the same displacement history, the tcl models and the study's material give the same force to within 5e-5 kN.

## Running

Requirements: Python 3 with numpy and matplotlib, and `OpenSees.exe` (Tcl) on the PATH. The results were produced with Python 3.12, numpy 1.26, matplotlib 3.9 and OpenSees 3.8.

- Notebooks: run each from its own folder, top to bottom.
- Figures: `python response_figures.py` from this folder. It writes TIFF (300 dpi) and PNG files to `Response figures/`.
- Figure 2 of the paper: `python figure2.py` from this folder (also needs Pillow). It writes `Figure 2/Figure2.tiff` (300 dpi) and a PNG.

Every run creates `SS*m2_Test1.tcl`, `SS*m2_Test2.tcl`, the `SS*-Output*` folders and `data/` next to the model. These files are regenerated each time.
