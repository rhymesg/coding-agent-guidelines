---
name: create-workplan
description: "Sets up workplan documents for tasks spanning several sessions and starts the work. Use only when the user invokes it explicitly."
disable-model-invocation: true
---

# Create a Workplan

```mermaid
flowchart LR
    session[New session] --> agents[AGENTS.md]
    agents --> objective[objective.md]
    objective --> documents[plan.md / tasks.md]
    documents --> work[Work]
    work -.->|update| documents
```

## Location

- `workplans/<topic>/` at the workspace root, or the repository root for a standalone project. `<topic>` is lower-case kebab-case, the words the user uses for the task.
- Create both `workplans/<topic>/worktrees/` and `workplans/<topic>/artifacts/` when setting up the workplan.
- The folder is local and temporary. Keep it out of git:

  ```bash
  git check-ignore -q workplans || echo 'workplans/' >> "$(git rev-parse --git-path info/exclude)"
  ```

## Documents

| File | Content | Update when |
|---|---|---|
| `objective.md` | Goal, scope, constraints, approvals, workspace paths, guidelines, verification | The user changes the goal or adds guidance |
| `plan.md` | Approach, phases, parallel tracks with their test, stop condition, and verification, dependencies, key decisions and reasons | A planning decision changes |
| `tasks.md` | Concrete tasks in order, grouped by track with its session, links to the plan, status, and each task's `skip:` line, attempts, and findings | A task starts, finishes, or changes, or something relevant is learned |

Templates are in `templates/`. Keep their purpose statements and the `Goal`, `Verification`, `Approvals`, and `Guidelines` sections in `objective.md`; choose other sections and detail to fit the task.

## Objective

- `Goal`: the user's desired outcome, with its scope and constraints, and a time limit as a date and clock time. When the outcome is a changed repository, it is by default merge requests whose pipelines pass. The time limit is by default 24 hours after the user approves the objective and plan.
- `Verification`: the criteria, checks, and evidence that show the goal is achieved.
- `Guidelines`: the template defaults and guidance the user gives for this task. Do not copy rules that already apply from `CLAUDE.md`, `AGENTS.md`, or skills.

## Workflow

Use the [brainstorm](../brainstorm/SKILL.md) skill's results from the current context. When there are none, use that skill first. For an existing workplan, start with `objective.md`.

1. Create the workplan from the templates using the structure above, and draft `objective.md`.
2. Record agreed verification in `objective.md` and the approach, alternatives, and decision reasons in `plan.md`, checked as the brainstorm skill's workflow requires; revise until the user approves both. Then fill in the time limit.
   - Plan only work the Approvals section covers, as the template's Execution section describes.
3. Break the approved plan into `tasks.md`, linking plan sections and recording dependencies and status.
4. Start execution following `objective.md`.
