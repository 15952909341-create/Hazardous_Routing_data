"""Recompute the large-instance benchmark comparison using only the Python standard library."""
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean


DATA = Path(__file__).resolve().parents[1] / "data"
ARMS = {"SISRs": "sisrs", "ALNS": "alns", "SQ-SISRs": "sq_sisrs"}
LEVELS = {"Tight": Decimal("0.25"), "Moderate": Decimal("0.50"), "Loose": Decimal("0.75")}
TOL = Decimal("0.000001")


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def groups(rows, *columns):
    grouped = defaultdict(list)
    for row in rows:
        grouped[tuple(row[c] for c in columns)].append(row)
    return grouped


def average(rows, column):
    return mean(Decimal(r[column]) for r in rows)


def verify():
    runs = read("runs.csv")
    problems = read("instance-results.csv")
    table = read("table-5.csv")
    by_problem = groups(runs, "instance", "level")
    by_row = groups(runs, "size", "class", "level")
    assert len(runs) == 1296
    assert len(problems) == len(by_problem) == 108
    assert len(table) == len(by_row) == 27
    assert set(by_problem) == {(p["instance"], p["level"]) for p in problems}
    assert set(by_row) == {(r["size"], r["class"], r["level"]) for r in table}
    assert set(by_row) == {(n, c, l) for n in ("100","200","400") for c in ("C","R","RC") for l in LEVELS}
    for n in ("100", "200", "400"):
        assert len({r["instance"] for r in runs if r["size"] == n}) == 12

    for r in runs:
        d = lambda field: Decimal(r[field])
        assert r["status"] == "FEASIBLE" and d("budget_s") == 60
        assert 0 <= d("last_incumbent_s") <= d("budget_s")
        assert d("start_risk") <= d("epsilon") + TOL and d("risk") <= d("epsilon") + TOL
        assert abs(d("cost") - d("fixed_cost") - d("travel_cost") - d("window_cost")) < TOL
        assert abs(d("fixed_cost") - 100 * d("scv") - 120 * d("dcv")) < TOL
        assert abs(d("risk") - d("linear_risk") - d("interaction_risk")) < TOL

    wins = 0
    for p in problems:
        rows = by_problem[p["instance"], p["level"]]
        lower, upper = Decimal(p["lower_endpoint"]), Decimal(p["upper_endpoint"])
        fraction = LEVELS[p["level"]]
        assert Decimal(p["cap_fraction"]) == fraction
        assert abs(Decimal(p["epsilon"]) - lower - fraction * (upper - lower)) < TOL
        for r in rows:
            assert all(r[k] == p[k] for k in ("size", "class", "start_sha256"))
            for k in ("epsilon", "start_cost", "start_risk"):
                assert abs(Decimal(r[k]) - Decimal(p[k])) < TOL
        assert {r["replicate"] for r in rows} == {"1", "2", "3", "4"}
        for triple in groups(rows, "replicate").values():
            assert len(triple) == 3 and {r["algorithm"] for r in triple} == set(ARMS)
            assert len({(r["base_seed"], r["search_seed"]) for r in triple}) == 1
        costs = {}
        for arm, prefix in ARMS.items():
            costs[arm] = average([r for r in rows if r["algorithm"] == arm], "cost")
            assert abs(Decimal(p[prefix + "_mean_cost"]) - costs[arm]) < TOL
        wins += costs["SQ-SISRs"] < min(costs["SISRs"], costs["ALNS"])

    for row in table:
        key = row["size"], row["class"], row["level"]
        runs_in_row = by_row[key]
        assert len({r["instance"] for r in runs_in_row}) == 4
        values = {"mean_epsilon": average(runs_in_row, "epsilon")}
        for arm, prefix in ARMS.items():
            sample = [r for r in runs_in_row if r["algorithm"] == arm]
            assert len(sample) == 16
            for field in ("cost", "scv", "dcv"):
                values[prefix + "_" + field] = average(sample, field)
        baseline = min(values["sisrs_cost"], values["alns_cost"])
        values["gain_pct"] = 100 * (1 - values["sq_sisrs_cost"] / baseline)
        for field, value in values.items():
            displayed = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            assert displayed == Decimal(row[field]), (key, field, displayed, row[field])
    print(f"{len(runs):,} runs, {len(problems)} instance-cap comparisons and 297 Table 5 values verified.")
    print(f"SQ-SISRs has the lowest four-run mean cost on {wins} of {len(problems)} comparisons.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python -O or -OO to enable the checks.")
    verify()
