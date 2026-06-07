from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = []

    for doc in documents:

        text = doc.get("content", "")
        source = doc.get("file", "unknown")

        if not text.strip():
            continue

        for chunk in splitter.split_text(text):

            chunks.append(
                Document(
                    page_content=chunk,
                    metadata={"source": source}
                )
            )

    return chunks