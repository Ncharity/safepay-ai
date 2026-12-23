# Portfolio case study · SafePay AI
**Challenge.** How can a mobile money customer assess a suspicious request without trusting an opaque fraud percentage?

**Project owner contribution.** The supplied brief defines the Zambian audience, problem, privacy requirements, preferred stack, design system and success criteria. No interviews, field collection or manual coding by the owner are asserted here.

**AI-assisted engineering.** Codex investigated sources, authored fictional examples, built and evaluated the models, implemented the API, interface and local AI integrations, and ran automated and browser checks. The development journal records issues encountered.

**Key result.** Strong English spam performance did not translate to fictional local scams. The original hybrid caught just one of eight. Adding local-style training examples improved that to four, still inadequate as a standalone decision maker. The UI separates warning signs from model output and directs people to verify independently.

**Next study.** With consent and local partners, collect redacted cases, split by campaign and language, compare missed threats and unnecessary warnings, and test whether users understand abstention. There is no evidence yet of financial losses prevented.

## Walkthrough: the mistaken transfer

Selecting **Wrong transfer** fills the input with a fictional request. The model estimates resemblance to spam while separate rules identify reversal language, a changed number and pressure to act. The result explains that a text is not proof of receipt. A customer can check the wallet independently rather than relying on an apparent sender or an AI score.

This is also a privacy trade-off: a saved summary lets someone review the category and warning signs later, but cannot reconstruct the original evidence. Removing the summary from History removes it from that browser’s analytics. The [screenshots](../README.md#try-it) show the actual interface.

## Release decision

Version 1.0.0 is suitable for a portfolio demonstration, not financial decision automation. The [benchmark](MODEL_EVALUATION.md) records why the higher-recall transformer was kept as a comparator rather than silently replacing the selected model. The release does not claim that the design changed real customer behaviour.
