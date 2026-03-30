import json
from util.reactome_api import get_contained_events , get_json, get_participating_entities, query_object

def extract_summation(obj):
    vals = obj.get("summation", [])
    if isinstance(vals, list) and vals:
        first = vals[0]
        if isinstance(first, dict):
            return first.get("text", "")
    return ""

def main():
    with open("data/seed_ids.json") as f:
        seed_ids = json.load(f)

    all_records = []

    for st_id in seed_ids:
        try:
            pathway = query_object(st_id)
        except Exception as e:
            print("skip pathway", st_id, e)
            continue

        pathway_record = {
            "stId": pathway.get("stId"),
            "displayName": pathway.get("displayName"),
            "schemaClass": pathway.get("schemaClass"),
            "speciesName": pathway.get("speciesName"),
            "summation": extract_summation(pathway)
        }

        events_out = []
        try:
            events = get_contained_events(st_id)
        except Exception as e:
            print("contained events failed", st_id, e)
            events = []

        for ev in events[:8]:
            if isinstance(ev, dict):
                ev_id = ev.get("stId")
            elif isinstance(ev, (int, str)):
                ev_id = str(ev)
                ev = {"stId": ev_id}
            else:
                continue

            if not ev_id:
                continue

            try:
                ev_full = query_object(ev_id)
            except Exception:
                ev_full = ev

            event_record = {
                "stId": ev_full.get("stId"),
                "displayName": ev_full.get("displayName"),
                "schemaClass": ev_full.get("schemaClass"),
                "summation": extract_summation(ev_full),
                "participants": []
            }

            try:
                participants = get_participating_entities(ev_id)
                for p in participants[:10]:
                    if not isinstance(p, dict):
                        continue
                    event_record["participants"].append({
                        "stId": p.get("stId"),
                        "displayName": p.get("displayName"),
                        "schemaClass": p.get("schemaClass")
                    })
            except Exception:
                pass

            events_out.append(event_record)

        all_records.append({
            "pathway": pathway_record,
            "events": events_out
        })

    with open("data/raw_records.json", "w") as f:
        json.dump(all_records, f, indent=2)

if __name__ == "__main__":
    main()