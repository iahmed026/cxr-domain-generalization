"""Check a pseudonymized manifest without printing individual identifiers."""
import csv
import sys
from collections import defaultdict


def audit(rows):
    patients, sites = {}, {}
    labels = defaultdict(set)
    for row in rows:
        site, patient, split, label = [
            (row.get(k) or "").strip() for k in ("site", "patient_id", "split", "label")
        ]
        if not site or not patient or label not in {"0", "1"}:
            raise ValueError("Invalid site, patient ID or binary label")
        if patients.setdefault(patient, split) != split:
            raise ValueError("Patient crosses splits")
        external = split == "external"
        if sites.setdefault(site, external) != external:
            raise ValueError("External site reused internally")
        labels[split].add(label)
    if set(labels) != {"train", "val", "test", "external"} or any(
        len(values) != 2 for values in labels.values()
    ):
        raise ValueError("Require train, val, test and external with both classes")


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as stream:
        audit(csv.DictReader(stream))
    print("Manifest checks passed")
