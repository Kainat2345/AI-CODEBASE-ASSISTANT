from langchain_community.vectorstores import FAISS

def load_vector_store(embeddings):

    return FAISS.load_local(
        "vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )


def retrieve_docs(db, query, k=4):

    return db.similarity_search(query, k=k)