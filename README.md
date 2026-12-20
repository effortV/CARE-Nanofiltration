# CARE: Coupling-Aware Parameter Reconstruction for Nanofiltration Prediction and Membrane Design

Official code and dataset repository accompanying the manuscript:

> **Coupling-aware parameter reconstruction for nanofiltration prediction and membrane design**  
> Zihang Zhao, Xinchen Xiang, Dan Lu, Tianyu Li, Lijun Liang\*, Lin Zhang\*

## Overview

**CARE** couples Gaussian-process-guided Bayesian optimization with an intact Donnan–Steric Pore Model with Dielectric Exclusion (DSPM-DE) transport solver to reconstruct prediction-equivalent effective membrane parameterizations from filtration measurements, quantify parameter coupling and mechanistic invariance, and guide targeted membrane modification.

## Repository Structure

```text
CARE-Nanofiltration/
├── LICENSE                                         # MIT License
├── requirements.txt                                # Python dependencies
├── data/
│   ├── Supplementary_Data_1_NF270_48_Conditions.xlsx
│   └── Supplementary_Data_2_LiMg_42_Membranes.xlsx
├── NF270/                                          # Commercial NF270 mixed-salt (NaCl/Na2SO4, n = 48)
│   ├── run_nf270_parity_metrics.py                 # Standalone verification of Fig. 2 parity metrics
│   ├── run_nf270_partitioning.py                   # Standalone reproduction of Fig. 3d–e & Table S3
│   ├── INPUT.XLS / IONS.XLS / NF270.xlsx           # Solver templates & 48-condition filtration table
│   └── 01_... to 09_... .ipynb                     # CARE reconstruction, coupling, profile & uncertainty workflows
└── LiMg/                                           # Laboratory polyamide Li+/Mg2+ series (n = 42)
    ├── run_limg_licl_residual_calibration.py       # Standalone reproduction of Fig. 4b & Table S4
    ├── run_limg_partitioning.py                    # Standalone reproduction of Fig. 4c & Table S5
    ├── INPUT.XLS / IONS.XLS                        # Solver templates (shared ΔX_e = 100 nm)
    ├── LiMg_42_membranes_input.xlsx                # 42-membrane experimental input table
    ├── LiMg_DSPMDE_raw_outputs_42.xlsx             # Uncalibrated DSPM-DE forward outputs
    └── 01_... to 07_... .ipynb                     # Two-stage completion & selectivity sensitivity workflows
```

## Installation

```bash
git clone https://github.com/effortV/CARE-Nanofiltration.git
cd CARE-Nanofiltration
pip install -r requirements.txt
```

## Quick Verification (Runs Immediately Without External Solver Binaries)

The four standalone scripts below reproduce the main parity metrics and interfacial partitioning tables directly:

```bash
# 1. Commercial NF270 parity metrics (Main Text Fig. 2, Supplementary Data 1)
python NF270/run_nf270_parity_metrics.py

# 2. Commercial NF270 interfacial partitioning (Main Text Fig. 3d–e, Table S3)
python NF270/run_nf270_partitioning.py

# 3. Laboratory Li+/Mg2+ 42-membrane parity & LiCl residual calibration (Main Text Fig. 4b, Table S4)
python LiMg/run_limg_licl_residual_calibration.py

# 4. Laboratory Li+/Mg2+ interfacial partitioning (Main Text Fig. 4c, Table S5)
python LiMg/run_limg_partitioning.py
```

### Verified Reference Outputs

| Benchmark | Manuscript Reference | Verified Metrics |
| :--- | :--- | :--- |
| NF270 baseline (`rp = 0.416 nm`, *n* = 48) | Fig. 2c, Supplementary Data 1 | NaCl `R² = 0.6490`, `MAE = 25.66 pp`, `RMSE = 34.87 pp` |
| NF270 CARE(`rp = 0.48 nm`, *n* = 48) | Fig. 2c, Supplementary Data 1 | NaCl `R² = 0.9441`, `MAE = 11.02 pp`, `RMSE = 13.91 pp` |
| NF270 Cl⁻ partitioning shares | Fig. 3e, Table S3 | Steric `8.3%`, Dielectric `42.1%`, Donnan `49.6%` |
| Lab Li⁺/Mg²⁺ direct DSPM-DE (`MgCl₂`, *n* = 42) | Fig. 4b, Table S4 | `R² = 0.9265`, `MAE = 2.70 pp`, `RMSE = 4.11 pp` |
| Lab Li⁺/Mg²⁺ DSPM-DE + 1D XGBoost residual (`LiCl`, *n* = 42) | Fig. 4b, Table S4 | Pooled `R² = 0.9885`, `MAE = 0.40 pp` (held-out test *n* = 4: `R² = 0.90`, `MAE = 3.35 pp`) |
| Lab Li⁺/Mg²⁺ dielectric exclusion (`log₁₀Φ_Di`) | Fig. 4c, Table S5 | Li⁺ `−0.80`, Mg²⁺ `−2.18` (`2.72×` stronger for Mg²⁺) |

## Running Full CARE Forward & Optimization Loops (`PyF90-NanoFiltration`)

The CARE optimization notebooks (`NF270/01`–`09`, `LiMg/01`–`07`) interface with the custom Python/Fortran DSPM-DE transport solver (**PyF90-NanoFiltration**, executable `NanoFiltran.exe` or compiled `f2py` module `solver`). In accordance with the manuscript's *Code availability* statement, **PyF90-NanoFiltration is available from the corresponding authors upon reasonable request** (`llj@hdu.edu.cn` or `linzhang@zju.edu.cn`). Once obtained, place `NanoFiltran.exe` inside `NF270/` or `LiMg/` and execute the numbered Jupyter notebooks in order.

## License

The CARE optimization, validation and mechanistic analysis scripts in this repository are released under the **MIT License** (see [LICENSE](LICENSE)).
