#!/usr/bin/env bash
# look_all.sh outdir names... : build each island and save a still from the site's angle, four at a time
cd "$(dirname "$0")/.."; out=$1; shift
export BLENDER="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.3/blender.exe}" out
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c '"$BLENDER" -b --factory-startup -P blender/landmarks.py -- {} 2>&1 | grep -iE "error|line [0-9]|faces" | sed "s/^/{}: /"; "$BLENDER" -b blender/{}.blend -P blender/look.py -- "$out/{}.png" island 0 0.6 0 21 2>&1 | grep -iE "error"'
