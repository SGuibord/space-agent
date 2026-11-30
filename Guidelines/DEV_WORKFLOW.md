# DEV_WORKFLOW.md — comment on développe ici

> **À adapter à ce projet.** Ce document arrive avec la couche et décrit la
> méthode ; ce qui suit doit dire comment ELLE s'applique ICI. Les endroits qui
> demandent une réponse propre au projet sont signalés par **`< >`**.
>
> Une fois adapté, ce fichier n'a plus aucun lien avec son origine : il
> appartient à ce dépôt et évolue avec lui.

## 1. La boucle

```
demande → create-prd → spec → [une tranche par carte]

  par tranche :  prime → plan-feature → execute → validate R0/R1
                    ↑                                  │
                    └──────────── rouge ───────────────┘

  code-review → code-review-fix → commit → PR → review-pr

               PORTE : le merge → validate R2 → execution-report

  un incident, à tout moment → rca → implement-fix
```

**Une seule porte : le merge.** Rien n'attend d'approbation entre le plan et le
code — le contrôle s'exerce sur la PR, où l'on voit le diff plutôt qu'une
intention.

**`validate` rouge renvoie à `plan-feature`, jamais à `execute`.** `execute`
implémente un plan ; il n'invente pas de correctif. L'y renvoyer boucle sans
fin.

| Compétence | Ce qu'elle fait |
|---|---|
| `demande` | recueille une source et appelle `create-prd`. N'écrit aucun document |
| `create-prd` | formalise le besoin. Sans critères vérifiables, la chaîne entière est bancale |
| `spec` | découpe en tranches livrables seules, avec leurs dépendances |
| `prime` | charge le contexte réel — le code, l'état, ce qui manque |
| `plan-feature` | écrit le plan d'UNE tranche, avec son hypothèse porteuse et sa preuve |
| `execute` | implémente strictement ce plan. Tout écart y revient |
| `validate` | les portes, ci-dessous |
| `code-review` → `code-review-fix` | avant le commit |
| `review-pr` | sur la PR, avant le merge |
| `execution-report` → `system-review` | après, pour corriger la méthode elle-même |
| `rca` → `implement-fix` | un incident devient une règle et un garde-fou |

## 1 bis. Les mêmes étapes, vues autrement

> **À adapter avec le reste.** Ces schémas sont en texte — Mermaid et ASCII —
> précisément pour qu'un projet puisse les modifier. Un schéma qui montre une
> étape que ce projet n'a pas, ou qui tait une étape qu'il a en plus, induit en
> erreur avec l'autorité du dessin. Le corriger fait partie de l'adoption.

### La chaîne, de la demande à la vérification

```mermaid
flowchart TD
    D[demande] --> P[create-prd]
    P --> Q{la PRD porte-t-elle<br/>assez d'information ?}
    Q -- non --> P
    Q -- oui --> S[spec]
    S --> T[une tranche par carte]

    T --> PR[prime]
    PR --> PF[plan-feature]
    PF --> EX[execute]
    EX --> V0[validate R0 / R1]
    V0 -- rouge --> PF
    V0 -- vert --> CR[code-review]
    CR --> CF[code-review-fix]
    CF --> C[commit]
    C --> PRQ[pull request]
    PRQ --> RV[review-pr]
    RV --> M{{PORTE : le merge}}
    M --> V2[validate R2]
    V2 --> ER[execution-report]
    ER --> SR[system-review]

    I[un incident] --> RCA[rca]
    RCA --> IF[implement-fix]
    IF --> PR
```

**Une seule losange de décision, une seule porte.** Le losange est une
clarification — la PRD revient à `create-prd` tant qu'elle ne porte pas de quoi
découper. La porte, elle, est le merge, et il n'y en a pas d'autre.

### Où chaque porte se place

```
        écrit                    vérifié                  livré
          │                         │                       │
  plan-feature ──▶ execute ──▶ R0 ──▶ R1 ──▶ PR ──▶ merge ──▶ R2
          ▲                     │      │                      │
          └──── rouge ──────────┴──────┘                      │
                                                              ▼
                                                    execution-report
```

**R0 et R1 se mesurent avant la PR. R2 se mesure après le merge** — c'est ce
qui la rend différente des deux autres : elle ne peut pas être verte avant que
le changement soit livré.

## 2. Les trois portes

| Porte | Question | Ici, concrètement |
|---|---|---|
| **R0** | la syntaxe et les types tiennent-ils ? | **`< la commande >`** |
| **R1** | les garde-fous du projet passent-ils ? | **`< tests, lint, build >`** |
| **R2** | **le changement fonctionne-t-il vraiment ?** | **`< l'observation qui le prouve >`** |

**R2 n'est pas facultative, et ce n'est pas « les tests passent ».** Des tests
verts disent que le code fait ce qu'on a écrit dans les tests. R2 demande autre
chose : la fonctionnalité existe-t-elle, là où quelqu'un l'utilisera.

Selon la nature du projet, R2 se mesure sur une route qui répond, un élément qui
apparaît, un fichier produit, un nombre mesuré. `.claude/skills/validate/` en
tient la définition exacte pour ce dépôt.

**Un merge n'est pas une vérification.** Une CI verte non plus.

## 3. Le plan est un fichier

`plan-feature` écrit dans **`< où les plans vivent — .claude/plans/ par défaut >`**.

Ce n'est pas une formalité. Un plan qui n'existe que dans une conversation ne
survit pas à une compaction de contexte, `execute` n'a rien à recevoir, et
`execution-report` n'a rien à comparer.

Deux sections que le plan doit porter, et qui manquent partout ailleurs :

- **l'hypothèse porteuse** — ce qui, si c'était faux, rendrait le plan
  entièrement inutile. Presque toujours implicite ;
- **la preuve**, formulée **avant** d'implémenter. Écrite après coup, elle se
  choisit pour confirmer ce qu'on espérait.

## 4. Conventions

| | |
|---|---|
| Branches | **`< la convention de ce projet >`** — jamais de commit direct sur le tronc |
| Commits | Conventional Commits, `type(scope): description` |
| PR | **`< qui relit, qui merge >`** |
| Secrets | jamais dans le dépôt. **`< où ils vivent >`** |

## 5. Après un incident — `rca`

Un incident diagnostiqué et non refermé revient. `rca` le transforme en trois
choses : une **règle** écrite, un **garde-fou** qui l'applique sans qu'on y
pense, et un **balayage** du dépôt pour trouver les autres occurrences.

Le garde-fou compte plus que la règle. Une règle qui dépend de la vigilance
humaine est la plus faible des protections — elle vaut mieux que rien, et il
faut le dire quand c'est tout ce qui est possible.

## 6. Ce que ce document ne dit pas

Il décrit la **méthode**. Ce qui est propre à ce projet vit ailleurs, et chaque
ligne ci-dessous nomme son domicile — jamais une copie :

| | |
|---|---|
| Ce que ce projet est réellement | `CLAUDE.md` |
| Comment le faire tourner | `.claude/skills/init-project/` |
| Ce qui vaut « vérifié » | `.claude/skills/validate/` |
| Les principes de codage | `Guidelines/AI_GUIDELINES.md` |
| Le contexte chargé à la demande | `.claude/context/` |
