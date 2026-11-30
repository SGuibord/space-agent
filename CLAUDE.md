# CLAUDE.md — `< nom du projet >`

> **CE FICHIER N'EST PAS ENCORE ÉCRIT.** Il arrive avec la couche et ne dit rien
> de ce projet. Le remplir est la première chose à faire après l'adoption :
> lancer `create-rules`, qui le dérive du **code réel** plutôt que des
> intentions.
>
> Tant que les `< >` sont là, ce fichier ment par omission — et il est chargé à
> chaque session.

`< Une phrase : ce que ce service ou cette application fait, et pour qui. >`

`< La pile : langage, version, framework, où ça tourne. >`

## Ce que ce dépôt contient réellement

`< La section qui compte le plus, et la seule que personne d'autre n'écrira. >`

`< Décrire ce qui EXISTE, pas ce que le README annonce. Si la moitié de ce qui
est promis n'est pas codée, le dire ici — sinon chaque session planifiera
« autour » de fonctions absentes, et découvrira le vide à l'implémentation. >`

`< Nommer les fichiers avec leur rôle : `chemin:ligne` est cliquable. >`

## Structure

| Chemin | Rôle |
|---|---|
| `< fichier >` | `< ce qu'il fait >` |

## Comment ça tourne

`< La commande, le port, les dépendances externes. Le détail complet vit dans
`.claude/skills/init-project/` — ne pas le recopier ici. >`

## Règles dures

`< Ce qu'on ne fait jamais dans ce dépôt. Chaque ligne doit être vérifiable et
avoir une conséquence nommée : une règle sans conséquence ne sera pas suivie. >`

- Aucune valeur de secret dans le dépôt.
- `< Les versions épinglées, et pourquoi les relever demande une vérification. >`
- `< Ce qui casse silencieusement si on l'ignore. >`

## Ce qui manque, et qu'il faut savoir avant de planifier

`< Les absences connues : pas de tests, pas de migrations, une dépendance non
configurée. Les taire ferait perdre une session à chaque nouvelle arrivée. >`

## La méthode

Elle vit dans ce dépôt, et nulle part ailleurs :

| | |
|---|---|
| La boucle, les portes, les conventions | `Guidelines/DEV_WORKFLOW.md` |
| Les principes de codage | `Guidelines/AI_GUIDELINES.md` |
| Ce qui vaut « vérifié » ici | `.claude/skills/validate/SKILL.md` |
| Le contexte chargé à la demande | `.claude/context/` |
