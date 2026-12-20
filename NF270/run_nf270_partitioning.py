"""Reproduce NF270 interfacial partitioning factors (Main Text Fig. 3d-e and Supplementary Table S3)."""
import numpy as np
import pandas as pd

E_CHG = 1.602176634e-19
EPS0  = 8.8541878128e-12
KB    = 1.380649e-23
T     = 298.15
EPS_B = 80.0


def decompose_partitioning(rp, eps_p, ions):
    rows = []
    for ion in ions:
        lam = ion["r_i"] / rp
        phi_s = (1.0 - lam) ** 2
        dw = (ion["z"] ** 2 * E_CHG ** 2) / (8.0 * np.pi * EPS0 * ion["r_i"]) * (1.0 / eps_p - 1.0 / EPS_B)
        phi_di = np.exp(-dw / (KB * T))
        phi_tot = ion["C_im"] / ion["C_ifm"]
        phi_do = phi_tot / (phi_s * phi_di)
        ls, ldi, ldo = np.log10(phi_s), np.log10(phi_di), np.log10(phi_do)
        denom = abs(ls) + abs(ldi) + abs(ldo)
        rows.append({
            "Ion": ion["ion"],
            "log10_Phi_S": ls,
            "log10_Phi_Di": ldi,
            "log10_Phi_Do": ldo,
            "Steric_pct": 100.0 * abs(ls) / denom,
            "Dielectric_pct": 100.0 * abs(ldi) / denom,
            "Donnan_pct": 100.0 * abs(ldo) / denom,
        })
    return pd.DataFrame(rows)


def main():
    cases = [
        (
            "Original (rp=0.416 nm, chid=-63.57, eps_p=39.58)",
            4.16e-10, 39.58,
            [
                {"ion": "Na+",   "z": +1, "r_i": 1.84e-10, "C_ifm": 28.40, "C_im": 50.001378},
                {"ion": "Cl-",   "z": -1, "r_i": 1.21e-10, "C_ifm": 1.35,  "C_im": 0.001355},
                {"ion": "SO4--", "z": -2, "r_i": 2.31e-10, "C_ifm": 13.50, "C_im": 0.000011},
            ],
        ),
        (
            "CARE(rp=0.478 nm, chid=-63.57, eps_p=39.58)",
            4.78e-10, 39.58,
            [
                {"ion": "Na+",   "z": +1, "r_i": 1.84e-10, "C_ifm": 28.40, "C_im": 63.600000},
                {"ion": "Cl-",   "z": -1, "r_i": 1.21e-10, "C_ifm": 1.35,  "C_im": 0.001210},
                {"ion": "SO4--", "z": -2, "r_i": 2.31e-10, "C_ifm": 13.50, "C_im": 0.000009},
            ],
        ),
    ]
    for title, rp, eps_p, ions in cases:
        print(f"\n=== {title} ===")
        print(decompose_partitioning(rp, eps_p, ions).to_string(index=False, float_format=lambda v: f"{v:7.3f}"))


if __name__ == "__main__":
    main()
