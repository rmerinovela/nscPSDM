# Floor demand parameters and data aggregation for numerical seismic loss estimation of acceleration-sensitive nonstructural components

Code, models and results for the paper by R. J. Merino, R. Gentile and C. Galasso (Earthquake Spectra, under review).

## Contents

| Path | What it is |
|---|---|
| `PSDM_Test_<arch>_PFA.ipynb` | One notebook per archetype (M01–M03, M29–M31, M61–M63; x and y directions): Cloud Analysis data, story-level, building-level and generic PSDMs for PFA, SaF(Ta) and SaF,avg, collapse model, EAL, and (last section) the fragility functions with their parameters |
| `Fragility/Fragility_<arch>.csv` | Fragility-function parameters per archetype: a, b, beta, alpha0, alpha1 and median x of each damage state, for every story, building and the generic PSDM |
| `EAL_<arch>.txt` | Expected annual loss per story for the story-, building- and generic-PSDM aggregation levels |
| `Functions.ipynb` | Shared functions (PSDM and collapse fitting, EAL and MAFE calculation) |
| `M<nn><x/y>.py` | OpenSees models of the suspended piping archetypes |
| `s1BS<n>storey.py` | OpenSees models of the 2-, 4-, 6- and 8-story RC frames |
| `Records/` | Ground-motion records |
| `ds_breakdown.py`, `cache_edp.py`, `EDP_cache/` | Helpers used by the fragility section of the notebooks: floor EDPs and cached peak NSC displacements |

## Fragility functions

With x = EDP_floor / Say,a (EDP_floor = PFA, SaF(Ta) or SaF,avg; Say,a = archetype yield spectral acceleration):

P(DS >= DS_k | x) = [1 - Phi((ln mu_k - ln(a x^b)) / beta)] (1 - P_C(x)) + P_C(x),  mu_k = 1, 2, 3

P_C(x) = 1 / (1 + exp(-(alpha0 + alpha1 ln x)))  (collapse: peak NSC displacement > 50 mm)

The PSDM is fitted to records with 1 mm < peak NSC displacement <= 50 mm. Rows marked "no collapse" have P_C = 0. Rows marked "alpha1 < 0" come from fits with very few collapses.

Note: the notebooks read the floor spectra and NLTHA outputs from local absolute paths; their saved outputs show the results.
