import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("constants_tool", ROOT / "tools" / "constants.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def test_committed_registries_pass():
    for name, reg in C.load().items():
        assert C.check_one(reg, name) == []


def test_unregistered_literal_is_caught():
    reg = json.loads((C.DIR / "principle.json").read_text())
    reg["entries"] = [e for e in reg["entries"] if e["name"] != "edge level"]
    assert any("literal 0.01" in x for x in C.check_one(reg, "principle"))


def test_unregistered_const_key_is_caught():
    reg = json.loads((C.DIR / "principle.json").read_text())
    reg["entries"] = [e for e in reg["entries"] if e["name"] != "p"]
    assert any("['p']" in x for x in C.check_one(reg, "principle"))


def test_derived_needs_commit_order_and_judge():
    reg = dict(entries=[dict(name="x", value=0.3, **{"class": "derived"}, source="D0")])
    assert any("derived needs" in x for x in C.check_one(reg, "t"))
    reg = dict(entries=[dict(name="x", value=0.3, **{"class": "derived"}, source="D0", condition_commit="HEAD",
                             value_commit="HEAD", judge_report="README.md")])
    assert any("strict ancestor" in x for x in C.check_one(reg, "t"))
