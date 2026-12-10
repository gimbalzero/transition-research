"""Convert the Princeton HRTF boundary-layer spreadsheet (Vallikivi, Hultmark & Smits 2015) to CSV.

Input: data/sources/hrtf_vallikivi2015/BL_vallikivi2015.xlsx (downloaded from
smits.princeton.edu/high-reynolds-number-boundary-layer-data; gitignored).  Sheets NSTAP_Prop / Pitot_Prop
(integral quantities and C_f per case) and NSTAP_data / Pitot_Data (y+, U+[, u2+]).
Run:  python3 -I data/bl_hrtf_vallikivi2015/make_hrtf.py   (needs pandas + openpyxl)
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "sources" / "hrtf_vallikivi2015" / "BL_vallikivi2015.xlsx"
OUT = Path(__file__).resolve().parent


def main():
    X = pd.read_excel(SRC, sheet_name=None, header=None)
    props, prof = [], []
    for probe in ("NSTAP", "Pitot"):
        P = X[f"{probe}_Prop"]
        cols = [str(c).strip() for c in P.iloc[0]]
        for _, r in P.iloc[1:].iterrows():
            props.append(dict(probe=probe, **{c: float(v) for c, v in zip(cols, r)}))
        D = X["NSTAP_data" if probe == "NSTAP" else "Pitot_Data"]
        for j in range(D.shape[1]):
            name = D.iloc[0, j]
            if isinstance(name, str) and name.startswith("Re"):
                case = name.replace(" ", "")
                ncol = 3 if probe == "NSTAP" else 2
                blk = D.iloc[3:, j:j + ncol].astype(float).dropna(subset=[j, j + 1])
                for _, r in blk.iterrows():
                    prof.append(dict(probe=probe, case=case, y_plus=r[j], U_plus=r[j + 1]))
    pd.DataFrame(props).to_csv(OUT / "properties.csv", index=False, float_format="%.6g")
    pd.DataFrame(prof).to_csv(OUT / "profiles.csv", index=False, float_format="%.6g")
    print(len(props), "cases,", len(prof), "profile points")


if __name__ == "__main__":
    main()
