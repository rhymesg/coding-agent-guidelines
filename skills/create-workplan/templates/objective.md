# <Topic>

> **Status:** ongoing
>
> Goal and execution rules. Start here.

Keep Goal, Verification, Approvals, and Guidelines.

## Goal

- Describe the user's desired outcome, including relevant scope and constraints.
- State the time limit as a date and clock time, 24 hours after the user approves the objective and plan, unless the user sets another.

## Verification

- Describe how to verify that the user's goal is achieved: criteria, checks, and evidence.
- For work that implements or fixes something, a merge request whose pipeline passes is a default criterion, in addition to the checks above.

## Approvals

- Approved for this workplan:
  - commits and pushes;
  - merge requests and pull requests with their descriptions, and merges;
  - comments on merge requests, pull requests, work items, and issues;
  - closing work items and issues.

## Guidelines

- Update these defaults and existing guidance when the user gives new instructions.

### Start and Resume

- Check `Status` first: `ongoing`, `paused`, or `completed`. Unless `ongoing`, report it and wait for the user.
- Start execution after the user approves the initial objective and plan. The approval covers every phase: work until completion or the time limit without ending a turn between phases, within the approved goal, constraints, and approvals.
- On resuming past the time limit, set a new one 24 hours ahead, unless the user sets another.
- On resuming, read `objective.md`, `plan.md`, and `tasks.md` in order. Check them against actual files, results, and running work, and update them before continuing.

### Execution

- Keep the approved goal and completion criteria unchanged unless the user changes them. Adjust verification methods as needed.
- Repeat: check the clock against the time limit, do the next ready task, verify it on the real result, update `tasks.md`, and adjust `plan.md` and the remaining tasks to new findings.
- Do only work the Approvals section covers. Put a step that needs other approval, planned or found during the work, at the completion stage, and prepare it, such as a drafted change and its evidence.
- When blocked, investigate the cause, try meaningful alternatives, and continue independent work.

### Workspace

- Create or reuse Git checkouts from the intended base revisions at `worktrees/<repo>/` within this folder, using `<repo>-<purpose>` for additional checkouts.
- Record absolute workplan, worktree, and artifact paths, source repositories, task branches, and base revisions here. Use the recorded paths when starting or resuming.
- Store temporary results, analysis, and scratch files in `artifacts/`.
- Add other documents when needed and link them from `plan.md` or `tasks.md`.

### Delegation

- Delegate short independent tasks to subagents and run them in parallel when useful.
- Start a nested session for each track in `plan.md`, with its own worktree and `artifacts/<track>/`. Give it this objective, its track, and those paths.
- A nested session works only its track. It skips Delegation and Completion, pushes branches and opens merge requests without merging them, and writes its findings to its artifacts folder.
- Only the main session edits `objective.md`, `plan.md`, and `tasks.md`, and merges.
- Manage the nested sessions with the manage-sessions skill. When a track meets its stop condition, stop the tracks its result rules out, and remove their worktrees and branches without approval.
- Record each track's results in `tasks.md`.

### Completion

- End only when the goal's verification criteria are met, the time limit passes, or evidence shows no meaningful path forward within the approved constraints.
- Record the goal's verification evidence and limitations in `tasks.md`, then set `Status` to `completed`.
- When the time limit ends the work before the criteria are met, set `Status` to `paused` instead, and report what remains.
- After `completed`, delete, without approval, what can be regenerated: unpacked bags with a `.zstd` beside them, logs whose results `tasks.md` records, and build folders.
