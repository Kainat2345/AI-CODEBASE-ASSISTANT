import os
import shutil
from git import Repo
from langchain_core.documents import Document

ALLOWED_EXTENSIONS = (
    ".py", ".js", ".ts", ".jsx", ".tsx",
    ".md", ".txt", ".json", ".html", ".css",
    ".csv"
)

def clone_repo(repo_url):
    repo_path = "cloned_repo"

    if os.path.exists(repo_path):
        shutil.rmtree(repo_path, ignore_errors=True)

    Repo.clone_from(repo_url, repo_path)
    return repo_path


def load_code_files(repo_path):
    docs = []

    for root, dirs, files in os.walk(repo_path):

        # skip heavy/irrelevant folders
        if ".git" in root or "node_modules" in root or ".venv" in root:
            continue

        for file in files:
            if file.startswith("."):
                continue

            if file.lower().endswith(ALLOWED_EXTENSIONS):
                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()

                    docs.append(
                        Document(
                            page_content=content,
                            metadata={"source": file_path}
                        )
                    )

                except Exception as e:
                    print(f"Error reading {file_path}: {e}")

    print("TOTAL DOCS LOADED:", len(docs))
    return docs