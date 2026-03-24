from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def create_vector_store():
    print("🔄 Creating FAISS vector database...")

    # Load FAQ text
    with open("data/faqs.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # 🔥 Split FAQs properly (each Q&A pair separated by blank line)
    faq_blocks = text.strip().split("\n\n")

    documents = []
    for block in faq_blocks:
        documents.append(block)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create FAISS vector store
    vectorstore = FAISS.from_texts(documents, embeddings)

    # Save vector index
    vectorstore.save_local("faiss_index")

    print("✅ FAISS vector database created successfully!")


# Run script directly
if __name__ == "__main__":
    create_vector_store()