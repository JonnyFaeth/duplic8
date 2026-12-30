# Profile-free comparison baseline

This comparison routine accepts only choice-level scenario annotations (integer 0, 1, or 2): evidence quality, anticipated benefit, downside control, feasibility and reversibility. It assigns each feature equal weight, averages them, and applies softmax across the available choices. A score of 2 is more favorable. The participant's profile, responses and prior evaluations are not inputs.

Annotations must be made before the participant answers, retained with the frozen scenario record, and audited for ambiguity and bias. Because a common author can influence both question design and annotations, this is a transparent profile-free heuristic, not an independent human evaluator or LLM baseline. Uniform choice is a second comparator. A separately run model with no access to the personal profile would be a stronger comparison; do not claim it was run unless it actually was.

Evaluate all methods on the same reviewed scenario choices, using top-choice accuracy and multiclass Brier score; report missed items, exclusions and comprehension corrections separately. No actual participant scenarios, personal data, or individual results belong in the public repository unless separately and explicitly approved.

Run the synthetic unit tests with `python -m unittest -v`.
