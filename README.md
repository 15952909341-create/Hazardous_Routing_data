# Hazardous material routing with single- and dual-compartment vehicles and co-loading exposure

Submitted to *Computers & Operations Research* on 10 December 2026. As of 12 December 2026, the manuscript is *With Editor*.

The first release compares SQ-SISRs, SISRs and ALNS on 36 benchmark instances with 100, 200 and 400 customers (12 instances per size). At each of three exposure limits, the algorithms share a feasible starting plan and use four matched seeds, with 60 seconds per constrained search.

- [Benchmark instances](instances/README.md) · [Download the instance archive](https://github.com/15952909341-create/Hazardous_Routing_data/releases/download/v0.1.0/large-scale-instances-v0.1.0.zip)
- [Results by run](data/runs.csv) · [Results by instance and exposure limit](data/instance-results.csv) · [Table 5](data/table-5.csv)

To reproduce Table 5 from the 1,296 recorded runs, run `python scripts/verify.py` from the repository root.

This repository is being updated. Additional experiments will be added in subsequent releases.
