"""Result 105 control: the scorecard's default wall-jet job (src/turbmom/scorecard.py, kind 'walljet', FULL
configuration) for Result 61, the Principle and k-omega 2006, printed to full precision. The same script is run at the
base commit b54606b and at the result commit; S and y_m must be equal bit for bit (R105.md, Controls). Log: stdout.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

MODELS = ("r61", "principle", "komega")


def run(name):
    return SC._job(SC.resolve(name), "walljet", None, SC.FULL)


if __name__ == "__main__":
    with Pool(3) as p:
        out = p.map(run, MODELS)
    print("Result 105 control: default scorecard wall-jet job, FULL configuration")
    for name, r in zip(MODELS, out):
        print(f"{SC.LABEL[name]}: S {r['S']!r}, y_m/y_1/2 {r['ym']!r}")
