---
name: prime-backend
description: Primes the agent with focused understanding of the backend portion of the codebase — API routes, services, data models, and database layer — without loading unrelated frontend code. Use at the start of a session when the work is scoped to API endpoints, business logic, or data access. Charge optionnellement le contexte de la tâche depuis une carte kanban Hermes ou une note Obsidian.
argument-hint: "[kanban-card-id] [obsidian-note-path]"
---

# Prime Backend: Load Backend Context

## Objective

Build targeted understanding of the backend codebase by analyzing its structure, routes, services, and data layer. Loading only backend context keeps the context window light on complex full-stack codebases. If external task references are provided, load them first so the analysis is anchored to the actual work.

> **Scope discipline:** Limit all file reads to the backend root and its dependencies. Do NOT load the entire codebase — on large repos this exhausts the context window before any useful work is done.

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

### Backend Overview
- Framework and major libraries (FastAPI, Django, Express, NestJS, etc.)
- Language and runtime version
- Database and ORM (PostgreSQL + SQLAlchemy, MongoDB + Mongoose, etc.)

### Directory Map
- Backend root and key sub-directories with one-line purpose each

### Architecture Patterns
- How routes, services, and data access are layered
- Dependency injection or middleware patterns observed
- Error handling approach

### Conventions
- Naming conventions, module organization
- Migration tooling and current migration state
- Testing framework and conventions observed

### Current State
- Active branch, recent backend changes
- Any pending migrations or schema changes
- Any immediate concerns (missing validation, unhandled errors, etc.)

**Make this summary easy to scan - use bullet points and clear headers.**
