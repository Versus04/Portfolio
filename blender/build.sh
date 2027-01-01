#!/usr/bin/env bash
# Rebuild the models and compress them for the web. Needs Blender 5 and Node.
# bash blender/build.sh            everything
# bash blender/build.sh huts stall just these
cd "$(dirname "$0")/.."
export BLENDER="${BLENDER:-/c/Program Files/Blender Foundation/Blender 5.3/blender.exe}"
one() {
  local script=landmarks log; log=$(mktemp)
  case $1 in cottage|traveller) script=$1 ;; esac
  "$BLENDER" -b --factory-startup --python-exit-code 1 -P "blender/$script.py" -- "$1" >"$log" 2>&1 &&
    npx -y @gltf-transform/cli meshopt "models/$1.glb" "models/$1.min.glb" >>"$log" 2>&1 &&
    mv "models/$1.min.glb" "models/$1.glb" && echo "built $1" || { echo "FAILED $1"; tail -20 "$log"; return 1; }
}
export -f one
[ $# -gt 0 ] || set -- cottage traveller computer camera huts easel house database table stall crates mailbox
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
