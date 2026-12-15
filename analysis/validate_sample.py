"""Portfolio-only demonstration: validate and summarize invented matter records."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "synthetic-matters.csv"


def summarize(path):
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    matters_by_client = defaultdict(set)
    seen_matters = set()
    law_counts = Counter()
    for row in rows:
        matter, client = row["matter_id"], row["client_id"]
        if not matter or not client:
            raise ValueError("Missing mandatory identifier")
        if matter in seen_matters:
            raise ValueError("Duplicate matter ID: " + matter)
        seen_matters.add(matter)
        matters_by_client[client].add(matter)
        law_counts[row["law_type"]] += 1
    clients = len(matters_by_client)
    repeat = sum(len(ids) > 1 for ids in matters_by_client.values())
    return {
        "matters": len(seen_matters),
        "clients": clients,
        "repeat_clients": repeat,
        "single_matter_clients": clients - repeat,
        "repeat_rate_pct": round(100 * repeat / clients, 2) if clients else 0,
        "missing_city_rows": sum(not row["billing_city"] for row in rows),
        "law_type_matter_counts": dict(law_counts),
    }


if __name__ == "__main__":
    result = summarize(SAMPLE)
    # Regression checks for the invented sample only.
    assert result["matters"] == 10
    assert result["clients"] == 7
    assert result["repeat_clients"] == 2
    assert result["single_matter_clients"] == 5
    assert result["repeat_rate_pct"] == 28.57
    assert result["missing_city_rows"] == 1
    print("Synthetic example - not actual client results")
    for metric, value in result.items():
        print(f"{metric}: {value}")
