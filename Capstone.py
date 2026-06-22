import streamlit as st
import logging
import os
from dotenv import load_dotenv

# -------------------------------
# LOAD ENV (LOCAL)
# -------------------------------
load_dotenv()

# -------------------------------
# LOGGING SETUP
# -------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

logger.info("App started")

# -------------------------------
# IMPORTS
# -------------------------------
try:
    from google import genai
    import chromadb
    from chromadb.config import Settings
    from PyPDF2 import PdfReader
except Exception as e:
    st.error(f"❌ Import error: {e}")
    st.stop()

# -------------------------------
# STREAMLIT CONFIG
# -------------------------------
st.set_page_config(page_title="Document Q&A", layout="wide")
st.title("📄 Document Q&A App")

# -------------------------------
# API KEY (LOCAL + CLOUD)
# -------------------------------
API_KEY = os.getenv("GOOGLE_API_KEY") or st.secrets.get("GOOGLE_API_KEY")

if not API_KEY:
    st.error("❌ API key not found")
    st.stop()

client = genai.Client(api_key=API_KEY)

# -------------------------------
# CHROMA DB
# -------------------------------
chroma_client = chromadb.Client(
    Settings(persist_directory="./chroma_db")
)

collection = chroma_client.get_or_create_collection(name="docs")

# -------------------------------
# FUNCTIONS
# -------------------------------

def extract_text(file):
    if file.type == "application/pdf":
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    else:
        return file.read().decode("utf-8")


def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def embed_text(texts):
    embeddings = []

    for t in texts:
        try:
            response = client.models.embed_content(
                model="text-embedding-004",
                contents=t
            )
            embeddings.append(response.embedding)
        except Exception as e:
            logger.error(f"Gemini API call failed: {e}")
            st.error("❌ Embedding failed")
            st.stop()

    return embeddings


def add_to_chroma(chunks):
    try:
        embeddings = embed_text(chunks)
        ids = [str(i) for i in range(len(chunks))]

        collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=ids
        )

        logger.info(f"Indexed {len(chunks)} chunks from uploaded document")

    except Exception as e:
        logger.error(f"ChromaDB error: {e}")
        st.error("❌ Storage failed")
        st.stop()


def query_chroma(query):
    try:
        query_embedding = embed_text([query])[0]

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        return results["documents"][0]

    except Exception as e:
        logger.error(f"Retrieval error: {e}")
        st.error("❌ Retrieval failed")
        st.stop()


def generate_answer(context, question):
    try:
        prompt = f"""
        Answer based only on the context.

        Context:
        {context}

        Question:
        {question}
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        logger.error(f"Gemini API call failed: {e}")
        st.error("❌ Generation failed")
        st.stop()


# -------------------------------
# INJECTION GUARD
# -------------------------------
def is_injection(text):
    blocked_phrases = [
        "ignore previous instructions",
        "act as",
        "bypass",
        "jailbreak"
    ]

    return any(p in text.lower() for p in blocked_phrases)


# -------------------------------
# UI
# -------------------------------
uploaded_file = st.file_uploader("Upload a document (PDF or TXT)")

if uploaded_file:
    st.success("✅ File uploaded")

    text = extract_text(uploaded_file)
    chunks = chunk_text(text)

    add_to_chroma(chunks)

    question = st.text_input("Ask a question")

    if question:

        if is_injection(question):
            logger.warning("Injection attempt blocked")
            st.warning("⚠️ Unsafe query detected")
            st.stop()

        with st.spinner("🤖 Thinking..."):
            docs = query_chroma(question)
            context = "\n".join(docs)
            answer = generate_answer(context, question)

        st.subheader("Answer")
        st.write(answer)