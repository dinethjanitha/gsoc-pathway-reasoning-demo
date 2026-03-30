# Reactome Graph-aware RAG Demo

A proof-of-concept demonstration for **grounded pathway Q&A** using Reactome biological pathway data combined with Large Language Models (LLMs). This system retrieves relevant pathway evidence and uses LLM reasoning to answer biological questions accurately.

## 🎯 Project Overview

This demo showcases:
- **Graph-aware Retrieval-Augmented Generation (RAG)**: Combines knowledge graph structure with semantic search
- **Reactome Integration**: Real biological pathway data from the Reactome database
- **LLM-powered Q&A**: Uses OpenRouter API (GPT-4o-mini) for reasoning over curated evidence
- **Evidence Grounding**: All answers are backed by actual Reactome sources with citations

**Perfect for**: GSOC project demonstrations, biological information retrieval, pathway reasoning systems

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (3.10+ recommended)
- Git
- An OpenRouter API key ([get one free](https://openrouter.ai/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/dinethjanitha/gsoc-pathway-reasoning-demo.git
   cd pathwayReasoning/gsoc
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   
   # macOS/Linux
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r src/requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cd src
   # Create .env file
   echo OPENROUTER_API_KEY=your_api_key_here > .env
   ```
   
   Or manually create `src/.env`:
   ```
   OPENROUTER_API_KEY=sk-xxx...
   ```

5. **Run the demo**
   ```bash
   streamlit run app.py
   ```
   
   The app will open at `http://localhost:8501`

## Project Structure

```text
gsoc/
|-- .git/                        # Git metadata
|-- .gitignore                   # Root ignore rules
|-- .venv/                       # Local virtual environment
|   `-- .gitignore               # Keeps .venv folder tracked, ignores contents
|-- README.md                    # Project documentation
`-- src/
    |-- app.py                   # Main Streamlit application
    |-- requirements.txt         # Python dependencies
    |-- data/
    |   `-- seed_ids.json        # Seed Reactome pathway IDs for demo data pull
    |-- scripts/
    |   |-- answer.py            # Run grounded Q&A over retrieved contexts
    |   |-- build_chunks.py      # Create retrieval chunks from raw Reactome records
    |   |-- build_graph.py       # Construct pathway graph structure
    |   |-- build_index.py       # Build FAISS vector index from chunk embeddings
    |   |-- fetch_reactome_data.py  # Fetch raw pathway/event data from Reactome
    |   `-- retrieve.py          # Retrieve top-k evidence for a query
    `-- util/
        |-- llm.py               # OpenRouter LLM client wrapper
        `-- reactome_api.py      # Reactome REST API helper functions
```

### Generated During Pipeline Runs

The following files are created after running data/index build steps and are git-ignored:

- `src/data/raw_records.json`
- `src/data/chunks.jsonl`
- `src/data/graph.pkl`
- `src/data/index.faiss`
- `src/data/index_meta.pkl`

## Usage

### Via Web Interface (Recommended)

1. Start the app: `streamlit run app.py`
2. Type your question in the text input
3. Click **"Run"** to get an answer
4. View retrieved evidence with links to Reactome

### Example Questions

```
- "Summarize the apoptosis pathway."
- "What happens after EGFR activation?"
- "What role does TP53 play in apoptosis?"
```

### Programmatic Usage

```python
from scripts.answer import run_query

question = "What role does TP53 play in apoptosis?"
answer, contexts = run_query(question)

print("Answer:", answer)
print("Evidence retrieved:", len(contexts))
for ctx in contexts:
    print(f"- {ctx['title']}: {ctx['source_url']}")
```

## 🏗️ How It Works

1. **Data Fetching** (`fetch_reactome_data.py`)
   - Retrieves pathway and event data from Reactome API
   - Extracts descriptions and participating entities

2. **Chunking** (`build_chunks.py`)
   - Converts raw pathway data into retrievable text chunks
   - Preserves entity relationships and metadata

3. **Graph Building** (`build_graph.py`)
   - Constructs a NetworkX knowledge graph from pathways
   - Represents hierarchies: Pathway → Events → Participants

4. **Indexing** (`build_index.py`)
   - Embeds chunks using `sentence-transformers`
   - Stores vectors in FAISS for fast similarity search

5. **Retrieval** (`retrieve.py`)
   - Semantic search over embedded chunks
   - Graph-aware ranking for highly relevant results

6. **Answer Generation** (`answer.py`)
   - Retrieves top-k relevant contexts
   - Sends to LLM with system prompt for grounded reasoning
   - Returns evidence-backed answer with citations

## 📋 Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web interface |
| `sentence-transformers` | Semantic embeddings |
| `faiss-cpu` | Vector search index |
| `networkx` | Knowledge graph representation |
| `requests` | HTTP client for Reactome API |
| `python-dotenv` | Environment variable management |
| `openai` | OpenRouter API client |
| `pandas`, `numpy` | Data processing |
| `tqdm` | Progress bars |

## 🔐 API Keys & Security

### Getting an OpenRouter API Key

1. Visit [openrouter.ai](https://openrouter.ai/)
2. Sign up / Log in
3. Go to **API Keys** section
4. Create a new API key
5. Add to `src/.env`: `OPENROUTER_API_KEY=sk-xxx...`

### Security Best Practices

- ✅ **NEVER** commit `.env` files (already in `.gitignore`)
- ✅ Use environment variables for secrets
- ✅ Rotate API keys regularly
- ✅ Monitor API usage on OpenRouter dashboard

## 🛠️ Data Pipeline

To rebuild the demo dataset from scratch:

```bash
cd src

# 1. Fetch Reactome data
python scripts/fetch_reactome_data.py

# 2. Build text chunks
python scripts/build_chunks.py

# 3. Construct knowledge graph
python scripts/build_graph.py

# 4. Create FAISS index
python scripts/build_index.py
```

> **Note**: This requires internet access to Reactome API and takes ~5-10 minutes for the demo subset.

## 📊 Performance Notes

- **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2` (~22M params, fast)
- **Vector Search**: FAISS-CPU (instant lookups)
- **LLM**: GPT-4o-mini via OpenRouter (~50ms per query)
- **Typical latency**: 1-3 seconds per question

## 🐛 Troubleshooting

### `ModuleNotFoundError: No module named 'scripts'`
- Solution: Run `streamlit run app.py` from inside `src/` directory

### `AttributeError: 'int' object has no attribute 'get'`
- Solution: Ensure you're using the latest `scripts/fetch_reactome_data.py`

### FAISS index not found
- Solution: Run `python scripts/build_index.py` to create indices

### API key errors
- Solution: Check `src/.env` has correct `OPENROUTER_API_KEY` format

## 📚 References

- [Reactome Database](https://reactome.org/)
- [OpenRouter API Docs](https://openrouter.ai/docs)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [Sentence Transformers](https://www.sbert.net/)

## 📄 License

This project is part of the GSOC initiative. See the main project repository for license details.

## 🤝 Contributing

Found a bug? Want to improve the demo?
1. Create a branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m "Add feature"`
3. Push: `git push origin feature/your-feature`
4. Open a pull request

## 📧 Support

For issues or questions:
- Check the troubleshooting section above
- Review the code comments in `src/` for implementation details
- Consult Reactome and OpenRouter documentation

---

**Ready to explore biological pathways with AI?** 🧬

Run `streamlit run app.py` and start asking questions!

