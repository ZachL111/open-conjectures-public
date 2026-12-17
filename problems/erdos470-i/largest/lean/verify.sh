#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean -j1 -DwarningAsError=true Intervals.lean
