import os
import streamlit as st

from github_loader import clone_repo
from code_parser import load_code_files
from chunker import create_chunks
from embeddings import get_embeddings
from chroma_vector import build_vector_db
from retriever import retrieve_docs
from rag_engine import get_llm, generate_answer


# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="AI Codebase Assistant", layout="wide")
st.title("🧠 AI Codebase Assistant")


# =========================
# SESSION STATE
# =========================
if "db" not in st.session_state:
    st.session_state["db"] = None

if "repo_path" not in st.session_state:
    st.session_state["repo_path"] = None


# =========================
# INPUTS
# =========================
repo_url = st.text_input("GitHub Repository URL")
question = st.text_input("Ask a question about the repo")


# =========================
# PROCESS REPOSITORY
# =========================
if st.button("Process Repository"):

    if not repo_url:
        st.warning("Please enter a GitHub repository URL")
        st.stop()

    try:
        # Clone Repository
        path = clone_repo(repo_url)
        st.session_state["repo_path"] = path

        st.info("Loading repository files...")

        st.write("📂 PATH:", path)
        st.write("📂 EXISTS:", os.path.exists(path))

        # ================= DEBUG =================
        st.write("=== DEBUG FILES ===")

        for root, dirs, files in os.walk(path):
            st.write("ROOT:", root)
            st.write("FILES:", files)

        # ================= LOAD DOCS =================
        docs = load_code_files(path)

        st.write("📄 DOCS FOUND:", len(docs))

        if len(docs) == 0:
            st.error("❌ No files found in repository.")
            st.stop()

        # ================= CHUNKS =================
        chunks = create_chunks(docs)

        st.write("🧩 CHUNKS CREATED:", len(chunks))

        if len(chunks) == 0:
            st.error("❌ No chunks created.")
            st.stop()

        # ================= EMBEDDINGS =================
        embeddings = get_embeddings()

        # ================= VECTOR DB =================
        db = build_vector_db(chunks, embeddings)

        st.session_state["db"] = db

        st.success("✅ Repository processed successfully!")

    except Exception as e:
        st.error(f"❌ Error: {e}")


# =========================
# ASK QUESTIONS
# =========================
if question:

    if st.session_state["db"] is None:
        st.warning("⚠️ Please process a repository first.")
        st.stop()

    try:
        docs = retrieve_docs(
            question,
            st.session_state["db"]
        )

        llm = get_llm()

        answer = generate_answer(
            llm=llm,
            question=question,
            docs=docs
        )

        st.subheader("💡 Answer")
        st.write(answer)

    except Exception as e:
        st.error(f"❌ Error generating answer: {e}")