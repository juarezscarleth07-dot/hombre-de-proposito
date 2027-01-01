#!/bin/bash
# bash armar_h.sh carpeta : videos HORIZONTALES de la Biblia (motor.js + motor_b.js + carpeta/escenas.js + fin_h.js)
set -e; cd "$(dirname "$0")"; cat motor.js motor_b.js "$1/escenas.js" fin_h.js | grep -v '^const B=\[\];$' > "_$1.js"; npx esbuild "_$1.js" --bundle --outfile="$1/b.js" --log-level=error
