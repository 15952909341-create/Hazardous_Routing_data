# Large-instance comparison

Each of 36 instances has three exposure limits. SQ-SISRs, SISRs and ALNS start from the same feasible plan at a given limit and use four matched seeds. Each constrained search has its own 60-second budget. The 24 endpoint searches that supply the limits and starting plans are timed separately and shared across limits.

| File | Rows | Unit |
| --- | ---: | --- |
| [runs.csv](runs.csv) | 1,296 | One algorithm, instance, limit and replication |
| [instance-results.csv](instance-results.csv) | 108 | One instance and limit, with a four-run mean cost per algorithm |
| [table-5.csv](table-5.csv) | 27 | One size, location class and limit, with four instances and 16 runs per algorithm |

### Reading the columns

- `size` is the customer count. `class` is clustered (C), random (R) or mixed (RC). Costs are benchmark cost units. Exposure is the modeled index.
- `level` is Tight, Moderate or Loose. The limit `epsilon` equals `lower_endpoint + cap_fraction * (upper_endpoint - lower_endpoint)`, with fractions 0.25, 0.50 and 0.75. The lower endpoint is the highest of the three methods' best exposure values. The upper endpoint is the lowest exposure among their three best cost plans.
- `replicate` and `base_seed` identify a replication. `search_seed` is the seed passed to the solver. `start_algorithm` identifies the method that supplied the common plan. `start_cost`, `start_risk` and `start_sha256` summarize and identify that plan.
- `budget_s` is the search time limit, `solver_wall_s` is measured elapsed time and `last_incumbent_s` is the time of the last incumbent update, in seconds. `iterations` counts search iterations. `status` is the recorded solution status.
- `cost` is the sum of `fixed_cost`, `travel_cost` and `window_cost`. `risk` is the sum of `linear_risk` and `interaction_risk`. `scv` and `dcv` count the single- and dual-compartment vehicles dispatched. `solution_sha256` identifies the final route plan.
- In Table 5, columns prefixed by an algorithm name give 16-run means. With *B* the smaller of the SISRs and ALNS mean costs in the row, `gain_pct` equals 100 × (*B* − SQ-SISRs mean cost) / *B*. Values are rounded to two decimals after aggregation.

The run data are taken from the main-comparison stage of the authors' formal search ledger. The endpoint values and start identifiers come from its calibration records. The 27 display rows are transcribed from Table 5. To check the public summaries against the individual runs, use `python scripts/verify.py` from the repository root.
