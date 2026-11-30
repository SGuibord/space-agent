---
name: prime-frontend
description: Primes the agent with focused understanding of the frontend portion of the codebase — components, routing, state management, and styling — without loading unrelated backend code. Use at the start of a session when the work is scoped to UI or client-side features. Charge optionnellement le contexte de la tâche depuis une carte kanban Hermes ou une note Obsidian.
argument-hint: "[kanban-card-id] [obsidian-note-path]"
---

# Prime Frontend: Load Frontend Context

## Objective

Build targeted understanding of the frontend codebase by analyzing its structure, components, and conventions. Loading only frontend context keeps the context window light on complex full-stack codebases. If external task references are provided, load them first so the analysis is anchored to the actual work.

> **Scope discipline:** Limit all file reads to the frontend root and its dependencies. Do NOT load the entire codebase — on large repos this exhausts the context window before any useful work is done.

## Process


### Step 0: Load External Context

**Run this step BEFORE the codebase analysis.** Optional arguments:
`[kanban-card-id] [obsidian-note-path]`
**Si un identifiant de carte kanban est fourni :**

```bash
ssh guibz@192.168.2.104 'sudo docker exec -u 10000 hermes hermes kanban --board <board> show <id>'
```

`hermes kanban context <id>` donne le contexte déjà attaché à la carte.
Retenir le périmètre, les critères d'acceptation et les dépendances déclarées.
**Si les critères d'acceptation manquent, le dire** — un plan sans critère de
succès ne peut pas être validé.

**Si un chemin de note Obsidian est fourni :**

Lire la note via l'outil MCP `obsidian_search` / `obsidian_list`, ou
directement dans le vault sur vm109
(`/opt/vm109/obsidian-vault-data/`). Traiter son contenu comme contexte de
support : spécifications, décisions d'architecture, exigences.

**Si aucun argument n'est fourni :** sauter entièrement cette étape et passer au
Step 1.

Résumer brièvement le contexte externe chargé avant de continuer — il cadre tout
ce qui suit.
## Output Report

Provide a concise summary covering:

### External Task Context (if loaded)
- carte kanban(s): key, title, one-line goal, acceptance criteria
- note Obsidian(s): title and what they specify

### Frontend Overview
- Framework and major libraries (React, Vue, Next.js, Tailwind, etc.)
- Component patterns observed (atomic design, feature folders, etc.)
- State management approach

### Directory Map
- Frontend root and key sub-directories with one-line purpose each

### Conventions
- Naming conventions, file co-location rules
- Styling approach
- Testing framework and conventions observed

### Current State
- Active branch, recent frontend changes
- Any immediate concerns (missing types, deprecated patterns, etc.)

**Make this summary easy to scan - use bullet points and clear headers.**
