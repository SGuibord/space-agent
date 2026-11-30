# `.claude/context/` — le contexte chargé à la demande

Ce répertoire porte ce qui est **trop long pour `CLAUDE.md` et trop précis pour
être chargé à chaque session**. Un fichier par domaine, lu seulement quand la
tâche y touche.

`CLAUDE.md` est chargé **toujours**. Tout ce qu'on y met coûte à chaque session,
y compris à celles qui n'en ont rien à faire. Ce répertoire existe pour ne pas
avoir à choisir entre « le dire » et « ne pas alourdir ».

## Ce qui va ici

| | Exemple |
|---|---|
| Un schéma de données, avec ses contraintes | `donnees.md` |
| Les conventions d'une couche précise | `api.md`, `interface.md` |
| Un mécanisme dont la logique se redécouvre à chaque fois | `authentification.md` |
| Les pièges d'une dépendance externe | `<le-service>.md` |

## Ce qui ne va PAS ici

- **Ce que `CLAUDE.md` dit déjà.** Une règle à deux endroits diverge.
- **Un récit.** Ce qui s'est passé appartient à git ; ce répertoire dit ce qu'il
  FAUT faire.
- **Un plan.** Les plans vivent là où `plan-feature` les écrit.
- **Un secret.** Jamais, sous aucune forme.

## Comment un fichier arrive ici

`create-rules` en dérive une première série depuis le code réel. Ensuite, un
fichier s'ajoute quand une même explication a dû être redonnée deux fois : c'est
le signe qu'elle n'est écrite nulle part.

Chaque fichier commence par **quand le charger** :

```markdown
# <Domaine>

> À charger quand la tâche touche <quoi>.
```

Sans cette ligne, personne ne sait s'il doit l'ouvrir, et le répertoire devient
un dossier qu'on ignore.

## L'état de ce projet

**Ce répertoire est vide.** C'est normal sur un projet qui vient d'adopter la
couche — et ça cesse de l'être dès que la première explication se répète.
