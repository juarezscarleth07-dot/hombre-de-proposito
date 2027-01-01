#!/bin/bash
# bash publicar.sh salida/nombre.mp4 -> imprime URL_OK y la URL publica. Solo toca la rama publicar-3d. Menos de 95 MB.
set -e; F=$(realpath "$1"); [ $(stat -c%s "$F") -lt 95000000 ] || { echo "ERROR: pesa demasiado"; exit 1; }
U=$(git -C "$(dirname "$0")" remote get-url origin); D=$(mktemp -d); cd $D; git init -q -b publicar-3d; git config user.name Claude; git config user.email noreply@anthropic.com; git config http.postBuffer 157286400
cp "$F" .; git add .; git commit -qm "Video para publicar: $(basename "$F")"; git remote add origin "$U"; git push -q -f origin publicar-3d
S=$(git rev-parse HEAD); P=$(echo "$U" | sed -E 's#.*github.com[/:]##; s#\.git$##'); sleep 4
for X in "$F"; do L=https://raw.githubusercontent.com/$P/$S/$(basename "$X"); [ "$(curl -fsSL $L | sha256sum | cut -d' ' -f1)" = "$(sha256sum "$X" | cut -d' ' -f1)" ] && echo "URL_OK $L" || { echo "ERROR: el enlace no coincide $L"; exit 1; }; done
