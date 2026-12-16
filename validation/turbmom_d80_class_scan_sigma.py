"""D80 section 3 (frozen before this script ran): the section 0 scan with sigma in {1.6, 2.0, 2.5, 3.0, 4.0}.

    python validation/turbmom_d80_class_scan_sigma.py     # -> turbmom_d80_class_scan_sigma.log
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_d80_class_scan as S  # noqa: E402

S.BOX["s"] = (1.6, 2.0, 2.5, 3.0, 4.0)
S.HERE = HERE

if __name__ == "__main__":
    S.main()
