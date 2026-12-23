# SafePay AI · Version 1 scope

**Think Before You Transact.** Give mobile money customers in Zambia a way to pause and review suspicious communications before paying or sharing information. SafePay AI is an independent educational AI prototype, not a validated financial fraud detection service.

## User journey
A customer, student, merchant or shopper can paste English text or review OCR output from a screenshot. The checker explains possible risks, points to independent verification steps and allows an optional summary to be saved or rated. The awareness centre supports self-directed learning.

## Boundaries
- Do not collect secrets or persist original messages and images. Redaction is best effort. No third-party AI provider receives user text.
- Do not infer criminal intent or give guarantees, even for low apparent risk. No transaction access, blocking, identity verification or provider affiliation.
- Use a fitted model and document the separate contribution of safety rules. Evaluate ordinary SMS spam separately from synthetic local messages.
- Make normal classification usable without an LLM. Do not automatically train on feedback.

## Evidence
The [case study](CASE_STUDY.md) documents roles and design decisions. The [test guide](TESTING.md) covers verification, [evaluation](MODEL_EVALUATION.md) reports errors, and [deployment notes](DEPLOYMENT.md) distinguish local demonstration from a public financial service.
