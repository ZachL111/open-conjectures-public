#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean -DwarningAsError=true QuadraticPoints.lean
