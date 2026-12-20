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
├── NF270/                                          # Commercial NF270 mixed-salt (NaCl/Na2SO4) workflows
│   ├── 00_NF270_Results_Overview.ipynb             # Executed results summary (parity plots, metrics & partitioning)
│   ├── run_nf270_parity_metrics.py                 # Standalone verification of Fig. 2 parity metrics
│   ├── run_nf270_partitioning.py                   # Standalone reproduction of Fig. 3d–e & Table S3
│   ├── INPUT.XLS / IONS.XLS / NF270.xlsx           # Solver templates & filtration input table
│   └── 01_... to 09_... .ipynb                     # CARE reconstruction, coupling, profile & uncertainty workflows
└── LiMg/                                           # Laboratory polyamide Li+/Mg2+ series workflows
    ├── 00_LiMg_Results_Overview.ipynb              # Executed results summary (parity plots, metrics & partitioning)
    ├── run_limg_licl_residual_calibration.py       # Standalone reproduction of Fig. 4b & Table S4
    ├── run_limg_partitioning.py                    # Standalone reproduction of Fig. 4c & Table S5
    ├── INPUT.XLS / IONS.XLS                        # Solver templates (shared ΔX_e = 100 nm)
    ├── LiMg_42_membranes_input.xlsx                # Experimental filtration & membrane descriptor table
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

Open the pre-executed overview notebooks directly on GitHub (`NF270/00_NF270_Results_Overview.ipynb` and `LiMg/00_LiMg_Results_Overview.ipynb`), or run the standalone verification scripts locally:

```bash
# 1. Commercial NF270 parity metrics (Main Text Fig. 2, Supplementary Data 1)
python NF270/run_nf270_parity_metrics.py

# 2. Commercial NF270 interfacial partitioning (Main Text Fig. 3d–e, Table S3)
python NF270/run_nf270_partitioning.py

# 3. Laboratory Li+/Mg2+ parity & LiCl residual calibration (Main Text Fig. 4b, Table S4)
python LiMg/run_limg_licl_residual_calibration.py

# 4. Laboratory Li+/Mg2+ interfacial partitioning (Main Text Fig. 4c, Table S5)
python LiMg/run_limg_partitioning.py
```

## Running Full CARE Forward & Optimization Loops (`PyF90-NanoFiltration`)

The CARE optimization notebooks (`NF270/01`–`09`, `LiMg/01`–`07`) interface with the custom Python/Fortran DSPM-DE transport solver (**PyF90-NanoFiltration**, executable `NanoFiltran.exe` or compiled `f2py` module `solver`). In accordance with the manuscript's *Code availability* statement, **PyF90-NanoFiltration is available from the corresponding authors upon reasonable request** (`llj@hdu.edu.cn` or `linzhang@zju.edu.cn`). Once obtained, place `NanoFiltran.exe` inside `NF270/` or `LiMg/` and execute the numbered Jupyter notebooks in order.

## License

The CARE optimization, validation and mechanistic analysis scripts in this repository are released under the **MIT License** (see [LICENSE](LICENSE)).
