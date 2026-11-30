# CLAUDE.md — space-agent

Space Agent (Node.js), cadre d'agents dont le homelab se sert comme moteur **et**
interface du tableau de bord Agentic OS (`agent.homelab`). C'est un fork : le
code vient en majorité de l'amont.

## Les instructions du projet sont dans `AGENTS.md`

Ce dépôt suit le cadre DOX : `AGENTS.md` à la racine, et un `AGENTS.md` par
sous-arbre, qui font contrat pour leur dossier. **Avant toute modification**,
lire la chaîne des `AGENTS.md` de la racine jusqu'au fichier visé, et les mettre
à jour après (`AGENTS.md`, sections « Read Before Editing » et « Update After
Editing »). Ce fichier-ci ne les recopie pas : il n'ajoute que ce qui est propre
au homelab.

## Le clone de vm106 EST la production

- Le service `space-agent` (unité versionnée dans homelab-os :
  `agentic-os/space-agent.service`) lance `node space.js supervise` avec pour
  répertoire de travail **`/opt/vm106/space-agent-src`**. Ce qui est servi est
  l'arbre de travail de ce clone, y compris ce qui n'est pas commité.
- Une modification non commitée dans ce clone est donc en production **et**
  à la merci d'un re-clonage : le playbook vm106 de homelab-os efface et
  re-clone le dossier s'il le juge cassé. Tout changement passe par une
  branche et une PR ; le clone ne fait que suivre `main`.
- Écoute : `0.0.0.0:3010`. Secrets par `/run/secrets/space-agent.env`
  (Vault). Aucune valeur dans ce dépôt.
- `supervisor/` contient les copies de publication que le superviseur crée à
  l'exécution : jamais du source.

## Règles

- Méthode : `Guidelines/DEV_WORKFLOW.md`. Branche, PR sur Gitea
  (`guibz/space-agent`), approbation de Stéphane. Après merge : mettre le clone
  de vm106 à jour et redémarrer `space-agent` ; mesure R2 sur
  `agent.homelab`.
- Les changements propres au homelab restent petits et localisés, pour que la
  synchronisation avec l'amont reste possible.
- Tests : `tests/` (fichiers `*_test.mjs`, banc de composants, évaluations de
  modèles). Pas de script `npm test` dans `package.json` : lancer le test visé
  par `node`.

## Défaut connu, à corriger (sécurité)

L'unité du service le dit elle-même : Space Agent écoute sur toutes les
interfaces, avec un terminal local non isolé, donc un accès complet à l'hôte, et
il est exposé par Traefik et Tailscale. Le durcissement prévu (terminal en
conteneur, règle UFW restrictive) n'est pas fait.
