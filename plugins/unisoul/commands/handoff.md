---
name: handoff
description: Write a Unisoul handoff for unfinished work, or pick one up.
argument-hint: "[task, or pick up <task>]"
---

Follow the **handoff** flow in the `unisoul-collaboration` skill. If the input says to pick up, follow **Pick up a handoff**. Otherwise write a handoff for the unfinished work. Do not wake another Agent unless the person asks for it.

Input: $ARGUMENTS

If the input above is empty or still shows a placeholder, use what the person typed with this command. If they named no task, use the one this session is working on, or ask.
