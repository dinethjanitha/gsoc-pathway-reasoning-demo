import json
import pickle
import networkx as nx

def main():
    with open("data/raw_records.json") as f:
        records = json.load(f)

    G = nx.DiGraph()

    for rec in records:
        pw = rec["pathway"]
        G.add_node(
            pw["stId"],
            label=pw["displayName"],
            type="Pathway",
            summary=pw.get("summation", "")
        )

        prev_event_id = None

        for ev in rec["events"]:
            G.add_node(
                ev["stId"],
                label=ev["displayName"],
                type=ev.get("schemaClass", "Event"),
                summary=ev.get("summation", "")
            )
            G.add_edge(pw["stId"], ev["stId"], rel="contains")

            if prev_event_id:
                G.add_edge(prev_event_id, ev["stId"], rel="next_step")
            prev_event_id = ev["stId"]

            for p in ev.get("participants", []):
                pid = p.get("stId") or p["displayName"]
                G.add_node(
                    pid,
                    label=p["displayName"],
                    type=p.get("schemaClass", "PhysicalEntity")
                )
                G.add_edge(ev["stId"], pid, rel="participates")

    with open("data/graph.pkl", "wb") as f:
        pickle.dump(G, f)

if __name__ == "__main__":
    main()