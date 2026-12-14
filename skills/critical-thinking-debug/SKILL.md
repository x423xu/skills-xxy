---
name: critical-thinking-debug
description: Debug concrete software failures to a defensible cause by reconciling an evidence graph and testing the complete causal path to the symptom. Not for general code review or speculative design.
---

# Critical-Thinking Debug

Work toward a confirmed explanation of the reported failure, not merely a plausible defect or a proposed experiment. Test the entire path from the actual execution to the symptom, and actively try to break your own explanation. Certainty must be earned from evidence, never supplied by confident wording.

## Establish the case

Before proposing a cause, tell the user what is verified, with specific sources, and what is still unknown or recalled from prior work. Treat a prior diagnosis or another agent's summary as a lead to check, not evidence. Establish expected versus observed behavior, when degradation began, which artifact shows it, and whether artifacts actually belong to the same run.

Inspect the actual failure artifacts, executed code revision and call path, effective configuration (including defaults and overrides), inputs, checkpoint provenance, and runtime behavior as relevant. For each consequential claim retain **claim -> evidence location -> observed/inferred/unknown**. A reachable branch or configured path does not prove it ran. Verify provenance before drawing temporal or causal conclusions from logs, videos, or checkpoints.

If domain knowledge is needed for a causal link, consult original papers, upstream code, or documentation where available. Identify which premise they support and what they cannot establish about this run. Report an updated, evidence-backed inventory, including material unknowns, before settling on a cause.

## Maintain a causal evidence graph

Track observations, inferred mechanisms, domain rules, assumptions, and candidate causes as distinct nodes. Track dependencies, supporting evidence, contradictions, and mutually exclusive explanations as edges; note when two apparent supports share the same source and are not independent confirmation. The graph need not be a tree: evidence for one node can constrain, support, or refute several others.

For every new consequential node or test result, check it against the rest of the active graph: which nodes require it, which are incompatible with it, and whether the combined story is internally consistent. When a node is falsified, reopen every downstream inference that relied on it, even if those inferences also had other support. Re-evaluate competing explanations and the final chain; record which claim failed, why, and what survived. Do not silently replace a failed premise or retain a conclusion whose dependencies are broken. Break circular support with independent evidence or leave the claim unproven.

Build a candidate chain from the run's preconditions and executed branch, through the affected intermediate state (such as gradients, latents, decode or validation behavior), to the **specific** reported symptom. At each transition ask what observation would disprove it and whether another mechanism predicts the same result. In particular, a code discrepancy proves a discrepancy, not that it changed the intermediate state; a changed state does not by itself prove it caused the symptom.

Use competing mechanisms to derive contrasting predictions, then obtain the most discriminating evidence available: inspect existing checkpoints, compare paired artifacts with verified provenance, replay a minimal forward/backward pass, instrument a local calculation, or run a bounded reproduction. Check intermediate quantities and the symptom, not only unit tests of branch selection. When safe, authorized, and proportionate, execute the discriminating experiment yourself; do not hand the user an unperformed A/B test as the diagnosis. Honor resource and side-effect constraints: do not launch costly training, alter production data, or take over reserved devices just to force closure. Prefer existing artifacts or small read-only experiments where they can settle the question.

Attack the strongest remaining explanation with counterexamples, alternative causes, and checks for confounders (such as mismatched initialization, data, seeds, decoding, or evaluation modes). If an objection succeeds, rebuild and retest the affected subgraph rather than proceeding along the old chain. Continue until the proposed cause explains the onset, mechanism, and observed symptom, and meaningful live alternatives are excluded or bounded by evidence.

## Closure and reporting

Only call something the **cause of this failure** when the executed path, each material causal transition, and its connection to the symptom survive adversarial checks and discriminate against material alternatives. State the most specific conclusion actually established: a confirmed root cause, a confirmed contributing cause (without claiming exclusivity), or `unresolved`. An architectural mismatch, a passing path-selection test, and an experiment proposed for later are not closure. If a fix is in scope, change the implicated mechanism and verify the prediction with a focused regression check and relevant neighboring cases; a passing test alone does not establish causality.

If decisive evidence really is inaccessible or a discriminating experiment requires authorization/resources beyond scope, make that a last-resort `unresolved`: state what you already tested, precisely which competing links remain, the missing observation that would distinguish them, and why you could not obtain it. Do not manufacture certainty to meet a request for a definitive answer, and do not present "run an A/B test" alone as a result.

Lead the final report with the strongest **verified** conclusion and its confidence boundary. Show the evidence-backed chain to the symptom, the crucial tests and their outcomes, conflicts resolved in the evidence graph, and any material alternative or assumption still open. Be concise, but do not hide a falsified hypothesis that materially changed the diagnosis.
