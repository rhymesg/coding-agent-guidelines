---
name: guidelines-skill-writing
description: "Keeps skills and agent instructions short and consistent. Use when creating or editing a skill or an agent instruction file."
---

# Skill Writing Guidelines

- Put a rule in the shared plugin or repository whose scope it serves. Keep a person's preferences for interacting with the agent and running their own work in their personal skills or instruction files.
- Put a rule in AGENTS.md when most tasks need it and it fits in a few lines; otherwise put it in a skill. Put it in the section whose heading names its topic.
- Start the description with a short sentence on what the skill helps achieve, then a sentence starting "Use when" that states the trigger.
- Start the body directly with rules or workflow: rules as one-clause bullets, workflows as numbered top-level steps with expected results.
- Include only the intent or goal, top-level instructions, rules, and information the agent would not know. Omit detailed commands and sub-steps.
- Keep only sentences that change what the agent does.
- Prefer changing or deleting an existing sentence over adding one.
- Turn a request about one output into a rule only as the principle behind it, without its values, layout, or wording. When no principle holds for other tasks, add nothing.
- When asked to add a rule to a skill or instruction, change only the sentences that rule needs; propose other edits separately.
- Apply another skill with "Use the [name](path/SKILL.md) skill for <purpose>." instead of repeating its guidance. Name a skill of another plugin as "the <name> skill of the <plugin> plugin", without a path.
