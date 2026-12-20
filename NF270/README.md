# NF270 CARE Reconstruction and Mechanistic Analysis

Supports **Main Text Figs. 2–3**, **Supplementary Figs. S4–S9**, **Supplementary Table S3**, and **Supplementary Data 1**.

| Script / Notebook | Description | Manuscript Link |
| :--- | :--- | :--- |
| `00_NF270_Results_Overview.ipynb` | **Executed summary notebook** displaying parity plots, accuracy metrics, and partitioning shares | Figs. 2–3, Table S3 |
| `run_nf270_parity_metrics.py` | Standalone verification of parity metrics (no solver binary needed) | Fig. 2c, Supplementary Data 1 |
| `run_nf270_partitioning.py` | Standalone steric/Donnan/dielectric partitioning calculation (no solver binary needed) | Fig. 3d–e, Table S3 |
| `01_NF270_single_and_all_param_CARE.ipynb` | Single-parameter (1D) and four-parameter (4D) Gaussian-process CARE optimization | Fig. 2b, Fig. S4a–d, Fig. S7 |
| `02_NF270_train_test_split_validation.ipynb` | 3:1 training / held-out test parity validation | Fig. 2d |
| `03_NF270_forward_prediction_48cond.ipynb` | Forward DSPM-DE prediction over all NF270 conditions | Fig. 2c,e, Figs. S8–S9 |
| `04_NF270_pairwise_2D_CARE.ipynb` | Pairwise 2D parameter-coupling reconstruction (*r*ₚ–*χ*_d, *r*ₚ–*ε*ₚ) | Fig. 3b, Fig. S5 |
| `05_NF270_multiparam_combinations_f2py.ipynb` | Full 2D/3D/4D parameter combination sweeps (`f2py` interface, Python 3.11 + `numpy<2`) | Figs. S5–S7 |
| `06_NF270_intramembrane_Cl_profile.ipynb` | Intramembrane Cl⁻ concentration profiles across normalized selective-layer depth | Fig. 3c |
| `07_NF270_partitioning_mechanism.ipynb` | **Executed** steric, Donnan and dielectric partitioning across Original and CARE parameterizations | Fig. 3d–e, Table S3 |
| `08_NF270_parameter_sensitivity.ipynb` | Single- and pairwise-parameter sensitivity analysis | Supplementary Note 3 |
| `09_NF270_uncertainty_analysis.ipynb` | Gaussian-process predictive uncertainty across parameter space | Fig. 1b, Fig. 3 |
