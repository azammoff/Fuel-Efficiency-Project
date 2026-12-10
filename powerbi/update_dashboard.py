"""Refresh the existing Power BI project's embedded table from the notebook export."""

from base64 import b64encode
import csv
import io
import json
from pathlib import Path
import re


POWERBI = Path(__file__).resolve().parent
DATA = POWERBI.parent / "results" / "dashboard_fuel_efficiency.csv"
MODEL = POWERBI / "FuelEfficiency" / "FuelEfficiency.SemanticModel" / "model.bim"
CYCLE_ORDER = {"City": 1, "Highway": 2, "Combined": 3}


def build_embedded_csv():
    output = io.StringIO(newline="")
    with DATA.open(newline="", encoding="utf-8") as source:
        rows = csv.DictReader(source)
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow([
            "Model year", "Vehicle family", "Vehicle class", "Drivetrain", "Drive cycle",
            "Gasoline rating", "Hybrid rating", "Fuel saved", "Fraction saved",
            "Comparison key", "Cycle order",
        ])
        group_cycles = {}
        for row in rows:
            cycle = row["cycle"]
            key = "|".join(row[field] for field in ("year", "make", "family", "segment", "drive"))
            seen_cycles = group_cycles.setdefault(key, set())
            if cycle in seen_cycles:
                raise ValueError(f"Duplicate comparison for {key}, {cycle}.")
            seen_cycles.add(cycle)
            writer.writerow([
                row["year"], row["model_family"], row["segment"], row["drive"], cycle,
                row["gasoline_l_per_100km"], row["hybrid_l_per_100km"],
                row["liters_saved_per_100km"], f"{float(row['percent_saved']) / 100:.10f}",
                key, CYCLE_ORDER[cycle],
            ])
    if not group_cycles or any(cycles != CYCLE_ORDER.keys() for cycles in group_cycles.values()):
        raise ValueError("The dashboard requires all three drive cycles for each comparison.")
    return output.getvalue().encode("utf-8"), len(group_cycles)


def main():
    data, groups = build_embedded_csv()
    encoded = b64encode(data).decode("ascii")
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    comparisons = next(table for table in model["model"]["tables"] if table["name"] == "Vehicle comparisons")
    partition = comparisons["partitions"][0]["source"]
    expression = "\n".join(partition["expression"])
    expression, substitutions = re.subn(
        r'Binary\.FromText\("[A-Za-z0-9+/=]+", BinaryEncoding\.Base64\)',
        f'Binary.FromText("{encoded}", BinaryEncoding.Base64)',
        expression,
    )
    if substitutions != 1:
        raise ValueError("Expected one embedded data block in the comparison partition.")
    partition["expression"] = expression.splitlines()
    in_progress = MODEL.with_suffix(".bim.tmp")
    in_progress.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    in_progress.replace(MODEL)
    print(f"Embedded {groups * len(CYCLE_ORDER)} rows for {groups} matched groups.")


if __name__ == "__main__":
    main()
