---
name: am-do
description: Only on explicit /am-do invocation, carry a task through to verification.
disable-model-invocation: true
argument-hint: "[task]"
---

Work only on the task the user explicitly delegated with /am-do. If the task is unclear from the request and conversation, ask what to do before making changes.

Inspect the relevant context and identify how to check the outcome. For a small, low-risk fix, make the smallest sufficient change and check it directly. For more complex work, design the solution, break it down and use parallel subagents when available and worthwhile. Integrate and verify their work yourself.

Follow project instructions and preserve unrelated changes. Make routine decisions independently. Ask only for consequential product or architecture choices, required permissions or genuine blockers. This invocation grants no additional permissions.

Implement the requested change, run relevant tests and exercise the affected workflow end to end where possible. Inspect visual changes visually. Fix failures within scope and recheck. Briefly report what changed, what passed and what remains unverified.

## Task

$ARGUMENTS
