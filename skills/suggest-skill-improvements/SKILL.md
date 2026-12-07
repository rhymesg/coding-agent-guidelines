---
name: suggest-skill-improvements
description: "Suggests at most one improvement of the agent's skills or instructions from what the user corrected or added during a task. Use during work when a task the user gave is done: it is marked done, the agent answers the user's status question with done, or the user accepts the agent's report that it is done."
---

# Suggest Skill Improvements

## Rules

- Use the skill-writing guidelines of each enabled plugin for the change and its placement.

## Workflow

1. Collect the user's corrections and further edits to the agent's work during the task, and the reusable scripts or artifacts that work through a skill produced.
2. Find one principle behind them together, not one per edit, or a script or artifact worth keeping in a skill. Otherwise stop.
3. Check the change against the skills and instructions the agent loads for the problems listed in the [review-skill-consistency](../review-skill-consistency/SKILL.md) skill.
4. Suggest at most one change per task: the file, the exact sentence to change, delete, or add, and the corrections behind it. When nothing qualifies, say nothing, not even that there is none.
5. When the user approves, make the change in its source repository.
