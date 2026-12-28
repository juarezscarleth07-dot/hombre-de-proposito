#!/bin/bash
# Uso: bash publicar.sh salida/nombre.mp4   -> imprime la URL publica directa del video.
# Guarda SOLO el ultimo video en la rama "publicar" (se reemplaza cada vez, para no llenar el repositorio).
set -e; F=$(realpath "$1"); N=$(basename "$F"); U=$(git -C "$(dirname "$0")" remote get-url origin)
D=$(mktemp -d); cd $D; git init -q -b publicar; git config user.name Claude; git config user.email noreply@anthropic.com
cp "$F" "$N"; git add "$N"; git commit -qm "Video para publicar: $N"; git remote add origin "$U"; git push -q -f origin publicar
S=$(git rev-parse HEAD); P=$(echo "$U" | sed -E 's#.*github.com[/:]##; s#\.git$##')
L=https://raw.githubusercontent.com/$P/$S/$N; sleep 3
[ "$(curl -fsSL $L | sha256sum | cut -d' ' -f1)" = "$(sha256sum "$F" | cut -d' ' -f1)" ] && echo "URL_OK $L" || { echo "ERROR: el enlace no coincide $L"; exit 1; }
