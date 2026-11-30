---
name: spec
description: Découpe un document de spécification en cartes kanban Hermes du projet, chacune avec ses critères d'acceptation. Utiliser après create-prd et avant prime. Ne code rien.
argument-hint: "[chemin du document de spécification] [--board <slug>]"
---

# Spec — découper en cartes exécutables

Transforme un document de spécification en cartes kanban Hermes. **Ne code
rien.**

## Entrée

Un document produit par `create-prd`, ou tout document décrivant un besoin avec
son périmètre et ses critères.

**Si le document n'a pas de critères d'acceptation, s'arrêter et le dire.** Des
cartes sans critères produiront des plans sans critère de succès, donc des
validations impossibles. Le défaut se propage jusqu'au bout de la chaîne.

## Ce qu'est une bonne carte

| | |
|---|---|
| **Une seule intention** | si le titre contient « et », c'est deux cartes |
| **Livrable seule** | elle apporte quelque chose même si les suivantes n'arrivent jamais |
| **Critères vérifiables** | pas « ça marche », mais ce qu'on mesure et le résultat attendu |
| **Périmètre nommé** | quelle VM, quel régime, quelle approbation |

Une carte qui ne tient pas dans une session de travail est trop grosse. La
découper à nouveau plutôt que d'espérer.

## Le découpage

Découper par **livrable**, jamais par couche technique. « Le backend » puis
« le frontend » produit deux cartes dont aucune n'est utile seule.

Ordonner de sorte que chaque carte soit utile même si on s'arrête là. C'est le
même principe qui a bien servi les plans de ce dépôt : *chaque étape apporte
quelque chose seule, on décide de continuer après*.

Nommer les **dépendances réelles**, et seulement elles. Une dépendance déclarée
sans nécessité bloque inutilement le dispatcher.

## Créer les cartes

```bash
ssh guibz@192.168.2.104 'sudo docker exec -u 10000 hermes hermes kanban --board <slug> create \
  --title "<titre>" --description "<corps>"'
```

Le kanban Hermes possède aussi `decompose`, qui découpe une carte existante.
L'évaluer avant de découper à la main : il connaît déjà le format des cartes.

**Toujours scoper avec `--board`.** Sans lui, une commande mutative touche le
board `default` implicitement — incident constaté le 2026-07-22, reverti
immédiatement.

## Corps d'une carte

```
<ce qui doit être vrai après>

Périmètre : vm1XX · régime A/B/C · approbation humaine : oui/non

Critères d'acceptation
- [ ] <vérifiable>
- [ ] <vérifiable>

Preuve en production
<la commande qui le prouvera, et le résultat attendu>

Source : <chemin du document de spécification>
```

La section **Preuve en production** est ce que `plan-feature` reprendra dans sa
`PREUVE R2`. La formuler ici, au calme, plutôt qu'au moment d'implémenter.

## Après le découpage

Rendre compte : combien de cartes, dans quel ordre, quelles dépendances, et ce
qui du document **n'a pas été découpé** — parce que hors périmètre, ou parce
qu'il reste à trancher.

Ne pas enchaîner sur `prime`. Le découpage se relit avant qu'on travaille
dessus : c'est le moment le moins cher pour corriger une erreur de périmètre.
