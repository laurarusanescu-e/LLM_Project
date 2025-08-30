# rag_chatbot.py
import os, json
import chromadb
from chromadb.config import Settings
from dotenv import load_dotenv
load_dotenv()

from tools import get_summary_by_title

# ---- Embeddings: OpenAI (if key present) or sentence-transformers fallback ----
USE_OPENAI = False
openai_client = None
if os.getenv("OPENAI_API_KEY"):
    try:
        from openai import OpenAI
        openai_client = OpenAI()
        USE_OPENAI = True
    except Exception:
        USE_OPENAI = False

if not USE_OPENAI:
    from sentence_transformers import SentenceTransformer
    st_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_texts(texts):
    if USE_OPENAI:
        # text-embedding-3-small is lightweight & good for this use case
        vecs = []
        for t in texts:
            emb = openai_client.embeddings.create(
                model="text-embedding-3-small",
                input=t
            )
            vecs.append(emb.data[0].embedding)
        return vecs
    # Fallback offline
    return st_model.encode(texts).tolist()

# ---- Load summaries ----
with open("book_summaries.json", "r", encoding="utf-8") as f:
    summaries = json.load(f)

# ---- Init Chroma ----
# In-memory is fine for the assignment; switch to PersistentClient(path="./chroma_store") if you want persistence
client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection("books")

# ---- (Re)index with explicit embeddings ----
# Clear if already has items (avoid duplicates on re-runs)
if collection.count() > 0:
    existing = collection.get()
    if existing and existing.get("ids"):
        collection.delete(ids=existing["ids"])

titles = list(summaries.keys())
docs = [summaries[t] for t in titles]
ids = [f"book-{i}" for i in range(len(titles))]
metas = [{"title": t} for t in titles]
embs = embed_texts(docs)

collection.add(ids=ids, documents=docs, metadatas=metas, embeddings=embs)

def chatbot():
    print("Smart Librarian 🤖. Ask me for book recommendations! (type 'exit' to quit)")
    while True:
        query = input("\nYou: ").strip()
        if query.lower() in ("quit", "exit"):
            break
        if not query:
            continue

        q_emb = embed_texts([query])[0]
        results = collection.query(query_embeddings=[q_emb], n_results=1)

        if not results["metadatas"] or not results["metadatas"][0]:
            print("🤖 I couldn't find a match. Try rephrasing.")
            continue

        title = results["metadatas"][0][0]["title"]
        print(f"\n🤖 I recommend: {title}")
        print(get_summary_by_title(title))

if __name__ == "__main__":
    chatbot()
