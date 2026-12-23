# Evaluation and limits

Reference run on the supplied simulated PaySim file, seed 42, 250,000 rows. The fixed shared test set contains 49,900 transactions including 1,643 fraud cases. The validation set contains 19,960. The selected model uses σ = 0.025. Values below describe this dataset and configuration only. See results/cfin/report.json for machine-readable results after each run.

| Model | Private rows | Fraud | Recall | Precision | F1 | Average precision |
|---|---:|---:|---:|---:|---:|---:|
| Alpha | 89,562 | 2,930 | 49.12% | 85.49% | 62.39% | 51.82% |
| Beta | 55,319 | 2,953 | 50.40% | 100% | 67.02% | 54.17% |
| Gamma | 34,759 | 30 | 47.84% | 100% | 64.72% | 51.52% |
| Delta | 500 | 0 | 0% | 0% | 0% | 4.43% |
| Federated | 179,640 | 5,913 | 98.60% | 95.24% | 96.89% | 99.60% |

Delta made no positive predictions. Undefined precision is recorded as zero. Global accuracy was 99.79%. The network gained 50.76 percentage points on Gamma, 49.48 on average across training banks and 98.60 on Delta. Precision was 4.76 points below the best local result. The confidence attack measured 50.44%, a risk indicator of 0.87/100. All 20 planted receivers were matched. The historical feed also matched one additional receiver. A shared receiver alone cannot prove fraud. No raw-row messages appeared in the accepted transfer log.

## Interpreting the experiment

- Synthetic data and a strongly non-identical fraud split deliberately favor collaboration. Enrichment changes prevalence and precision. Closing balances are post-transaction observations, so these results describe retrospective detection. The raw logistic output is uncalibrated. The historical alert list is a replay of bank training records. Test metrics come only from unseen rows and exclude matching boosts.
- The simulated institutions, coordinator and evaluation code run on a single machine. Folder restrictions are logical. Anyone with filesystem access can inspect private CSVs, the HMAC key and checkpoints. Pseudonyms enable linkage. Key holders can test guesses. The wire log is an application-level check, not a packet capture or an independent audit.
- Update clipping is per bank. Reproducible noise uses a fixed seed. Pairwise masking assumes honest participants, a full cohort, no collusion and no dropouts. Overlapping aggregate runs may reveal information. There is no formal privacy accounting, production secure aggregation protocol, authentication, encrypted transport or regulatory certification.
- The membership test uses one confidence attack. Near-chance accuracy does not prove privacy. Noise effects can be non-monotonic. The slider previews measured experiments. The integrity demonstration is intentionally separate from masked training and checks a shifted local model against the median. It cannot detect arbitrary malicious behavior.
- Drift compares recall before and after the median test hour and flags a change above five percentage points. Fairness compares false positive rates in two opening-balance groups. PaySim lacks demographics. These are diagnostics, not continuous real-world monitoring.
- This is a single-user hackathon simulator. The cold-start view compares saved measurements. The replay and live submission paths compute fresh results. No real bank feed or production-scale streaming service is connected.
