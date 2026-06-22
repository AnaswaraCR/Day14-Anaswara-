spec_content = """# Capstone Spec — Employee Onboarding Q&A (RAG App)

## What it does  
This is a web-based Document Q&A application that allows users to upload internal company documents (PDF or TXT) and ask natural-language questions about them. The system retrieves relevant information from the uploaded content and generates answers grounded strictly in that context. The goal is to reduce the time spent searching through multiple documents by providing direct, accurate responses. The app also includes basic guardrails such as injection detection and error handling to ensure safe and reliable usage.

## Who it's for  
This app is designed for new employees in a company who need quick access to onboarding materials, internal policies, and technical setup guides. Instead of manually searching through multiple documents or knowledge bases, users can ask questions and get immediate answers. It is especially useful for teams with large or frequently updated documentation. It can also be extended for use by HR teams or internal support staff.

## How it works  
1. The user uploads a document (PDF or TXT) through a Streamlit interface.  
2. The document is processed, split into chunks, and converted into embeddings using an embedding model.  
3. The embeddings are stored in a persistent ChromaDB vector database.  
4. When a user asks a question, it is embedded and matched against the most relevant stored chunks.  
5. The retrieved context is sent to a language model (Gemini) to generate a grounded answer.  
6. The response is displayed to the user, with safeguards ensuring only safe and relevant queries are processed.

## Architecture Overview  
The system consists of a Streamlit-based UI, an embedding model (Gemini embedding API), a ChromaDB vector store, and a language model (Gemini for response generation). The data flow starts with document ingestion, followed by chunking and embedding, then storage in the vector database. At query time, the question flows through embedding → retrieval → generation → response display. External dependencies include the Gemini API for embeddings and generation, and ChromaDB for vector storage. Application state is partially stored in memory (current session) and persistently in the ChromaDB directory.

## Out of scope  
- No support for file formats other than PDF and TXT  
- No user authentication or multi-user management  
- No long-term conversation memory or chat history  
- No editing or updating documents through the app  
- Not optimized for large-scale enterprise deployment or real-time collaboration  
"""

with open("SPEC.md", "w", encoding="utf-8") as f:
    f.write(spec_content)

print("✅ SPEC.md file created successfully!")