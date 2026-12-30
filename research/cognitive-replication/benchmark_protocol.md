# Cognitive fidelity evaluation (proposed)

## Research question
On previously unseen scenarios, does an evidence-grounded personal behavioral model predict a consenting participant's own responses better than a generic baseline?

Compare a generic model, a short self-description condition, and a structured interview condition, controlling model version, inference settings, scenario context and response format. Do not label synthetic tests as human evaluations.

## Procedure
1. Freeze a profile, prompts and benchmark rubric.
2. Collect a held-out set of participant answers without showing predictions; keep them inaccessible to the predicting model.
3. Produce independently timestamped predictions with confidence and evidence references; score without allowing answer leakage.
4. Use predefined ordinal rubrics (0 = inconsistent, 1 = partial, 2 = aligned) for choice, rationale, value trade-offs and communication. Use blinded review where feasible; report inter-rater agreement, denominators, uncertainty and disagreements.
5. Repeat selected participant responses after a set interval to estimate within-person consistency. Report raw agreement and reliability alongside any normalized metric; avoid dividing by a near-zero baseline.
6. Retain data privately with revocable participation and clear limits. Publish only reviewed synthetic materials, aggregate results or specifically consented anonymized disclosures.

Start with a small pilot and record missing and ambiguous responses instead of forcing certainty. No completed behavioral trials or fidelity claims exist for this release.

## Limits
Matching responses does not establish thought equivalence, consciousness, identity, legal authorization, comprehensive privacy, or general reliability. Do not deploy replicas as undisclosed impersonators or automate decisions on a person's behalf on the basis of a predicted preference.
