"""Validation datasets: experimental and DNS values with their sources.

Each file in ``data/`` (at the repository root) is one dataset. Every record carries a
value (or a range), its units, the stated measurement uncertainty, a provenance label
(DIRECT: tabulated or stated in the text; DIGITIZABLE: read off a plot) and the source
table, figure or page. The schema is described in ``data/README.md``.

Typical use::

    from hyptran import data
    ds = data.load("hwt8_onset")
    for r in data.select(ds, quantity="transition_onset_x"):
        print(r["conditions"], data.to_si(r))
"""
from __future__ import annotations

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
PROVENANCE = ("DIRECT", "DIGITIZABLE")
# Unit string -> factor to SI (deg and percent are kept as plain multipliers;
# "unstated" means the source gives no units, and has no conversion).
UNITS = {
    "1": 1.0, "%": 0.01,
    "m": 1.0, "cm": 1e-2, "mm": 1e-3, "um": 1e-6,
    "Pa": 1.0, "kPa": 1e3, "MPa": 1e6,
    "K": 1.0, "deg": 1.0, "m/s": 1.0,
    "Hz": 1.0, "kHz": 1e3,
    "1/m": 1.0, "1e6/m": 1e6,
    "unstated": None,
}
_REQUIRED = ("id", "quantity", "units", "provenance", "source", "locator", "verified")


def names() -> list[str]:
    """Dataset names (file stems) available in DATA_DIR."""
    return sorted(p.stem for p in DATA_DIR.glob("*.json"))


def load(name: str, check: bool = True) -> dict:
    """Load one dataset; raise ValueError if check is set and it breaks the schema."""
    with open(DATA_DIR / f"{name}.json", encoding="utf-8") as fh:
        ds = json.load(fh)
    if check:
        problems = validate(ds)
        if problems:
            raise ValueError(f"{name}: " + "; ".join(problems))
    return ds


def select(ds: dict, quantity: str | None = None, **conditions) -> list[dict]:
    """Records with the given quantity whose conditions include all given key/values."""
    out = []
    for r in ds["records"]:
        if quantity is not None and r["quantity"] != quantity:
            continue
        c = r.get("conditions", {})
        if all(k in c and c[k] == v for k, v in conditions.items()):
            out.append(r)
    return out


def get(ds: dict, record_id: str) -> dict:
    for r in ds["records"]:
        if r["id"] == record_id:
            return r
    raise KeyError(record_id)


def to_si(record: dict, key: str = "value"):
    """A record's value (key="value"), range, uncertainty or readoff_uncertainty in SI.

    Ranges come back as a (lo, hi) tuple with None for an open end.
    """
    f = UNITS[record["units"]]
    if f is None:
        raise ValueError(f"{record['id']}: units are not stated in the source")
    v = record.get(key)
    if v is None:
        return None
    if isinstance(v, list):
        return tuple(None if x is None else x * f for x in v)
    return v * f


def _is_num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def validate(ds: dict) -> list[str]:
    """Schema problems in a dataset (an empty list means it is valid)."""
    p = []
    for k in ("schema_version", "id", "title", "description", "sources", "records"):
        if k not in ds:
            p.append(f"missing top-level key {k!r}")
    if p:
        return p
    for key, s in ds["sources"].items():
        if not s.get("citation"):
            p.append(f"source {key}: no citation")
        if not (s.get("doi") or s.get("url") or s.get("note")):
            p.append(f"source {key}: no DOI or URL, and no note saying why")
    seen = set()
    for r in ds["records"]:
        rid = r.get("id", "?")
        if rid in seen:
            p.append(f"{rid}: duplicate id")
        seen.add(rid)
        for k in _REQUIRED:
            if k not in r or r[k] in ("", None):
                p.append(f"{rid}: missing {k}")
        if r.get("source") not in ds["sources"]:
            p.append(f"{rid}: unknown source {r.get('source')!r}")
        if r.get("units") not in UNITS:
            p.append(f"{rid}: unknown units {r.get('units')!r}")
        if r.get("units") == "unstated" and not r.get("note"):
            p.append(f"{rid}: units unstated without a note")
        if r.get("provenance") not in PROVENANCE:
            p.append(f"{rid}: provenance must be one of {PROVENANCE}")
        if "uncertainty" not in r:
            p.append(f"{rid}: no uncertainty key (use null if none is stated)")
        elif r["uncertainty"] is not None and not (_is_num(r["uncertainty"]) and r["uncertainty"] >= 0):
            p.append(f"{rid}: uncertainty must be a non-negative number or null")
        if r.get("provenance") == "DIGITIZABLE":
            if "readoff_uncertainty" not in r:
                p.append(f"{rid}: DIGITIZABLE without readoff_uncertainty key")
        elif "readoff_uncertainty" in r:
            p.append(f"{rid}: readoff_uncertainty on a DIRECT value")
        v, rg = r.get("value"), r.get("range")
        if v is not None and not _is_num(v):
            p.append(f"{rid}: value is not a number")
        if rg is not None:
            ok = (isinstance(rg, list) and len(rg) == 2 and any(x is not None for x in rg)
                  and all(x is None or _is_num(x) for x in rg))
            if ok and None not in rg and rg[0] > rg[1]:
                ok = False
            if not ok:
                p.append(f"{rid}: bad range {rg!r}")
        if v is None and rg is None:
            p.append(f"{rid}: neither value nor range")
        if r.get("verified") is True and not r.get("verified_note"):
            p.append(f"{rid}: verified without verified_note")
    return p
