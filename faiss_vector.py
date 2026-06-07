from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

def build_vector_db(chunks, embeddings):

    docs = []

    for chunk in chunks:

        docs.append(
            Document(
                page_content=chunk["text"],
                metadata={"source": chunk["source"]}
            )
        )

    db = FAISS.from_documents(docs, embeddings)

    db.save_local("vector_store")

    return db