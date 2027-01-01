#!/bin/bash
# bash armar.sh capNN : une motor.js + capNN/escenas.js + fin.js en capNN/b.js (repetir tras cada cambio)
set -e; cd "$(dirname "$0")"; cat motor.js "$1/escenas.js" fin.js > "_$1.js"; npx esbuild "_$1.js" --bundle --outfile="$1/b.js" --log-level=error
