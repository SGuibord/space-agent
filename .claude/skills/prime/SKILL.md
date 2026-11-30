---
name: prime
description: Primes the agent with deep codebase understanding by analyzing structure, documentation, and key files. Use when starting work on a codebase, at the beginning of a session, after any context compaction, or when you need a fast orientation before planning or implementing. Charge optionnellement le contexte de la tâche depuis une carte kanban Hermes ou une note Obsidian.
argument-hint: "[kanban-card-id] [obsidian-note-path]"
---

# Prime: Load Project Context

## Objective

Build comprehensive understanding of the codebase by analyzing structure, documentation, and key files. If external task references are provided, load them first so the codebase analysis is anchored to the actual work.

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
## Search widely before concluding something does not exist

After a compaction, or at the start of a session, the risk is not ignorance —
it is **re-deriving** what was already established, or concluding that a
mechanism is missing because it is no longer in the window.

| Before writing "there is no…" | Have you |
|---|---|
| a helper, a utility, a pattern | searched the whole tree, not the one directory you opened |
| a config option, a flag, an env var | read the config schema and the code that consumes it |
| an endpoint, a migration, a job | grepped for the route and the handler, not just the docs |
| a behaviour at runtime | run it, rather than deduced it from the source |

If the search did not cover that, the honest phrasing is not "it does not
exist" but **"not found in <what you searched>"**. They are different claims,
and only the second one leaves the next reader free to look further.

## Output Report

Provide a concise summary covering:

### External Task Context (if loaded)
- carte kanban(s): key, title, one-line goal, acceptance criteria
- note Obsidian(s): title and what they specify

### Project Overview
- Purpose and type of application
- Primary technologies and frameworks
- Current version/state

### Architecture
- Overall structure and organization
- Key architectural patterns identified
- Important directories and their purposes

### Tech Stack
- Languages and versions
- Frameworks and major libraries
- Build tools and package managers
- Testing frameworks

### Core Principles
- Code style and conventions observed
- Documentation standards
- Testing approach

### Current State
- Active branch
- Recent changes or development focus
- Any immediate observations or concerns

**Make this summary easy to scan - use bullet points and clear headers.**
