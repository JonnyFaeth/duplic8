# Prospective prediction pilot

This small research exercise tests whether a model's committed probabilistic choices predict a participant's independent responses to previously unasked scenarios. It is not a validated measure of cognition. Use fictional material in this public repository; real participant predictions, answers and profiles must remain outside it.

## Procedure
- Freeze a profile and create scenario prompts, choice labels/descriptions and predicted probabilities for each option before receiving participant answers. Record model/method/version.
- Run `python benchmark.py commit predictions.json` and retain the returned SHA-256 in a dated or otherwise independently verifiable record. The hash verifies the record has not changed; it does not establish independent timing or prevent a participant from reading the predictions.
- Collect answers without exposing the predictions; support nonresponse (null). Offer an explicit review/comprehension check and allow participant corrections before predictions are revealed. Avoid feedback or hints until all initial answers are recorded.
- Run `python benchmark.py score predictions.json --answers answers.json --digest <previously-retained-digest>`. Answers are a JSON object mapping scenario IDs to selected labels or null.
- Report top-choice accuracy, mean multiclass Brier score (sum of squared probability errors, lower is better), uniform-chance comparators, denominator, and item-level errors. The uniform comparator is not a generic-model baseline; later comparisons require separately precommitted model baselines.
- Do not train on these items until the pilot is closed; never reuse trained-on items as held-out evaluation.

## Corrections and audit trail
Preserve every initial answer and its timestamp or sequence. Corrections made before disclosure may be retained as a separate prespecified review-stage outcome. Corrections after disclosure are valuable preference clarifications but must not silently replace the primary first-response score; report corrected agreement separately with clear timing. If question comprehension is uncertain, revise future scenarios and use genuinely new holdout items. This procedure applies regardless of whether corrections increase or decrease agreement.

## Failure analysis and comparison reporting
Report null and negative findings as well as improvements. Predefine top-choice tie handling and disclose the number of tied predictions. If an alternative tie-aware score is computed after responses, mark it exploratory and retain the primary score. Record paired wins/losses, probability error, item categories, and prediction versus response label frequencies. Randomize or counterbalance option order in future experiments to separate preference from position effects. Do not infer motives from choice labels alone; interview the participant about reasons, constraints and counterfactuals before updating conditional hypotheses. A profile-free heuristic is not an independently run model, and a small selected personal pilot is not evidence of population-level performance. Keep all participant-level records private unless explicitly approved for a separate release.

## Separate the two objectives
A **prediction mode** estimates the subject's likely response and measures behavioral fidelity. An **advisory mode** independently evaluates evidence, may disagree with the predicted response, and does not rewrite the participant's stated beliefs or gain authorization to act. Evaluate advice on separate evidence-quality and safety rubrics, not on behavioral fidelity alone.

No actual human trial results are included in the public release. Synthetic unit tests verify only the scorer's mechanics.
