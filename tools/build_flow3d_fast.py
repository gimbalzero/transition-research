"""Build the C++ library of the optional flow3d_rans fast backend (src/turbmom/_flow3d_fast.cpp) ahead of time.

    .venv/bin/python tools/build_flow3d_fast.py [--force]

The library is also built on first use. It goes to $TURBMOM_BUILD_DIR or ~/.cache/turbmom (never committed), named
by the hash of the source and the compiler flags (g++ -O3 -march=native -fopenmp; $CXX overrides the compiler).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import flow3d_fast  # noqa: E402

if __name__ == "__main__":
    print(flow3d_fast.build(force="--force" in sys.argv))
