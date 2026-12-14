---
name: worktree-rule
description: "Apply Git worktree ownership, commits, integration, and cleanup when coding or editing project files, or when coordinating multiple agents in a Git project."
---

# Worktree Rule

Keep each agent's project work in its own Git worktree. Commit intentional
changes, integrate them into the shared project checkout, and remove completed
agent worktrees before reporting completion.

## Ownership and scope

- Perform implementation and project-file edits in your own worktree, including
  documentation, configuration, and tests. Keep the shared main checkout for
  integration.
- When multiple agents participate, every agent must use its own worktree. This
  includes implementers, explorers, reviewers, and merger agents. A standalone
  read-only task does not require creating a worktree.
- Reuse your own suitable worktree throughout an assigned task. A question,
  interview round, skill invocation, or individual edit does not by itself
  require another worktree.
- If an applicable workflow requires a fresh agent and worktree per ticket,
  follow that requirement. This skill does not require spawning agents.
- Leave other agents' worktrees and explicitly retained worktrees intact. Edit
  another agent's work only after an explicit ownership transfer or through the
  agreed integration process.

## Before working

1. Identify the repository, shared main checkout, intended base commit, and
   final integration destination. Inspect Git status and registered worktrees.
2. Reuse a suitable worktree you own, or create a detached-HEAD worktree at the
   intended base. Keep its path and base commit available for integration and
   cleanup. Never reuse another agent's active worktree.
3. Create a branch only when the user or project coordinator explicitly
   authorizes it. Apply authorization already given in the session; a workflow
   skill requesting branches does not itself grant authorization. Detached
   HEAD is acceptable when no branch is authorized.
4. Tell delegated agents their ownership, base, integration destination, and
   cleanup responsibilities. Point them to this skill. Coordinate integration
   so agents do not mutate the shared checkout concurrently.

## Commit and integrate

- Commit every intentional project change before finishing. Use focused
  commits with messages describing the changes, and retain their hashes.
- Run the checks appropriate to the change and required by the project.
- Before integration, inspect the shared main checkout's current status and
  HEAD. Preserve other agents' uncommitted changes; integrate only when they
  can remain intact. Resolve conflicts with the affected owners.
- Merge completed commits into the shared main checkout. If a workflow uses
  an integration branch, integrate there first, then deliver its commits to
  the shared main checkout unless the user explicitly chooses another final
  destination.
- Verify that the delivered commit hashes are ancestors of the destination's
  HEAD, and verify the resulting changes. A commit existing only in a private
  worktree is not complete delivery.

## Cleanup and completion

Immediately after your commits are integrated and verified:

1. Confirm your worktree has no uncommitted changes and no process still using
   it. Preserve any remaining work instead of force-removing it.
2. Remove that exact owned worktree with `git worktree remove <worktree-path>`.
3. Run `git worktree prune` to remove obsolete registration metadata.
4. Remove your private worktree container if it is now empty. Leave shared
   containers and other agents' directories intact.

Each agent owns cleanup of every worktree it creates. A coordinator may finish
cleanup for a departed agent only after explicitly taking ownership and
confirming the worktree is inactive, clean, and integrated. Clean up read-only
agent worktrees when their assignments end; they have no commits to integrate.

Report the delivered commit hashes, integration destination, validation, and
cleanup result. If integration or cleanup is blocked, preserve the worktree
and report its exact path and the observed blocking condition. Do not claim
completion while required delivery or cleanup remains outstanding.

## Project adoption

Installing this skill makes it available for selection. To establish a durable
project convention, add the instruction in
[assets/AGENTS.md.snippet](assets/AGENTS.md.snippet) to the project's root
`AGENTS.md`, with the actual installed path. Keep the detailed policy here so
projects share one maintained rule.
