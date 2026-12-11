"""Sealed held-out vault: commit-reveal for blind targets.

    python tools/vault.py seal   <name> <targets.json> [--plaintext-out PATH]
    python tools/vault.py reveal <name> <plaintext.json> --freeze <reservation path>
    python tools/vault.py score  <name> <rule-results.json>
    python tools/vault.py verify <name>          # re-check a revealed vault against its commit file
    python tools/vault.py status                 # list vaults and whether each is sealed or revealed

Purpose: held-out targets that no research session can see until a rule is frozen, so self-improvement cannot fit
them. Rules and file formats: reports/turbmom_ops/vault/README.md. Standard library only.

Seal writes reports/turbmom_ops/vault/<name>.commit.json with, per target, the row name, quantity and units and a
SHA-256 of the canonical JSON of {row, quantity, units, value_band, source, salt}. The plaintext (with the random
salts) is printed once and never written inside the repository: the parent stores it in the owner's Drive.

Reveal refuses unless (1) the commit file is committed and unchanged since its single sealing commit, (2) the
reservation file is committed and has no uncommitted edits, and (3) no reveal exists yet. Every hash must match.
It writes <name>.revealed.json recording the reservation's commit SHA; the first reveal date is permanent.
"""
import argparse
import datetime as dt
import hashlib
import json
import secrets
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAULT_REL = Path("reports/turbmom_ops/vault")
SCHEME = "sha256 of canonical JSON {row, quantity, units, value_band, source, salt}; v1"
HASHED_FIELDS = ("row", "quantity", "units", "value_band", "source", "salt")


class VaultError(Exception):
    pass


def canonical(obj):
    """Canonical JSON bytes: sorted keys, no whitespace, UTF-8. The hash is over exactly these bytes."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def target_hash(t):
    return hashlib.sha256(canonical({k: t[k] for k in HASHED_FIELDS})).hexdigest()


def _band(b, where):
    if (not isinstance(b, list) or len(b) != 2 or not all(isinstance(x, (int, float)) and not isinstance(x, bool)
                                                           for x in b) or b[0] > b[1]):
        raise VaultError(f"{where}: value_band must be [low, high] numbers with low <= high, got {b!r}")
    return [float(b[0]), float(b[1])]


def _load_targets(path):
    data = json.loads(Path(path).read_text())
    targets = data["targets"] if isinstance(data, dict) else data
    if not isinstance(targets, list) or not targets:
        raise VaultError(f"{path}: no targets (expected a list, or {{\"targets\": [...]}})")
    out, seen = [], set()
    for i, t in enumerate(targets):
        where = f"{path} target {i}"
        for k in ("row", "quantity", "units", "value_band", "source"):
            if k not in t:
                raise VaultError(f"{where}: missing '{k}'")
        for k in ("row", "quantity", "units", "source"):
            if not isinstance(t[k], str) or not t[k].strip():
                raise VaultError(f"{where}: '{k}' must be a non-empty string")
        key = (t["row"], t["quantity"])
        if key in seen:
            raise VaultError(f"{where}: duplicate (row, quantity) {key}")
        seen.add(key)
        out.append(dict(t, value_band=_band(t["value_band"], where)))
    return out


def paths(root, name):
    if not name or any(c in name for c in "/\\ ") or name.startswith("."):
        raise VaultError(f"bad vault name {name!r}: use letters, digits, '-' or '_'")
    d = Path(root) / VAULT_REL
    return d / f"{name}.commit.json", d / f"{name}.revealed.json"


def _git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if r.returncode:
        raise VaultError(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout.strip()


def _rel(root, p):
    p = Path(p)
    p = (p if p.is_absolute() else Path.cwd() / p).resolve()
    try:
        return p.relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        raise VaultError(f"{p} is not inside the repository {root}")


def _committed_unchanged(root, rel, what):
    """Commits touching `rel` (newest first); refuse if none or if the working copy differs from HEAD."""
    shas = _git(root, "log", "--format=%H", "--", rel).split()
    if not shas:
        raise VaultError(f"{what} {rel} is not in git history: commit it first")
    if _git(root, "status", "--porcelain", "--", rel):
        raise VaultError(f"{what} {rel} has uncommitted changes: commit them first")
    return shas


# ---------------------------------------------------------------------------------------------------------------- seal
def seal(root, name, targets_path, today=None, salt_fn=None):
    """Write the commit file and return the plaintext dict (to be stored outside the repository)."""
    commit_p, revealed_p = paths(root, name)
    if commit_p.exists() or revealed_p.exists():
        raise VaultError(f"vault '{name}' already exists: a vault is sealed once and never reused")
    salt_fn = salt_fn or (lambda: secrets.token_hex(16))
    today = today or dt.date.today().isoformat()
    targets = [dict(t, salt=salt_fn()) for t in _load_targets(targets_path)]
    commit = {
        "name": name,
        "sealed": today,
        "scheme": SCHEME,
        "targets": [{"row": t["row"], "quantity": t["quantity"], "units": t["units"], "sha256": target_hash(t)}
                    for t in targets],
    }
    plaintext = {
        "name": name,
        "sealed": today,
        "note": "PLAINTEXT of a sealed vault. Store in the owner's Drive; never commit before the reveal.",
        "targets": [{k: t[k] for k in HASHED_FIELDS} for t in targets],
    }
    commit_p.parent.mkdir(parents=True, exist_ok=True)
    commit_p.write_text(json.dumps(commit, indent=2, ensure_ascii=False) + "\n")
    return plaintext


# -------------------------------------------------------------------------------------------------------------- reveal
def check_hashes(commit, plaintext):
    """Raise VaultError listing every mismatch; plaintext must hold exactly the sealed targets, in order."""
    ct, pt = commit["targets"], plaintext.get("targets", [])
    errors = []
    if len(ct) != len(pt):
        errors.append(f"commit file has {len(ct)} targets, plaintext has {len(pt)}")
    for i, (c, p) in enumerate(zip(ct, pt)):
        missing = [k for k in HASHED_FIELDS if k not in p]
        if missing:
            errors.append(f"target {i} ({c['row']}): plaintext lacks {missing}")
            continue
        for k in ("row", "quantity", "units"):
            if c[k] != p[k]:
                errors.append(f"target {i}: {k} {p[k]!r} in plaintext, {c[k]!r} sealed")
        if target_hash(p) != c["sha256"]:
            errors.append(f"target {i} ({c['row']} / {c['quantity']}): HASH MISMATCH")
    if errors:
        raise VaultError("TAMPER CHECK FAILED, nothing revealed:\n  " + "\n  ".join(errors))


def reveal(root, name, plaintext_path, freeze, today=None):
    commit_p, revealed_p = paths(root, name)
    if revealed_p.exists():
        first = json.loads(revealed_p.read_text()).get("first_reveal")
        raise VaultError(f"vault '{name}' was already revealed on {first}; the first reveal date is permanent and a "
                         "revealed vault is never reused as blind")
    if not commit_p.exists():
        raise VaultError(f"no commit file for vault '{name}' ({commit_p})")
    commit_rel = _rel(root, commit_p)
    seal_shas = _committed_unchanged(root, commit_rel, "commit file")
    if len(seal_shas) != 1:
        raise VaultError(f"commit file {commit_rel} was changed after sealing ({len(seal_shas)} commits touch it): "
                         "a sealed vault must be committed exactly once")
    res_rel = _rel(root, freeze)
    res_shas = _committed_unchanged(root, res_rel, "reservation")
    commit = json.loads(_git(root, "show", f"HEAD:{commit_rel}"))
    plaintext = json.loads(Path(plaintext_path).read_text())
    check_hashes(commit, plaintext)
    targets = []
    for c, p in zip(commit["targets"], plaintext["targets"]):
        targets.append({k: p[k] for k in HASHED_FIELDS} | {"sha256": c["sha256"],
                                                           "value_band": _band(p["value_band"], c["row"])})
    revealed = {
        "name": name,
        "sealed": commit["sealed"],
        "seal_commit": seal_shas[0],
        "first_reveal": today or dt.date.today().isoformat(),
        "blind": False,
        "reservation": res_rel,
        "reservation_commit": res_shas[0],
        "reservation_first_commit": res_shas[-1],
        "reservation_commit_date": _git(root, "show", "-s", "--format=%cI", res_shas[0]),
        "scheme": commit["scheme"],
        "targets": targets,
    }
    revealed_p.write_text(json.dumps(revealed, indent=2, ensure_ascii=False) + "\n")
    return revealed


def verify(root, name):
    """Re-check a revealed vault's targets against the committed hashes (anyone can do this after the reveal)."""
    commit_p, revealed_p = paths(root, name)
    if not revealed_p.exists():
        raise VaultError(f"vault '{name}' is not revealed")
    check_hashes(json.loads(commit_p.read_text()), json.loads(revealed_p.read_text()))
    return True


# --------------------------------------------------------------------------------------------------------------- score
def _predictions(results):
    preds = results.get("predictions", results)
    if isinstance(preds, dict):  # {"row": value} or {"row | quantity": value}
        return {tuple(s.strip() for s in k.split("|")) if "|" in k else (k,): v for k, v in preds.items()}
    return {(p["row"], p["quantity"]): p.get("value") for p in preds}


def score(root, name, results_path):
    """Score a frozen rule's predictions against the revealed bands. Missing or non-numeric = failed."""
    _, revealed_p = paths(root, name)
    if not revealed_p.exists():
        raise VaultError(f"vault '{name}' is not revealed: freeze the rule, commit the reservation, then reveal")
    revealed = json.loads(revealed_p.read_text())
    results = json.loads(Path(results_path).read_text())
    preds = _predictions(results)
    rows = []
    for t in revealed["targets"]:
        v = preds.get((t["row"], t["quantity"]), preds.get((t["row"],)))
        lo, hi = t["value_band"]
        ok = isinstance(v, (int, float)) and not isinstance(v, bool) and lo <= v <= hi
        rows.append(dict(row=t["row"], quantity=t["quantity"], units=t["units"], band=[lo, hi], value=v, passed=ok))
    return dict(vault=name, rule=results.get("rule"), rule_commit=results.get("commit"),
                reservation_commit=revealed["reservation_commit"], rows=rows,
                passed=sum(r["passed"] for r in rows), total=len(rows))


def format_score(s):
    L = [f"Vault {s['vault']}: rule {s['rule'] or '?'} (commit {s['rule_commit'] or '?'}; "
         f"reservation {s['reservation_commit'][:12]})",
         "",
         "| Row | Quantity | Band | Predicted | Pass |",
         "|---|---|---|---|---|"]
    for r in s["rows"]:
        v = "cannot run" if r["value"] is None else (f"{r['value']:.4g}" if isinstance(r["value"], (int, float))
                                                     else repr(r["value"]))
        L.append(f"| {r['row']} | {r['quantity']} ({r['units']}) | {r['band'][0]:.4g}-{r['band'][1]:.4g} | {v} | "
                 f"{'✓' if r['passed'] else '✗'} |")
    L += ["", f"vault {s['vault']}: {s['passed']}/{s['total']} pass"]
    return "\n".join(L)


def status(root):
    d = Path(root) / VAULT_REL
    out = []
    for c in sorted(d.glob("*.commit.json")):
        name = c.name[: -len(".commit.json")]
        r = d / f"{name}.revealed.json"
        info = json.loads(c.read_text())
        state = f"revealed {json.loads(r.read_text())['first_reveal']}" if r.exists() else "SEALED (blind)"
        out.append(f"{name}: sealed {info['sealed']}, {len(info['targets'])} targets, {state}")
    return out


# ----------------------------------------------------------------------------------------------------------------- cli
def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT), help="repository root (default: this repository)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("seal"); p.add_argument("name"); p.add_argument("targets")
    p.add_argument("--plaintext-out", help="also write the plaintext here (must be OUTSIDE the repository)")
    p = sub.add_parser("reveal"); p.add_argument("name"); p.add_argument("plaintext")
    p.add_argument("--freeze", required=True, help="path of the committed reservation (RNN.md) of the frozen rule")
    p = sub.add_parser("score"); p.add_argument("name"); p.add_argument("results")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("verify"); p.add_argument("name")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    try:
        if a.cmd == "seal":
            if a.plaintext_out:
                out = Path(a.plaintext_out).resolve()
                if out == root or root in out.parents:
                    raise VaultError("--plaintext-out must be outside the repository")
            pt = seal(root, a.name, a.targets)
            text = json.dumps(pt, indent=2, ensure_ascii=False)
            if a.plaintext_out:
                Path(a.plaintext_out).write_text(text + "\n")
            print(f"# Sealed vault '{a.name}': commit file {paths(root, a.name)[0].relative_to(root)}", file=sys.stderr)
            print("# Store the PLAINTEXT below in the owner's Drive now. It is not saved in the repository.",
                  file=sys.stderr)
            print(text)
        elif a.cmd == "reveal":
            r = reveal(root, a.name, a.plaintext, a.freeze)
            print(f"vault {a.name}: all {len(r['targets'])} hashes match; revealed {r['first_reveal']} against "
                  f"{r['reservation']} @ {r['reservation_commit']}")
        elif a.cmd == "score":
            s = score(root, a.name, a.results)
            print(json.dumps(s, indent=2, ensure_ascii=False) if a.json else format_score(s))
        elif a.cmd == "verify":
            verify(root, a.name)
            print(f"vault {a.name}: revealed targets match the sealed hashes")
        elif a.cmd == "status":
            print("\n".join(status(root)) or "no vaults")
    except VaultError as e:
        print(f"vault: ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
