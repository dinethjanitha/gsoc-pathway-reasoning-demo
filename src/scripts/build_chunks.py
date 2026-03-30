import json

def make_url(st_id):
    return f"https://reactome.org/content/detail/{st_id}"

def main():
    with open("data/raw_records.json") as f:
        records = json.load(f)

    out = []

    for rec in records:
        pw = rec["pathway"]

        out.append({
            "chunk_id": f"pathway_{pw['stId']}",
            "node_id": pw["stId"],
            "node_type": "Pathway",
            "pathway_id": pw["stId"],
            "title": pw["displayName"],
            "text": f"Pathway: {pw['displayName']}. Summary: {pw.get('summation','')}",
            "source_url": make_url(pw["stId"])
        })

        for ev in rec["events"]:
            participant_names = [p["displayName"] for p in ev.get("participants", [])[:6]]
            out.append({
                "chunk_id": f"event_{ev['stId']}",
                "node_id": ev["stId"],
                "node_type": ev.get("schemaClass", "Event"),
                "pathway_id": pw["stId"],
                "title": ev["displayName"],
                "text": (
                    f"Pathway: {pw['displayName']}. "
                    f"Event: {ev['displayName']}. "
                    f"Summary: {ev.get('summation','')}. "
                    f"Participants: {', '.join(participant_names)}"
                ),
                "source_url": make_url(ev["stId"])
            })

    with open("data/chunks.jsonl", "w") as f:
        for row in out:
            f.write(json.dumps(row) + "\n")

if __name__ == "__main__":
    main()