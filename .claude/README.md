# La couche IA de ce projet

Installée par `make new-project`. Elle vient de **ce gabarit**, jamais d'ailleurs.

**22 compétences · 3 sous-agents · 4 références.**

## Ce qu'elle contient

| Groupe | Compétences |
|---|---|
| **La boucle** | `prime` · `plan-feature` · `execute` · `validate` |
| **Cadrage** | `create-prd` · `spec` · `create-rules` · `init-project` |
| **Amorçage ciblé** | `prime-backend` · `prime-frontend` |
| **Qualité** | `code-review` · `code-review-fix` · `commit` |
| **Diagnostic** | `rca` · `implement-fix` · `ast-grep` |
| **Réflexion** | `execution-report` · `system-review` |
| **Parallélisme** | `new-worktrees` · `merge-worktrees` |
| **Bout en bout** | `end-to-end-feature` · `agent-browser` |

Sous-agents : `code-reviewer` · `research-agent` · `system-reviewer`.

Références : patterns d'architecture, bonnes pratiques backend et frontend,
architecture en tranches verticales.

## Les conventions de ce homelab

| | |
|---|---|
| Dépôt | **Gitea** (`192.168.2.109:3000`) — jamais GitHub |
| CI/CD | **Woodpecker** |
| Suivi de tâches | **kanban Hermes** |
| Documentation | **Obsidian** (vm109) et le dépôt |
| PR | `tea pr create`, ou `homelab-api` |
| Secrets | **Vault** uniquement, jamais dans le dépôt |
| Hébergement | **local** — tout tourne sur la flotte Proxmox |

## Les trois portes de qualité

| Porte | Question |
|---|---|
| **R0** | la syntaxe et les schémas tiennent-ils ? |
| **R1** | tests, types, lint, build passent-ils ? |
| **R2** | **le changement est-il réellement en production ?** |

R2 n'est pas facultative. Un merge n'est pas un déploiement, une CI verte non
plus. Formuler la preuve **avant** d'implémenter : la commande exacte et son
résultat attendu. Formulée après coup, une preuve se choisit pour confirmer ce
qu'on espère.

## Règles de gouvernance

- **Un agent ne modifie pas seul les règles qui le gouvernent.** En mode
  autonome, une règle produite par `rca` part en demande d'approbation.
- **Jamais de couche parallèle.** `.claude/` est chargé automatiquement ; créer
  un `.ai-layer/` ou équivalent produit deux couches qui divergeront.
- **Un document a exactement un domicile.** On référence, on ne recopie pas.

## Cette couche n'est pas celle de homelab-os

Cette couche est celle **de ce projet**. Elle a été copiée une fois depuis un
gabarit générique, puis adaptée à ce dépôt — ses commandes, ses chemins, ce
qu'il n'a pas. Elle évolue désormais avec lui, et rien ne la resynchronise.

Une couche d'infrastructure existe ailleurs, pour travailler sur des playbooks
et des machines. Ce ne sont pas les mêmes métiers : là-bas `validate` applique
un playbook, ici il lance une chaîne de build. **Ne jamais copier l'une dans
l'autre.**

## Spécialiser cette couche

`create-rules` dérive `CLAUDE.md` et les modules de contexte **du code réel du
projet**, chaque règle citée `fichier:ligne`. Sur un projet encore vide, elle
écrit le minimum vérifiable et se relance après les premières livraisons.

Retirer ensuite ce qui ne s'applique pas : `prime-frontend` n'a pas de sens sans
frontend.

## Procédures de référence

| | |
|---|---|
| Ce que ce projet est réellement | `CLAUDE.md`, à la racine |
| La boucle, les portes, les conventions | `Guidelines/DEV_WORKFLOW.md` |
| Les principes de codage | `Guidelines/AI_GUIDELINES.md` |
| Comment faire tourner le projet | `.claude/skills/init-project/` |
| Ce qui vaut « vérifié » ici | `.claude/skills/validate/` |
| Le contexte chargé à la demande | `.claude/context/` |
