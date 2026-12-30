# D8 — Cognitive Replication Engine (CRE)

**Research starter v0.4.0 | 2026-12-29**

A public research module exploring how a voluntarily provided interview can be organized into an evidence-linked, testable behavioral model. The aim is reproducible measurement of response similarity—not a claim to replicate consciousness or literally become the person.

## Run locally
Python 3.9+; no external dependencies or network calls.

```sh
python engine.py validate
python engine.py summary
python engine.py prompt
python -m unittest -v
```

The included profile is wholly fictional. User profiles are never intended for this public repository. The validator checks provenance references and flags, and the prompt builder omits flagged material, dependent hypotheses, and free-form metadata by default. Private-profile prompt preparation requires explicit local opt-in. The flags are a limited demonstration, not comprehensive privacy enforcement; incorrect classification or unflagged information can still leak if exported.

## Research design
- Record explicit observations separately from provisional interpretations.
- Retain evidence IDs, uncertainty, and revisions.
- Compare predictions against never-seen answers.
- Compare with generic and short-persona baselines.
- Report negative results and uncertainty; repeated human self-assessment can be a reliability baseline.
- Keep inference distinct from authorization to act.

See [benchmark protocol](benchmark_protocol.md) and [prospective pilot](prospective_pilot.md) for prediction commitments, scoring, and the distinction between prediction and independent advisory modes. A methodological precedent is Park et al., *Generative Agent Simulations of 1,000 People* (2024), https://arxiv.org/abs/2411.10109. Their normalized survey-response results are not a measure of general intelligence replication.

The [profile-free heuristic](heuristic_baseline.md) provides a transparent non-personal comparison alongside uniform choice, with the limitations described there.

## Status
Eighteen software unit tests pass locally. No completed human behavioral trials or validated fidelity scores are reported here. No voice cloning, calling, external action, identity verification or production security is implemented here.

## Contributing
Contributions are welcome: synthetic scenarios, validation improvements, leakage tests, benchmark design, uncertainty calibration and replication studies. Do not commit real interview records, authentication secrets, voiceprints, autobiographical data or employer/customer records. Keep personal data outside the public repository. Before opening a PR, run the tests and check all staged files and commit history for private data. Use synthetic examples only.

## License
The MIT license in this directory covers the new research module only; it does not change the licensing status of other Duplic8 materials.
