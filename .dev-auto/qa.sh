#!/usr/bin/env bash
# QA de space-agent pour dev-auto (javascript) ; la CI (.woodpecker.yml) lance la même.
# Usage : qa.sh <dossier du dépôt à vérifier> ; DEV_AUTO_VENV fourni par le moteur.
# Le moteur ajoute ensuite sa recherche de secrets et de termes proscrits.
set -uo pipefail
cd "${1:-.}" || exit 2
e=0
if [ -f package-lock.json ]; then npm ci --no-audit --no-fund || exit 1; else npm install --no-audit --no-fund || exit 1; fi
echo "== npm test"; npm test --if-present || e=1
if [ "$e" -eq 0 ]; then echo "QA : VERTE"; else echo "QA : ROUGE"; fi
exit "$e"
