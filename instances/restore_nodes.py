"""Recover the 36 node tables from the original Solomon and Homberger ZIPs."""
import argparse
import csv
import hashlib
import io
import zipfile
from pathlib import Path


def read_table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def node_table(source, customer_count):
    rows = [line.split() for line in source.decode("utf-8-sig").splitlines()]
    rows = [row for row in rows if len(row) == 7 and row[0].isdigit()]
    if [int(row[0]) for row in rows] != list(range(customer_count + 1)):
        raise ValueError("Unexpected customer count or ordering in source file")
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["node_id", "node_type", "source_customer_id", "x", "y",
                     "base_demand", "ready_time", "due_time", "service_time", "window_penalty"])
    for row in rows:
        customer = int(row[0])
        node = [customer, float(row[1]), float(row[2]),
                *(f"{float(x):.6f}".rstrip("0").rstrip(".") for x in row[3:])]
        if customer == 0:
            depot = node
        writer.writerow([customer, "customer" if customer else "start_depot",
                         *node, "0.1" if customer else "0"])
    writer.writerow([customer_count + 1, "end_depot", *depot, "0"])
    return stream.getvalue().encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", required=True, type=Path, help="Directory with the three original ZIPs.")
    parser.add_argument("--dataset", required=True, type=Path, help="Extracted directory containing the instances subdirectory.")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    catalog = read_table(here / "catalog.csv")
    for source in read_table(here / "upstream.csv"):
        name = source["archive"]
        archive = args.archives / name
        if hashlib.sha256(archive.read_bytes()).hexdigest() != source["sha256"]:
            raise ValueError(f"Archive checksum mismatch for {name}. Source: {source['url']}")
        with zipfile.ZipFile(archive) as source_zip:
            for row in (r for r in catalog if r["archive"] == name):
                payload = source_zip.read(row["member"])
                if hashlib.sha256(payload).hexdigest() != row["member_sha256"]:
                    raise ValueError(f"Source file checksum mismatch: {row['member']}")
                data = node_table(payload, int(row["customers"]))
                if hashlib.sha256(data).hexdigest() != row["nodes_sha256"]:
                    raise ValueError(f"Node table checksum mismatch: {row['instance']}")
                target = args.dataset / "instances" / row["instance"] / "nodes.csv"
                if not (target.parent / "instance.json").is_file():
                    raise FileNotFoundError(f"Extract the dataset ZIP first: {target.parent}")
                if target.exists():
                    if target.read_bytes() != data:
                        raise ValueError(f"Existing node table differs: {target}")
                else:
                    target.write_bytes(data)
    print(f"Verified and restored {len(catalog)} node tables.")


if __name__ == "__main__":
    main()
