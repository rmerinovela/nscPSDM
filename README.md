# Sufficiency of floor demand parameters with respect to the supporting structure in numerical seismic loss assessment of acceleration-sensitive nonstructural components

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25298061.svg)](https://doi.org/10.5281/zenodo.25298061)

Code, models and results for the paper by R. J. Merino, R. Gentile and C. Galasso (Earthquake Spectra, under review).

Archived on Zenodo: [10.5281/zenodo.25298061](https://doi.org/10.5281/zenodo.25298061) (all versions); the version used for the revised manuscript is v1.0.0, [10.5281/zenodo.25298062](https://doi.org/10.5281/zenodo.25298062).

## Contents

| Path | What it is |
|---|---|
| `PSDM_Test_<arch>_PFA.ipynb` | One notebook per archetype (M01–M03, M29–M31, M61–M63; x and y directions): cloud analysis data, story-level, building-level and generic PSDMs for PFA, SaF(Ta) and SaF,avg, collapse model, EAL, and (last section) the fragility functions with their parameters |
| `Fragility/Fragility_<arch>.csv` | Fragility-function parameters per archetype: a, b, beta, alpha0, alpha1 and median x of each damage state, for every story, building and the generic PSDM |
| `EAL_<arch>.txt` | Expected annual loss per story. Column 0 = benchmark (direct counting of the NLTHA results); columns 1–15 = PFA, SaF(Ta), SaF,avg for, in turn, the story-level, building-level, generic, top-floor and mixed-floor PSDMs |
| `EAL_FEMA.txt` | Expected annual loss per story with the FEMA P-58 fragility (one damage state, loss of lateral restraint capacity, assigned the replacement cost) |
| `EAL_by_DS.csv` | EAL split into DS1, DS2, DS3 and collapse for the benchmark, the story-level PSDMs and FEMA P-58 (written by `ds_breakdown.py`) |
| `RSq_<arch>.txt` | Coefficient of determination R2 of the story-level PSDMs |
| `Summary.ipynb` | Figure 4 (R2) |
| `Plot_Summary.ipynb` | Figures 5 (sufficiency: mean residuals of the generic PSDMs), 6 (FEMA P-58, with the EAL by damage state), 7 and 8 (EAL relative differences) and the summary statistics quoted in the paper |
| `Functions.ipynb` | Shared functions (PSDM and collapse fitting, EAL and MAFE calculation) |
| `M<nn><x/y>.py` | OpenSees models of the suspended piping archetypes (equivalent SDOF systems) |
| `s1BS<n>storey.py` | OpenSees models of the 2-, 4-, 6- and 8-story RC frames |
| `Records/` | Ground-motion records |
| `ds_breakdown.py`, `cache_edp.py`, `EDP_cache/` | Floor EDPs, cached peak NSC displacements and the EAL by damage state |
| `Hysteresis/` | Pinching4 models of the trapeze restraints against the cyclic tests: Figure 2 of the paper and the figures of the response to reviewers (see its own README) |
| `Figures/` | Output folder of `Summary.ipynb` and `Plot_Summary.ipynb` |

## Fragility functions

With x = EDP_floor / Say,a (EDP_floor = PFA, SaF(Ta) or SaF,avg; Say,a = archetype yield spectral acceleration):

P(DS >= DS_k | x) = [1 - Phi((ln mu_k - ln(a x^b)) / beta)] (1 - P_C(x)) + P_C(x),  mu_k = 1, 2, 3

P_C(x) = 1 / (1 + exp(-(alpha0 + alpha1 ln x)))  (collapse: peak NSC displacement > 50 mm)

The PSDM is fitted to records with 1 mm < peak NSC displacement <= 50 mm. Rows marked "no collapse" have P_C = 0. Rows marked "alpha1 < 0" come from fits with very few collapses.

SaF,avg is the geometric mean of the floor spectral acceleration over 0.9–1.55 Ta.

## Notes

The NLTHA outputs of the frames and of the archetypes are not included (about 54,000 runs). The notebooks and `ds_breakdown.py` read the floor response spectra of the frames from local absolute paths; their saved outputs show the results.

The analyses require OpenSees (OpenSeesPy), which is not included and is distributed under its own license. The equivalent SDOF systems follow the reduced-order model pipeROM ([10.5281/zenodo.23322178](https://doi.org/10.5281/zenodo.23322178)).

## License

MIT (see `LICENSE`).
