#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean -DwarningAsError=true MoserLifts.lean
lean -DwarningAsError=true ResidueLifting.lean
