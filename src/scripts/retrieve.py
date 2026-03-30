import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

class Retriever:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)
        self.index = faiss.read_index("data/index.faiss")
        with open("data/index_meta.pkl", "rb") as f:
            self.meta = pickle.load(f)
        with open("data/graph.pkl", "rb") as f:
            self.G = pickle.load(f)

        self.by_node = {}
        for m in self.meta:
            self.by_node.setdefault(m["node_id"], []).append(m)

    def semantic_search(self, query, k=4):
        q = self.model.encode([query], normalize_embeddings=True)
        scores, idxs = self.index.search(np.array(q, dtype="float32"), k)
        return [self.meta[i] for i in idxs[0]]

    def expand_graph(self, node_ids, max_neighbors=6):
        expanded = set(node_ids)
        for nid in node_ids:
            if nid in self.G:
                expanded.update(list(self.G.successors(nid))[:max_neighbors])
                expanded.update(list(self.G.predecessors(nid))[:max_neighbors])
        return expanded

    def retrieve(self, query):
        top = self.semantic_search(query, k=4)
        node_ids = [x["node_id"] for x in top]
        expanded = self.expand_graph(node_ids)

        extra = []
        seen = set(x["chunk_id"] for x in top)
        for nid in expanded:
            for c in self.by_node.get(nid, []):
                if c["chunk_id"] not in seen:
                    extra.append(c)
                    seen.add(c["chunk_id"])

        final = top + extra[:6]
        return final