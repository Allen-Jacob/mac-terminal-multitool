#!/bin/sh
set -eu
SOURCE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DEST="${MULTITOOL_BIN_DIR:-$HOME/.local/bin}"
mkdir -p "$DEST"
if [ -e "$DEST/multitool" ] && [ ! -L "$DEST/multitool" ]; then
    echo "Une commande existe déjà : $DEST/multitool. Aucune modification effectuée." >&2
    exit 1
fi
ln -sfn "$SOURCE/multitool" "$DEST/multitool"
printf 'Commande installée : %s/multitool\n' "$DEST"
printf 'Si nécessaire, ajoute cette ligne dans ~/.zshrc :\nexport PATH="$HOME/.local/bin:$PATH"\n'
