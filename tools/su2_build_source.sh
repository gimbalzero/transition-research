#!/usr/bin/env bash
# Build SU2 8.5.0 from its official source (owner decision 2026-12-18: SU2 is the default solver for 2D and
# separated rows; we need a build we can patch).
#
#   tools/su2_build_source.sh DIR [vanilla|patched|conda-replica]
#
# Idempotent. Clones tag v8.5.0 of https://github.com/su2code/SU2 (shallow; the commit SHA is checked: the tag is
# pinned) to DIR/src-<variant>, applies (variant "patched", the default) every tools/su2_patches/*.patch in name
# order, configures with SU2's own meson/ninja (./meson.py; its preconfigure step runs `git submodule update` for
# the pinned submodules: meson, ninja, CoDiPack, MeDiPack, ...) and installs to DIR/<variant>/bin/SU2_CFD.
# "vanilla" applies no patch. The GitHub release tarball (what conda-forge builds from) is the same tree, but
# archive downloads are refused by the cloud proxy, so git is the route here.
# If DIR/<variant>/bin/SU2_CFD exists and DIR/<variant>/build_info.txt records the same commit, patch hashes and
# options, it only prints that and exits.
#
# Options (fixed, recorded in DIR/<variant>/build_info.txt with the compiler version and the flags meson used):
#   --buildtype=release (SU2 default, -O3), -Dcpu-arch=native (SU2 default; conda-forge's build uses the same),
#   -Dwith-mpi=disabled (serial), -Denable-tecio=false -Denable-cgns=false (not needed; faster), everything else
#   SU2's defaults (no AD, no OpenMP, no pywrapper).
# PATCH_UPTO=NNNN applies only the patches numbered up to NNNN (installs to DIR/<variant>-upto-NNNN[-arch]).
# CPU_ARCH=<gcc -march value> replaces -Dcpu-arch=native (diagnostic; installs to DIR/<variant>-<arch>).
# Compiler: the system g++ unless CXX/CC are set (e.g. CC=gcc-14 CXX=g++-14). Threads for ninja: NJOBS (default nproc).
# Variant "conda-replica" (diagnostic): no patch, the conda-forge recipe's options (-Dcpu-arch=native
#   -Denable-openblas=true, MPI and TecIO/CGNS at SU2's defaults; AD and pywrapper builds left out, they do not
#   touch SU2_CFD). Run it inside an environment with conda-forge's compiler, so CC/CXX/CXXFLAGS/LDFLAGS are the
#   recipe's: MAMBA_ROOT_PREFIX=D/root D/bin/micromamba create -p D/env_gcc14 -c conda-forge gxx_linux-64=14.3.0
#   gcc_linux-64=14.3.0 openmpi=5.0.11 openblas=0.3 lapack "blas-devel=*=*openblas" pkg-config python=3.11 zlib, then
#   D/bin/micromamba run -p D/env_gcc14 tools/su2_build_source.sh DIR conda-replica
# Timing on the 4-core helper container (2026-12-18): see reports/turbmom_ops/su2_source_build.md.
set -euo pipefail
[ "$#" -ge 1 ] || { echo "usage: $0 DIR [vanilla|patched]" >&2; exit 2; }
REPO=$(cd "$(dirname "$0")/.." && pwd)
DIR=$(mkdir -p "$1" && cd "$1" && pwd)
VARIANT=${2:-patched}
case "$VARIANT" in vanilla|patched|conda-replica) ;; *) echo "variant must be vanilla, patched or conda-replica" >&2; exit 2;; esac
TAG=v8.5.0
GITURL=https://github.com/su2code/SU2.git
COMMIT=12eb826f049ef7f67df974dfcb44cf36ee07c0f8   # tag v8.5.0 "Harrier"
OPTS="--buildtype=release -Dcpu-arch=native -Dwith-mpi=disabled -Denable-tecio=false -Denable-cgns=false"
if [ "$VARIANT" = conda-replica ]; then
  OPTS="--buildtype=release -Dcpu-arch=native -Denable-openblas=true"
  [ -n "${CONDA_PREFIX:-}" ] && export PKG_CONFIG_PATH="$CONDA_PREFIX/lib/pkgconfig"
fi
if [ -n "${CPU_ARCH:-}" ]; then           # override -march (diagnostic); installs to DIR/<variant>-<arch>
  OPTS=${OPTS/-Dcpu-arch=native/-Dcpu-arch=$CPU_ARCH}
fi
export CC=${CC:-gcc} CXX=${CXX:-g++}
PATCHES=()
if [ "$VARIANT" = patched ]; then
  for p in "$REPO"/tools/su2_patches/*.patch; do
    [ -e "$p" ] || continue
    # PATCH_UPTO=0003 applies only patches numbered up to 0003 (the baseline of the patch-0004/0005 identity checks)
    if [ -n "${PATCH_UPTO:-}" ] && [ "$((10#$(basename "$p" | cut -c1-4)))" -gt "$((10#$PATCH_UPTO))" ]; then continue; fi
    PATCHES+=("$p")
  done
fi
PHASH=$( { for p in "${PATCHES[@]+"${PATCHES[@]}"}"; do sha256sum "$p" | cut -c1-64; done; } | tr '\n' ' ')
KEY="commit $COMMIT; patches [$PHASH]; options $OPTS; CXX $($CXX --version | head -1); CXXFLAGS ${CXXFLAGS:-}"
PREFIX="$DIR/$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}"
if [ -x "$PREFIX/bin/SU2_CFD" ] && [ -f "$PREFIX/build_info.txt" ] && grep -qxF "key: $KEY" "$PREFIX/build_info.txt"; then
  echo "su2_build_source: $PREFIX/bin/SU2_CFD is up to date ($VARIANT)"; exit 0
fi
SRC="$DIR/src-$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}"
rm -rf "$SRC" "$PREFIX"
git -c advice.detachedHead=false clone -q --depth 1 --branch "$TAG" "$GITURL" "$SRC"
GOT=$(git -C "$SRC" rev-parse HEAD)
[ "$GOT" = "$COMMIT" ] || { echo "tag $TAG is at $GOT, expected $COMMIT" >&2; exit 1; }
for p in "${PATCHES[@]+"${PATCHES[@]}"}"; do
  echo "su2_build_source: applying $(basename "$p")"
  patch -d "$SRC" -p1 --forward --no-backup-if-mismatch < "$p"
done
T0=$(date +%s)
cd "$SRC"
python3 ./meson.py setup build --prefix="$PREFIX" $OPTS > "$DIR/configure-$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}.log" 2>&1 \
  || { tail -40 "$DIR/configure-$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}.log"; exit 1; }
T1=$(date +%s)
./ninja -C build -j "${NJOBS:-$(nproc)}" install > "$DIR/build-$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}.log" 2>&1 || { tail -60 "$DIR/build-$VARIANT${PATCH_UPTO:+-upto-$PATCH_UPTO}${CPU_ARCH:+-$CPU_ARCH}.log"; exit 1; }
T2=$(date +%s)
FLAGS=$(python3 - "$SRC/build/compile_commands.json" <<'EOF'
import json, sys, shlex
cmds = json.load(open(sys.argv[1]))
c = next(c for c in cmds if c["file"].endswith("CEulerSolver.cpp"))
args = shlex.split(c["command"])
print(" ".join(a for a in args[1:] if a.startswith(("-O", "-m", "-f", "-D", "-std", "-g"))))
EOF
)
{
  echo "key: $KEY"
  echo "variant: $VARIANT"
  echo "source: $GITURL tag $TAG commit $COMMIT"
  for p in "${PATCHES[@]+"${PATCHES[@]}"}"; do echo "patch: $(basename "$p") sha256 $(sha256sum "$p" | cut -c1-64)"; done
  echo "meson options: $OPTS"
  echo "CC: $($CC --version | head -1)"
  echo "CXX: $($CXX --version | head -1)"
  echo "CXXFLAGS (environment): ${CXXFLAGS:-}"
  echo "compile flags (CEulerSolver.cpp): $FLAGS"
  echo "host: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | sed 's/^ //'); $(nproc) cores"
  echo "configure_s: $((T1 - T0)); build_s: $((T2 - T1)); ninja jobs: ${NJOBS:-$(nproc)}"
  echo "built: $(date -u +%FT%TZ)"
} > "$PREFIX/build_info.txt"
cat "$PREFIX/build_info.txt"
"$PREFIX/bin/SU2_CFD" --help 2>&1 | head -3 || true
echo "su2_build_source: done; SU2_CFD at $PREFIX/bin/SU2_CFD"
