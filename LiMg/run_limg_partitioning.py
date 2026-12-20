"""Reproduce laboratory Li+/Mg2+ interfacial partitioning factors (Main Text Fig. 4c & Supplementary Table S5)."""
import numpy as np
import pandas as pd

E_CHG = 1.602176634e-19
EPS0  = 8.8541878128e-12
KB    = 1.380649e-23
T     = 298.15
EPS_B = 80.0


def main():
    # Representative completed polyamide membrane state (rp = 0.4797 nm)
    rp = 4.7967e-10
    eps_p = 35.4995351570158
    ions = [
        {"ion": "Li+",   "z": +1, "r_i": 2.38e-10, "C_ifm": 47.0, "C_im": 36.7},
        {"ion": "Mg2+",  "z": +2, "r_i": 3.50e-10, "C_ifm": 37.8, "C_im": 8.88},
        {"ion": "Cl-",   "z": -1, "r_i": 1.21e-10, "C_ifm": 89.2, "C_im": 0.0867},
        {"ion": "SO4--", "z": -2, "r_i": 2.31e-10, "C_ifm": 30.8, "C_im": 2.27e-05},
    ]
    rows = []
    for ion in ions:
        lam = ion["r_i"] / rp
        phi_s = (1.0 - lam) ** 2
        dw = (ion["z"] ** 2 * E_CHG ** 2) / (8.0 * np.pi * EPS0 * ion["r_i"]) * (1.0 / eps_p - 1.0 / EPS_B)
        phi_di = np.exp(-dw / (KB * T))
        phi_tot = ion["C_im"] / ion["C_ifm"]
        phi_do = phi_tot / (phi_s * phi_di)
        rows.append({
            "Ion": ion["ion"],
            "log10_Phi_S": np.log10(phi_s),
            "log10_Phi_Di": np.log10(phi_di),
            "log10_Phi_Do": np.log10(phi_do),
        })
    df = pd.DataFrame(rows)
    print("=== Laboratory Li+/Mg2+ Interfacial Partitioning (Supplementary Table S5) ===")
    print(df.to_string(index=False, float_format=lambda v: f"{v:7.3f}"))
    ratio = abs(df.loc[df["Ion"] == "Mg2+", "log10_Phi_Di"].iloc[0]) / abs(df.loc[df["Ion"] == "Li+", "log10_Phi_Di"].iloc[0])
    print(f"Dielectric exclusion ratio |log10 Phi_Di(Mg2+)| / |log10 Phi_Di(Li+)| = {ratio:.2f}x")


if __name__ == "__main__":
    main()
