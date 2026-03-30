import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def load_chunks():
    rows = []
    with open("data/chunks.jsonl") as f:
        for line in f:
            rows.append(json.loads(line))
    return rows

def main():
    chunks = load_chunks()
    texts = [c["text"] for c in chunks]

    model = SentenceTransformer(MODEL_NAME)
    embs = model.encode(texts, normalize_embeddings=True)

    index = faiss.IndexFlatIP(embs.shape[1])
    index.add(np.array(embs, dtype="float32"))

    with open("data/index_meta.pkl", "wb") as f:
        pickle.dump(chunks, f)
    faiss.write_index(index, "data/index.faiss")

if __name__ == "__main__":
    main()