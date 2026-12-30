#!/bin/sh
# Verify the distributed files, run all finite checks and optionally rebuild.
set -eu
cd "$(dirname "$0")"
if [ -f SHA256SUMS ]; then
  if command -v sha256sum >/dev/null; then
    sha256sum --check SHA256SUMS
  elif command -v shasum >/dev/null; then
    shasum -a 256 --check SHA256SUMS
  else
    echo "Install sha256sum or shasum to validate the archive." >&2
    exit 1
  fi
fi
unset PYTHONOPTIMIZE
python3 check_arithmetic.py
python3 check_waves.py
python3 check_bessel.py
python3 check_sampling.py
python3 check_airy.py
if [ "$#" = 0 ]; then
  exit 0
fi
if [ "$1" != "--build" ] || [ "$#" != 1 ]; then
  echo "Use sh verify.sh [--build]" >&2
  exit 1
fi
dest=$(mktemp -d)
trap 'rm -rf "$dest"' EXIT
tectonic --keep-logs --outdir "$dest" main.tex
test -s "$dest/main.pdf"
if grep -E 'Overfull|undefined references|Citation .* undefined|Reference .* undefined' "$dest/main.log"; then
  echo "Inspect the LaTeX warnings above." >&2
  exit 1
fi
echo "Manuscript rebuild passed."
