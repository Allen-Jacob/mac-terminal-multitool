#!/bin/sh
set -eu
SOURCE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if ! command -v python3 >/dev/null 2>&1; then
    printf 'Python 3 est nécessaire. Installe-le depuis https://www.python.org/downloads/macos/ puis relance ce fichier.\n'
    printf 'Appuie sur Entrée pour fermer.\n'
    read -r answer
    exit 1
fi
exec python3 "$SOURCE/multitool" "$@"
