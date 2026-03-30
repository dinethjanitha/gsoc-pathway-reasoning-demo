import requests

BASE = "https://reactome.org/ContentService/data"

def get_json(url: str):
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    return r.json()

def query_object(st_id: str):
    return get_json(f"{BASE}/query/{st_id}")

def get_contained_events(st_id: str):
    return get_json(f"{BASE}/pathway/{st_id}/containedEvents")

def get_participating_entities(event_id: str):
    return get_json(f"{BASE}/event/{event_id}/participatingPhysicalEntities")