"""Verify NF270 48-condition parity metrics reported in Main Text Fig. 2 and Supplementary Data 1."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "Supplementary_Data_1_NF270_48_Conditions.xlsx"


def main():
    df = pd.read_excel(DATA_PATH, sheet_name="NF270_48_Conditions")
    df = df[pd.to_numeric(df["Condition_ID"], errors="coerce").notna()].copy()
    assert len(df) == 48, f"Expected 48 operating conditions, got {len(df)}"

    y_exp = df["Exp_NaCl_Rej_pct"].astype(float).to_numpy()
    y_orig = df["Original_DSPMDE_NaCl_Rej_pct"].astype(float).to_numpy()
    y_care = df["CARE_rp_NaCl_Rej_pct"].astype(float).to_numpy()

    s_exp = df["Exp_Na2SO4_Rej_pct"].astype(float).to_numpy()
    s_orig = df["Original_DSPMDE_Na2SO4_Rej_pct"].astype(float).to_numpy()
    s_care = df["CARE_rp_Na2SO4_Rej_pct"].astype(float).to_numpy()

    print("=== NF270 Mixed-Salt Parity Verification (n = 48 operating conditions) ===")
    for name, yp in [("Original DSPM-DE (rp = 0.416 nm)", y_orig), ("CARE(rp = 0.48 nm)", y_care)]:
        print(
            f"  {name:34s} | NaCl  R2 = {r2_score(y_exp, yp):.4f}, "
            f"MAE = {mean_absolute_error(y_exp, yp):.2f} pp, "
            f"RMSE = {root_mean_squared_error(y_exp, yp):.2f} pp"
        )
    print(f"  Original DSPM-DE Na2SO4 MAE = {mean_absolute_error(s_exp, s_orig):.2f} pp")
    print(f"  CARE(rp)         Na2SO4 MAE = {mean_absolute_error(s_exp, s_care):.2f} pp")


if __name__ == "__main__":
    main()
