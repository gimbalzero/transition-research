"""Run D48 with Lean 4.19.0. CI can bootstrap the pinned Linux release."""
import hashlib
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports/turbmom_ops/d48_lean/D48.lean"
RELEASE = "lean-4.19.0-linux"
URL = f"https://github.com/leanprover/lean4/releases/download/v4.19.0/{RELEASE}.tar.zst"
SHA = "6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe"


def pinned(exe):
    if not exe:
        return False
    result = subprocess.run([exe, "--version"], capture_output=True, text=True)
    return result.returncode == 0 and "version 4.19.0," in result.stdout and "6caaee842e94" in result.stdout


def install(folder):
    if (platform.system(), platform.machine()) != ("Linux", "x86_64"):
        raise RuntimeError("Provide Lean 4.19.0 on PATH")
    archive = folder / "lean.tar.zst"
    subprocess.run(["curl", "-fsSL", "--retry", "2", "-o", archive, URL], check=True)
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != SHA:
            raise RuntimeError("Lean release checksum mismatch")
    subprocess.run(["tar", "--zstd", "-xf", archive, "-C", folder, "--exclude=*.a",
                    "--exclude=*.ilean", f"{RELEASE}/bin/lean", f"{RELEASE}/lib/lean",
                    f"{RELEASE}/lib/libc++.so.1", f"{RELEASE}/lib/libc++abi.so.1"], check=True)
    return folder / RELEASE / "bin/lean"


def main():
    with tempfile.TemporaryDirectory() as temp:
        exe = shutil.which("lean")
        if not pinned(exe):
            exe = install(Path(temp))
        if not pinned(exe):
            raise RuntimeError("Wrong Lean version")
        result = subprocess.run([exe, "-t0", "-DwarningAsError=true", SOURCE],
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode or result.stdout.strip() != "'D48.round_faster' does not depend on any axioms":
            raise RuntimeError(result.stdout)
        print("Lean 4.19.0 6caaee842e94, trust 0, warnings fatal")
        print("D48.lean sha256", hashlib.sha256(SOURCE.read_bytes()).hexdigest())
        print(result.stdout.strip())


if __name__ == "__main__":
    main()
