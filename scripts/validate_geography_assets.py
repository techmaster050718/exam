#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def fail(message):
    raise SystemExit("FAIL: " + message)


countries = load_json(ROOT / "data/geography-countries-110m.geojson")
states = load_json(ROOT / "data/geography-state-lines-110m.geojson")
rivers = load_json(ROOT / "data/geography-rivers-110m.geojson")
features = load_json(ROOT / "data/geography-atlas-features.json")

for label, collection in (
    ("countries", countries),
    ("states", states),
    ("rivers", rivers),
):
    if collection.get("type") != "FeatureCollection":
        fail(label + " is not a GeoJSON FeatureCollection")
    if not collection.get("features"):
        fail(label + " has no features")

ids = set()
for feature in features["features"]:
    if not feature.get("id") or feature["id"] in ids:
        fail("duplicate or missing atlas feature ID")
    ids.add(feature["id"])
    if len(feature.get("coordinates", [])) != 2:
        fail(feature["id"] + " has invalid coordinates")
    if not feature["revision"].get("source"):
        fail(feature["id"] + " has no source")

for paper_id in ("geography-001", "geography-002", "geography-master-200", "massive-geography-30"):
    paper = load_json(ROOT / ("data/" + paper_id + ".json"))
    count = sum(len(section.get("questions", [])) for section in paper.get("sections", []))
    if count != paper.get("questionCount", count):
        fail(paper_id + " questionCount mismatch")

print(json.dumps({
    "countries": len(countries["features"]),
    "state_lines": len(states["features"]),
    "river_lines": len(rivers["features"]),
    "atlas_features": len(features["features"]),
}, indent=2))
