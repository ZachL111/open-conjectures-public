#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean -DwarningAsError=true CycleProjection.lean
lean -DwarningAsError=true SliceBudget.lean
