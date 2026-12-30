#!/bin/bash
# Uso: bash publicar.sh salida/nombre.mp4 salida/nombre.jpg  -> imprime las URL publicas del video y la miniatura.
# Guarda SOLO el ultimo video en la rama "publicar-biblia" (se reemplaza cada vez). El video debe pesar menos de 95 MB.
set -e; F=$(realpath "$1"); J=$(realpath "$2"); [ $(stat -c%s "$F") -lt 95000000 ] || { echo "ERROR: pesa demasiado"; exit 1; }
U=$(git -C "$(dirname "$0")" remote get-url origin); D=$(mktemp -d); cd $D; git init -q -b publicar-biblia; git config user.name Claude; git config user.email noreply@anthropic.com; git config http.postBuffer 157286400
cp "$F" "$J" .; git add .; git commit -qm "Video para publicar: $(basename "$F")"; git remote add origin "$U"; git push -q -f origin publicar-biblia
S=$(git rev-parse HEAD); P=$(echo "$U" | sed -E 's#.*github.com[/:]##; s#\.git$##'); sleep 4
for X in "$F" "$J"; do L=https://raw.githubusercontent.com/$P/$S/$(basename "$X"); [ "$(curl -fsSL $L | sha256sum | cut -d' ' -f1)" = "$(sha256sum "$X" | cut -d' ' -f1)" ] && echo "URL_OK $L" || { echo "ERROR: el enlace no coincide $L"; exit 1; }; done
