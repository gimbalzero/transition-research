"""tools/affected_scripts.py on a small made-up repository."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import affected_scripts as A  # noqa: E402

FILES = {
    "src/turbmom/deep.py": "X = 1\n", "src/turbmom/top.py": "from . import deep\n", "src/turbmom/other.py": "",
    "tools/by_name.py": "", "tools/reader.py": "P = 'data/pipes/one.csv'\n",
    "validation/turbmom_direct.py": "from turbmom import top\n", "validation/turbmom_named.py": "R.load(ROOT, 'by_name')\n",
    "validation/turbmom_data.py": "import reader\n", "validation/turbmom_none.py": "import numpy\nS = 'other'\n",
    "validation/turbmom_helper_common.py": "from turbmom import deep\n",
}


def test_users_directly_through_others_by_name_and_of_data(tmp_path):
    for name, text in FILES.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
        if name.startswith("validation") and "common" not in name:
            (tmp_path / name).with_suffix(".log").write_text("x\n")
    got = A.users(["src/turbmom/deep.py", "src/turbmom/other.py", "tools/by_name.py", "data/pipes/one.csv", "data/pipes/two.csv", "data/else/x.csv"], tmp_path)
    assert got == {"src/turbmom/deep.py": ["turbmom_direct.py"], "src/turbmom/other.py": [], "tools/by_name.py": ["turbmom_named.py"],
                   "data/pipes/one.csv": ["turbmom_data.py"], "data/pipes/two.csv": [], "data/else/x.csv": []}


def test_the_acceptance_scripts_are_found_through_their_shared_module():
    got = A.users(["validation/turbmom_b1d_ssglrr_accept_common.py"])["validation/turbmom_b1d_ssglrr_accept_common.py"]
    assert {"turbmom_b1d_ssglrr_accept_set.py", "turbmom_b1d_ssglrr_accept_cases.py"} <= set(got)
