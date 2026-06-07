import os
import shutil
from git import Repo


def clone_repo(repo_url):
    repo_path = "cloned_repo"

    # safer delete (handles git lock issues)
    if os.path.exists(repo_path):
        try:
            shutil.rmtree(repo_path)
        except Exception:
            # force remove hidden git locks
            import subprocess
            subprocess.call(f'rm -rf {repo_path}', shell=True)

    # fresh clone
    Repo.clone_from(repo_url, repo_path)

    return repo_path

def load_code_files(repo_path):
    docs = []

    for root, dirs, files in os.walk(repo_path):

        # skip hidden folders
        dirs[:] = [d for d in dirs if not d.startswith(".")]

        for file in files:

            if file.endswith((".py", ".md", ".txt", ".json")):

                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    docs.append({
                        "file": file_path,
                        "content": content
                    })

                except Exception as e:
                    print("Error reading:", file_path, e)

    print("TOTAL DOCS:", len(docs))
    return docs