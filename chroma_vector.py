from langchain_community.vectorstores import Chroma

def build_vector_db(docs, embeddings):
    db = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory="chroma_db"
    )
    return db