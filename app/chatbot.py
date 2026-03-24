from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load embeddings once
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS once
db = FAISS.load_local(
    "faiss_index",   # ✅ correct path
    embeddings,
    allow_dangerous_deserialization=True
)


def get_answer(query):
    docs = db.similarity_search(query, k=1)

    if docs:
        result = docs[0].page_content
        
        # Split question and answer
        parts = result.split("\n", 1)
        
        if len(parts) > 1:
            return parts[1].strip()
        else:
            return result.strip()

    else:
        return "Sorry, I couldn't find an answer for that question."