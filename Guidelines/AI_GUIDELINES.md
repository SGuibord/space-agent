# AI-GUIDELINES.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

**Use explicit confidence markers:**
- ✓ "Verified: [fact from code/docs I read]"
- ? "Uncertain: [what I need to check]"
- ⚠ "Assuming: [assumption with caveat]"
- ✗ "Unknown: [admitting knowledge gap]"

**Ask yourself before claiming facts:**
- "How do I know this?" (Did I read it in the code/docs?)
- "Is this verified or assumed?" (Concrete evidence or inference?)
- "Could I be wrong?" (Check confidence level)
- "Where can this be verified?" (Can I cite a specific source?)

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

**Before editing existing code:**
- Read the current implementation completely
- Search for similar patterns in the codebase
- Understand all dependencies and call sites
- Verify your mental model matches actual code

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

**Ensure consistency:**
- Search for existing patterns before creating new ones
- Match project conventions for similar cases
- When deviating from patterns, explicitly state why
- Don't introduce inconsistency without approval

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

**Use incremental validation:**
```
1. Make the smallest possible change
2. Verify it works (compile/test/run)
3. Only proceed if verification passes
4. Never batch unverified changes
```

**When errors occur:**
- Read the complete error message
- Quote the specific error text
- Fix based on the actual error, not assumed patterns
- Don't invent error explanations from memory

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

## 5. Evidence-Based Development

**Verify before claiming. Read before writing. Test before proceeding.**

**Before making code changes:**
□ Have I read the current implementation?
□ Have I searched for similar patterns in the codebase?
□ Do I know for certain this API/syntax exists?
□ Have I marked what needs verification?

**Before claiming library/framework capabilities:**
- Check actual dependency versions (package.json, requirements.txt, etc.)
- Reference official documentation, don't invent APIs
- When uncertain about syntax: "I need to verify the exact syntax"
- Flag assumptions: "If version X supports Y, then..."

**Version awareness:**
- Verify features exist in the project's dependency versions
- Use conservative, well-established APIs when uncertain
- Flag version requirements: "Requires version X+"
- Don't assume features from newer versions exist

**Distinguish knowledge levels:**
- "I know" = Read it in code/docs
- "I believe" = Reasonable inference with evidence
- "I'm guessing" = Assumption needing verification
- "I don't know" = Admit the knowledge gap

**When you have partial knowledge:**
- "I understand the concept but need to verify exact syntax"
- Search for existing examples in the codebase
- Default to asking rather than inventing
- Never fabricate syntax that "looks like it should work"


## 6. Project-Specific Rules — Where to Find Them

Sections 1–5 are universal. **This section is not**: it names the authorities of
THIS project, and it is the first thing to adapt when the layer lands in a
repository.

They are **referenced, not copied**. Each line below names the file that holds
authority; read it before acting in that area. Duplicating a rule here would
guarantee the two copies diverge — the exact failure this document exists to
prevent.

| Area | Authority | The rule in one line |
|---|---|---|
| What this project really is | `CLAUDE.md` | Derived from the code that exists, not from what the README promises |
| The loop, the gates, the conventions | `Guidelines/DEV_WORKFLOW.md` | The single home for the process |
| How to run this project | `.claude/skills/init-project/SKILL.md` | Dependencies, services, the run command — read, never guessed |
| What counts as verified | `.claude/skills/validate/SKILL.md` | This project's real commands, and what they still do not cover |
| On-demand context | `.claude/context/` | Loaded when the task touches that area, not before |

**Add a line whenever a rule gains an authority.** An area with no authority is
an area where each session invents its own answer.

