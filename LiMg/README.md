# Laboratory Li⁺/Mg²⁺ Series: CARE Parameter Completion and Dielectric Selectivity Analysis

Supports **Main Text Fig. 4a–c**, **Supplementary Figs. S10–S11 and S17**, **Supplementary Tables S4–S5**, and **Supplementary Data 2**.

| Script / Notebook | Description | Manuscript Link |
| :--- | :--- | :--- |
| `00_LiMg_Results_Overview.ipynb` | **Executed summary notebook** displaying MgCl₂/LiCl parity plots, metrics & interfacial partitioning | Fig. 4b–c, Tables S4–S5 |
| `run_limg_licl_residual_calibration.py` | Standalone reproduction of direct MgCl₂ parity + 1D XGBoost LiCl residual calibration (no solver binary needed) | Fig. 4b, Table S4, Supplementary Data 2 |
| `run_limg_partitioning.py` | Standalone interfacial partitioning calculation (`log₁₀Φ`) for Li⁺, Mg²⁺, Cl⁻ and SO₄²⁻ | Fig. 4c, Table S5 |
| `01_LiMg_stage1_shared_length_dielectric_CARE.ipynb` | Stage-1 pooled CARE optimization of shared effective transport length Δ*X*_e and series dielectric state | Fig. 4a, Fig. S10 |
| `02_LiMg_stage2_per_membrane_refinement.ipynb` | Stage-2 fixed-Δ*X*_e (100 nm) per-membrane dielectric refinement | Fig. 4a |
| `03_LiMg_forward_prediction_42membranes.ipynb` | Forward uncalibrated DSPM-DE evaluation across the membrane series | Fig. 4b, Table S4 |
| `04_LiMg_partitioning_mechanism.ipynb` | **Executed** interfacial partitioning decomposition notebook | Fig. 4c, Table S5 |
| `05_LiMg_selectivity_sensitivity_1D_dielectric.ipynb` | Uncalibrated DSPM-DE 1D selectivity sensitivity (*α*(Li⁺/Mg²⁺) and *α*(Cl⁻/SO₄²⁻)) | Fig. S11a, Fig. S17a |
| `06_LiMg_selectivity_sensitivity_2D_rp_eps.ipynb` | Uncalibrated DSPM-DE 2D selectivity map over (*ε*ₚ, *r*ₚ) | Fig. S11b, Fig. S17b |
| `07_LiMg_selectivity_sensitivity_2D_chid_eps.ipynb` | Uncalibrated DSPM-DE 2D selectivity map over (*ε*ₚ, *χ*_d) | Fig. S11c, Fig. S17c |
