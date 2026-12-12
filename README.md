# Hazardous material routing with single- and dual-compartment vehicles and co-loading exposure

This manuscript has been submitted to *Computers & Operations Research*.

We compare our proposed algorithm with SISRs and ALNS on 36 benchmark instances, with 12 instances each at 100, 200, and 400 customers. For each instance and each of three exposure limits, all three algorithms start from the same feasible plan and use the same four random seeds. Each constrained search has a 60-second budget.

- [Benchmark instances](instances/README.md) · [Download the instance archive](https://github.com/15952909341-create/Hazardous_Routing_data/releases/download/v0.1.0/large-scale-instances-v0.1.0.zip)
- [Results by run](data/runs.csv) · [Results by instance and exposure limit](data/instance-results.csv) · [Table 5](data/table-5.csv)

To check Table 5 against the 1,296 recorded runs, run `python scripts/verify.py` from the repository root.

We are updating this repository with results from additional experiments.
