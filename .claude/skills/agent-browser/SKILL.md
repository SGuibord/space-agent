---
name: agent-browser
description: "Pilote un vrai navigateur pour valider une application web de bout en bout. Utiliser pour naviguer vers une URL, interagir avec l'interface, remplir des formulaires, cliquer, prendre des captures, vérifier l'état d'une page, ou dérouler un scénario E2E complet. C'est l'outil de validation navigateur de cette couche."
---

# agent-browser — validation E2E dans un vrai navigateur

Valider une fonctionnalité web **telle qu'un utilisateur la voit**, pas telle
que les tests unitaires la décrivent.

## L'outillage de ce homelab

Le navigateur est piloté par les outils MCP **`mcp__claude-in-chrome__*`**, déjà
disponibles — rien à installer, aucun binaire externe, aucun service tiers.

| Besoin | Outil |
|---|---|
| Ouvrir un onglet | `tabs_create_mcp` puis `navigate` |
| Voir la page | `computer` action `screenshot` |
| Trouver un élément | `find` — description en langage naturel |
| Lire le contenu | `get_page_text` ou `read_page` |
| Interagir | `computer` — `left_click`, `type`, `key`, `scroll` |
| Formulaires | `form_input` |
| Diagnostiquer | `read_console_messages`, `read_network_requests` |
| Enregistrer une séquence | `gif_creator` |

Charger ces outils en **un seul appel** `ToolSearch` avec la liste complète —
un appel par outil gaspille un aller-retour à chaque fois.

## Le flux

1. **Ouvrir un onglet neuf** — `tabs_create_mcp`, jamais réutiliser un onglet
   existant sans que l'utilisateur l'ait demandé.
2. **Naviguer** vers l'URL de l'application.
3. **Localiser** l'élément avec `find` plutôt que de deviner des coordonnées.
4. **Interagir**, puis **re-lire** la page : le DOM change après chaque action.
5. **Vérifier** l'état attendu — texte présent, URL atteinte, absence d'erreur
   console.
6. **Fermer l'onglet** quand la validation est finie.

## Ce que l'application est censée servir

Les services de ce homelab sont **hébergés localement**, derrière Traefik sur
vm108. Une application de projet s'expose typiquement en `https://<projet>.homelab`.

Tester l'URL réelle, pas `localhost` : le comportement derrière le reverse proxy
diffère — en-têtes, TLS, CORS. Une validation sur `localhost` ne prouve rien de
ce que verra un utilisateur.

## Pièges

**Ne jamais déclencher de boîte de dialogue native** — `alert`, `confirm`,
`prompt`. Elles bloquent tous les événements suivants et rendent l'onglet
inutilisable. Éviter les boutons qui en ouvrent ; si c'est inévitable, prévenir
avant.

**Ne pas boucler.** Si une action échoue deux ou trois fois, s'arrêter et
expliquer ce qui a été tenté. Réessayer la même chose ne produit pas un
résultat différent.

**Une capture n'est pas une preuve.** Vérifier le texte ou l'état du DOM ; une
image peut montrer un rendu partiel ou un état intermédiaire.

## Rapport

```
SCÉNARIO     ce qui a été validé, en une ligne
URL          l'adresse réelle testée
ÉTAPES       les actions, dans l'ordre
RÉSULTAT     ✅ / ❌ par assertion, avec ce qui a été observé
CONSOLE      erreurs relevées, ou : aucune
```

## Après

Une validation E2E réussie **contribue à la porte R2** — elle prouve que le
changement se comporte correctement en production. La consigner comme telle.
