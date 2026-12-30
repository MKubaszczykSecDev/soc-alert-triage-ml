from pathlib import Path
import csv
import json
import geoip2.database as geo_db
from enrichment import enrich_event

INPUT_PATH = Path("/home/marcel/projects/soc-alert-triage-ml/data/raw/synthetic_logins.json")
OUTPUT_PATH = Path("/home/marcel/projects/soc-alert-triage-ml/data/processed/enriched_events.csv")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
GEOIP_PATH = Path("/home/marcel/projects/soc-alert-triage-ml/data/geoip/GeoLite2-City.mmdb")

with open(INPUT_PATH, "r") as f:
    d = json.load(f)
    d.sort(key=lambda e: e["timestamp"])

user_state = {}
enriched_rows = []

with geo_db.Reader(GEOIP_PATH) as reader:
    for event in d:
        result = enrich_event(reader, event, user_state)
        enriched_rows.append(result)

with open(OUTPUT_PATH, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=enriched_rows[0].keys())
    writer.writeheader()
    writer.writerows(enriched_rows)

total_events = len(enriched_rows)
flagged_count = sum(1 for row in enriched_rows if row.get("is_impossible_travel") is True)

print("-------  Post Processing Outputs  -------")
print("")
print(f"Events Processed: {total_events}")
print(f"Events flagged as Impossible Travel: {flagged_count}")
