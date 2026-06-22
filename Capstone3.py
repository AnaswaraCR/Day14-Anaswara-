architecture_content = """# Architecture — Employee Onboarding Q&A (RAG App)

## Query Flow (Runtime)

[User]
↓ types question in Streamlit UI

[Streamlit App]
↓ checks for injection / unsafe input
↓ embeds question

[Gemini Embedding Model]
↓ query embedding

[ChromaDB Persistent Collection] (stored on disk)
↓ retrieves top 3 relevant chunks

[Streamlit App]
↓ builds prompt (context + question)

[Gemini LLM API] (system prompt: answer only from context)
↓ generates answer

[Streamlit App]
↓ displays answer to user


## Indexing Pipeline (Runs on Document Upload)

[User Uploads Document (PDF/TXT)]
↓

[Text Extractor] (PyPDF2 / text reader)
↓

[Chunking Function]
↓

[Gemini Embedding Model]
↓ generates embeddings

[ChromaDB Collection]
↓ stores chunks + embeddings


## Main Components

- Frontend/UI: Streamlit
- Embedding Model: Gemini Embedding API (text-embedding-004)
- Vector Database: ChromaDB (persistent)
- LLM: Gemini (gemini-1.5-flash)
- Guards: Injection detection
- Logging: Tracks indexing, failures, and blocked inputs


## Data & State

- ChromaDB (disk): stores embeddings + chunks
- Session memory: current query + response
- No long-term user storage


## External Dependencies

- Gemini API (embeddings + generation)
- ChromaDB


## Failure Handling

- Missing API key → app stops
- API failure → error logged
- Injection → blocked
- Retrieval failure → handled safely
"""

with open("ARCHITECTURE.md", "w", encoding="utf-8") as f:
    f.write(architecture_content)

print("✅ ARCHITECTURE.md created successfully!")