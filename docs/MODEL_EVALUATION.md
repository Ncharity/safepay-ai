# Evaluation · 21 December 2026

**Target:** UCI spam, not verified scams. Percentages below use the same held-out 771 SMS. Matrices are [[TN, FP], [FN, TP]]. All three SMS-2 candidates used identical training rows. Model selection for serving uses validation F1 between the two sparse pipelines, not test accuracy.

|Model|Validation F1|Accuracy|Precision|Recall|F1|FPR|FNR|Matrix|
|---|---:|---:|---:|---:|---:|---:|---:|---|
|Word TF-IDF|87.76|98.31|92.55|93.55|93.05|1.03|6.45|[[671,7],[6,87]]|
|Word + character TF-IDF|90.53|98.44|94.51|92.47|93.48|0.74|7.53|[[673,5],[7,86]]|
|MiniLM + logistic regression|89.12|98.18|88.35|97.85|92.86|1.77|2.15|[[666,12],[2,91]]|

MiniLM missed five fewer spam texts than the hybrid, at the cost of seven extra false alarms. It merits a local recall-focused trial; it is not the deployed classifier. The sparse hybrid has better validation F1 and avoids a second inference runtime. Repeated development runs mean this test split should not guide further tuning. Reserve fresh data for subsequent decisions.

## Local challenge and error analysis
On 8 fictional threats and 8 ordinary messages the original UCI-only hybrid missed 7 threats. After augmentation the word model caught 5 but flagged 3 ordinary messages; the hybrid caught 4 and flagged 1; MiniLM caught 6 and flagged 2. One case shifts recall by 12.5 points.

The app adds a separate triage policy. On first inspection a new-line impersonation story (case 7) got low apparent risk. A changed-contact warning now raises it to moderate. The final [policy audit](triage.json) shows 7 high and 1 moderate among suspicious cases, and 3 moderate and 5 low among ordinary cases. A receipt, a legitimate lunch request and a code notice illustrate false alarms. **These cases informed the rules**; do not use this as an estimate of deployed accuracy. No local-language, OCR-noise or user-outcome benchmark exists.

Machine-readable reports: [initial](proxy.json), [augmented](metrics.json), [MiniLM](transformer.json). [Reproduction commands](TESTING.md).

## Release verification · 23 December 2026

For v1.0.0, the training and audit commands reproduced the recorded counts and metrics in all three core reports. The separate CPU MiniLM rerun also matched its report. These reruns use the same data and split seed, not a new test population. SMS-2 is the internal training iteration used in application version 1.0.0.
