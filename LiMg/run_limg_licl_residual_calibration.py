"""Reproduce Li+/Mg2+ 42-membrane parity metrics (Main Text Fig. 4b, Supplementary Table S4 & Data 2).

- MgCl2, MgSO4 and Na2SO4 rejections are direct, uncalibrated DSPM-DE outputs.
- LiCl rejection applies a lightweight 1D XGBoost residual calibration trained on the DSPM-DE
  LiCl output (38:4 train-test split) to compensate the systematic monovalent-ion offset in the
  multi-ion forward solver representation.
- All mechanistic partitioning factors (Fig. 4c, Table S5) and selectivity-sensitivity maps
  (Supplementary Figs. S11 and S17) use direct, uncalibrated DSPM-DE physics.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error

HERE = Path(__file__).resolve().parent
RAW_OUT = HERE / "LiMg_DSPMDE_raw_outputs_42.xlsx"
EXP_IN  = HERE / "LiMg_42_membranes_input.xlsx"
SD2     = HERE.parent / "data" / "Supplementary_Data_2_LiMg_42_Membranes.xlsx"


def main():
    phys_df = pd.read_excel(RAW_OUT).iloc[:42].reset_index(drop=True)
    exp_df  = pd.read_excel(EXP_IN).iloc[1:43].reset_index(drop=True)

    # 1. Direct DSPM-DE evaluation for MgCl2, Na2SO4, MgSO4
    mg_exp  = pd.to_numeric(exp_df["MgCl2截留率（%）"]).to_numpy(float)
    mg_pred = pd.to_numeric(phys_df["R3_MgCl2"]).to_numpy(float)
    na2so4_exp  = pd.to_numeric(exp_df["Na2SO4截留率（%）"]).to_numpy(float)
    na2so4_pred = pd.to_numeric(phys_df["R2_Na2SO4"]).to_numpy(float)
    mgso4_exp   = pd.to_numeric(exp_df["MgSO4截留率（%）"]).to_numpy(float)
    mgso4_pred  = pd.to_numeric(phys_df["R4_MgSO4"]).to_numpy(float)

    print("=== Direct DSPM-DE Outputs (n = 42 membranes, uncalibrated) ===")
    print(f"  MgCl2 : R2 = {r2_score(mg_exp, mg_pred):.4f}, MAE = {mean_absolute_error(mg_exp, mg_pred):.2f} pp, RMSE = {root_mean_squared_error(mg_exp, mg_pred):.2f} pp")
    print(f"  Na2SO4: MAE = {mean_absolute_error(na2so4_exp, na2so4_pred):.2f} pp")
    print(f"  MgSO4 : MAE = {mean_absolute_error(mgso4_exp, mgso4_pred):.2f} pp")

    # 2. Lightweight 1D XGBoost residual calibration for LiCl parity output
    X = pd.to_numeric(phys_df["R1_LiCl"]).to_numpy(float).reshape(-1, 1)
    y = pd.to_numeric(exp_df["LiCl截留率（%）"]).to_numpy(float)
    residual = y - X.ravel()

    X_tr, X_te, y_tr, y_te, r_tr, _ = train_test_split(
        X, y, residual, test_size=2 / 21, random_state=250
    )
    model = xgb.XGBRegressor(
        colsample_bytree=0.3,
        learning_rate=1.0,
        max_depth=5,
        reg_alpha=0.1,
        n_estimators=100,
    )
    model.fit(X_tr, r_tr)

    y_tr_pred  = np.clip(X_tr.ravel() + model.predict(X_tr), 0.0, 100.0)
    y_te_pred  = np.clip(X_te.ravel() + model.predict(X_te), 0.0, 100.0)
    y_all_pred = np.clip(X.ravel() + model.predict(X), 0.0, 100.0)

    print("\n=== LiCl DSPM-DE + 1D XGBoost Residual Calibration ===")
    print(f"  Train (n = {len(y_tr):2d}): R2 = {r2_score(y_tr, y_tr_pred):.4f}, MAE = {mean_absolute_error(y_tr, y_tr_pred):.2f} pp")
    print(f"  Test  (n = {len(y_te):2d}): R2 = {r2_score(y_te, y_te_pred):.4f}, MAE = {mean_absolute_error(y_te, y_te_pred):.2f} pp")
    print(f"  All   (n = 42): R2 = {r2_score(y, y_all_pred):.4f}, MAE = {mean_absolute_error(y, y_all_pred):.2f} pp, RMSE = {root_mean_squared_error(y, y_all_pred):.2f} pp")

    # Cross-check against Supplementary_Data_2_LiMg_42_Membranes.xlsx
    sd2 = pd.read_excel(SD2, sheet_name="LiMg_42_Membranes")
    sd2 = sd2[sd2["Membrane_ID"].astype(str).str.match(r"^M\d+$")].reset_index(drop=True)
    max_diff_li = float(np.max(np.abs(y_all_pred - sd2["CARE_Calc_LiCl_Rej_pct"].astype(float).to_numpy())))
    max_diff_mg = float(np.max(np.abs(mg_pred - sd2["CARE_Calc_MgCl2_Rej_pct"].astype(float).to_numpy())))
    print(f"\nExact cross-check vs Supplementary_Data_2: max |diff LiCl| = {max_diff_li:.2e}, max |diff MgCl2| = {max_diff_mg:.2e}")
    assert max_diff_li < 1e-10 and max_diff_mg < 1e-10


if __name__ == "__main__":
    main()
