---
name: serial-policy-optimize
description: "Optimize a policy toward a user-agreed goal through workspace and runtime investigation, probability-ranked proposals, and serial measured experiments. Use for an iterative search that learns from each result until the goal is verified or a user-set wall-clock limit expires; the default limit is four hours."
---

# Serial Policy Optimize

Run this pipeline when invoked: set the wall-clock limit, obtain the user's
agreement on the goal, investigate the system, propose K solutions, rank their
likelihood, explore the strongest proposal, measure its effect, summarize what
was learned, and repeat until the goal is verified or the deadline is reached.

A **policy** is the decision rule, algorithm, configuration, or working procedure
being optimized. The goal can concern quality, reliability, resource use, cost,
performance, or another measurable outcome. Choose investigations and experiments
for the actual goal; service acceleration is only one possible application.

## Run controls: set the time limit first

Use the user's requested duration as `time_limit`; otherwise default to **4 hours
of wall-clock time**. Accept positive durations such as `90 minutes` or `6 hours`;
clarify an ambiguous or invalid value with the user. Read the actual clock at invocation and
record `started_at`, `time_limit`, and `deadline = started_at + time_limit` before
starting goal clarification. Display the duration and exact deadline, including
the time zone, alongside the proposed goal.

Wall-clock time includes goal clarification, investigation, experiments, tool
waits, user-response waits, and final confirmation. Persist the timing state with
the experiment record; resuming the same run after a handoff or context compaction
uses the original deadline. Change it only when the user explicitly changes the
limit; interpret a revised total duration relative to the original start unless
the user specifies an extension or a new run. Apply the termination gate in
step 7 throughout every step, including while awaiting goal agreement.

## 1. Clarify the goal with the user

Begin by checking the intended outcome with the user. Extract what their request
already establishes, restate the goal, and ask focused questions about unresolved
choices. Present the resulting goal contract and current time limit, then ask
whether the user agrees. Wait for an explicit affirmative response before
proceeding to step 2, even when the initial request already supplies a complete
goal. If the user corrects or rejects the contract, revise it and ask again;
repeat until they agree or the deadline is reached. Silence, a preselected
answer, or elapsed time does not count as agreement. Record the accepted
contract and the user's agreement. Agreement on the same unchanged contract
remains valid when resuming that run; material goal changes require agreement
again without silently resetting the clock.

Record a goal contract covering:

- The policy and system in scope, and the outcome the user wants.
- The primary metric, its direction, and a concrete success threshold or
  acceptance procedure. Resolve priorities when there are multiple objectives.
- Representative inputs, workload, operating conditions, and how to measure them.
- Guardrails: behavior, quality, correctness, resource limits, or other properties
  that must remain acceptable, including permitted tradeoffs.
- The authorized changes and experiments, the run's wall-clock limit and
  deadline, any compute budget supplied by the user, and stopping conditions.

Separate goal questions from project questions. For project facts, first inspect
workspace instructions, documentation, source, configuration, tests, logs, and
available runtime evidence. Ask the user only when these sources cannot resolve
an uncertainty that affects the next decision. Say what was checked and what
remains unknown. While awaiting agreement, do only the independent workspace
reading needed to clarify the contract. Begin the optimization loop after the
user agrees and while time remains.

**Complete when:** the contract makes success checkable, material user choices
are resolved, the user explicitly agrees, and time remains before the deadline.

## 2. Investigate and establish a baseline

Read workspace instructions and required domain documents. Trace the relevant
execution or decision path from inputs to the outcome. Inspect how it actually
runs: entrypoints, configuration, dependencies, hardware, process or container
boundaries, resource allocation, and competing work where relevant. Verify live
conditions instead of assuming documentation describes the current runtime.

Collect goal-relevant observations using existing evaluations, logs, traces,
profiles, or small probes. Identify the limiting mechanisms and uncertainties.
Distinguish observed facts, inferred explanations, and untested hypotheses; link
each important claim to its source or measurement.

Establish a reproducible baseline for the primary metric and guardrails. Record
the policy version, commands, inputs, environment, raw results, and relevant
variation. Reuse trustworthy existing measurements when their configuration and
conditions match. When measurement is missing or unreliable, make obtaining it
the next experiment before treating an optimization as demonstrated.

Create one durable experiment record in a location consistent with workspace
conventions. Keep the original baseline fixed and identify the **incumbent**:
the best policy verified so far that satisfies the guardrails. Initially this is
the baseline, if valid; otherwise record its violations and prioritize a feasible
policy. An infeasible incumbent cannot qualify as success.

If the baseline already meets the goal contract, proceed to final confirmation
in step 7 before considering further changes.

**Complete when:** the relevant path and environment are understood well enough
to form testable proposals, and comparisons have a defined baseline and method.

## 3. Propose K solutions and score their likelihood

Use the user's K when specified; otherwise start with K = 3. In each round
produce K distinct, concrete proposals grounded in the current evidence. If
fewer are defensible, state why and identify what evidence would expand the
search instead of padding the list. A targeted information-gathering probe can
be a proposal when uncertainty is the immediate obstacle.

For each proposal record:

| Field | Required content |
| --- | --- |
| ID and intervention | The policy change or probe and where it applies. |
| Mechanism and evidence | Why it could affect the goal; supporting observations and unresolved assumptions. |
| Predicted effect | Expected direction and plausible magnitude on the primary metric and guardrails. |
| Probability | Estimated likelihood of meaningful improvement toward the goal while satisfying guardrails in the planned experiment. |
| Cost and feasibility | Effort, runtime, resources, dependencies, and authorization needs. |
| Experiment | A falsifiable prediction, comparison method, pass/fail criteria, and rollback or discard method. |

Define meaningful improvement using the goal contract and baseline variation.
Give probability as a coarse estimate or range with its rationale and evidence
strength. These are subjective estimates unless calibrated data exists; avoid
invented precision. Proposals are not mutually exclusive, so their probabilities
need not sum to 100%. Keep likelihood separate from predicted effect and cost.
For a probe, explicitly score the likelihood of resolving the named uncertainty
and explain how that result will change the optimization ranking.

Exclude infeasible or unauthorized interventions from immediate execution.
Choose the feasible optimization proposal with the highest estimated probability
first. Break close ties using progress toward the remaining target, cost, and
information gained. If a cheap probe is necessary to make the leading proposal
testable or rank it credibly, run that probe first and update the ranking.

**Complete when:** the ranked proposals, probability rationales, selected next
experiment, and its decision criteria are recorded before execution.

## 4. Explore the selected proposal serially

Inspect the selected mechanism in more detail and test its critical assumptions.
If new evidence undermines it or reveals an unmet dependency, update the record
and return to ranking instead of implementing a disproven idea.

Start from the incumbent. Implement the smallest coherent intervention that
tests the hypothesis. Attribute each result to one proposal at a time; treat an
inseparable bundle as one declared intervention. Run competing policy experiments
serially so they do not contaminate measurements or confuse attribution.

Use isolated changes and resources consistent with workspace rules. Preserve
other people's work, check resource ownership before launching jobs, and follow
the project's commit, integration, and worktree cleanup requirements. Skill
invocation authorizes the requested optimization workflow within the user's
scope; external actions still require whatever authorization applies to them.
Prepare a concrete, reviewable result before requesting any required approval.

Run the experiment and its guardrail checks under comparable conditions. Retain
raw evidence and record any difference from the planned setup. When the system
is stochastic, noisy, or affected by shared resources, choose repetitions and
controls sufficient to distinguish the claimed effect from ordinary variation.
Check remaining wall-clock time before launching work and while it runs. Bound
job timeouts and waits by the remaining time and reserve time for confirmation,
delivery, and cleanup. If a full experiment cannot fit, use a smaller valid
probe or prepare delivery of the best verified state; an unfinished measurement
does not establish improvement.

**Complete when:** evidence can adjudicate the prediction, or the experiment's
failure or confounding factor is recorded with a concrete next diagnostic step.

## 5. Observe, summarize, and update the incumbent

Compare the candidate with both the incumbent and the original baseline. Report
the actual measurements, signed change, guardrail results, and uncertainty.
Classify the outcome as **improved**, **degraded**, **unchanged**, or
**inconclusive**. A goal-metric gain that violates a required guardrail is an
unacceptable candidate, even when its primary metric improves.

Promote a candidate only when its improvement is supported and its guardrails
pass. Discard or roll back an unacceptable candidate's intervention while
retaining its evidence. Resolve an inconclusive comparison with a targeted
measurement or probe before treating the candidate as an improvement.

After every experiment append a compact finding to the durable record:

- Proposal ID, starting version, intervention, commands, and evidence locations.
- Prediction versus observation, metric changes, and guardrail outcomes.
- Supported or refuted assumptions, remaining uncertainty, and causal limits.
- Keep/discard decision, current incumbent, and distance to the success target.
- Consequences for the next proposals and their probability estimates.

Summarize the finding to the user without requiring them to approve every routine
iteration. Preserve enough state to resume after a handoff or context compaction:
goal contract and agreement, start time, time limit, deadline, baseline, incumbent
version, experiment history, current ranking, pending questions, and next action.

**Complete when:** the outcome and lessons are recorded, the incumbent is known,
and the next round can use the new evidence.

## 6. Re-propose from the findings

After each experiment, check step 7. If the goal remains unmet and time remains,
use the latest findings to generate the next K proposals and return to step 3.
Carry forward promising untested ideas with revised scores, add ideas suggested
by new evidence, and retire refuted ones. Revisit a rejected proposal only when
new evidence or a materially different intervention justifies it. Reinvestigate
the limiting mechanism when improvements change it.

Continue through productive authorized experiments; one failed proposal, a
single improvement below target, or a completed proposal list does not finish
the task. When candidates are exhausted, gather evidence that could reveal a
new direction. If no useful authorized next step exists, report the specific
blocker and request only the missing decision or information while respecting
the deadline. User cancellation and other explicit execution limits still take
precedence; preserve the best verified state and report an unmet goal accurately.

**Complete when:** the latest evidence has produced an updated ranked search
direction, or step 7 has terminated the run.

## 7. Terminate on goal achievement or time limit

Apply this gate before each phase and experiment, after each experiment, and
during long-running work or user-response waits. Read the current clock and
compute `remaining = deadline - now`; do not estimate elapsed time from turn
counts or reset it between iterations.

**Goal achieved:** stop the optimization loop when final evidence demonstrates
the agreed target and all required guardrails before the deadline.

When a candidate appears to meet the target, perform final confirmation using
the agreed acceptance method and representative conditions. Use fresh runs or
held-out inputs when repeated adaptive selection could overfit the evaluation.
Validate the final retained or integrated version and all required guardrails.
Reopen the loop if confirmation fails and time remains; revise the goal only
with the user's agreement.

**Time limit reached:** when `now >= deadline`, stop the search even if the goal
is unmet or goal agreement is still pending. Launch no further experiments or
confirmation runs. Safely stop only jobs owned by this run, discard or roll back
unverified interventions, preserve the incumbent and evidence, and complete
required delivery and cleanup. Report **time limit reached**, whether the goal
was verified before expiry, the best verified result, and the remaining gap or
unresolved questions. Cleanup may finish after the deadline; it does not extend
the optimization window. Continue only if the user explicitly extends the limit
or starts a new run.

**Continue:** while the user has agreed, the goal is not yet verified, and time
remains, return to the next investigation or ranked proposal. Await a required
answer when necessary without treating that wait as permission to proceed.

**Complete when:** either goal achievement or deadline expiry is recorded and
required delivery, integration, and cleanup are finished. Report the termination
reason, elapsed wall-clock time and configured limit, retained policy, improvement
from the original baseline when measured, confirmation evidence or missing
verification, material limitations, and the experiment record's location. Deadline
expiry with an unmet goal is a terminated run, not a claim of success.
