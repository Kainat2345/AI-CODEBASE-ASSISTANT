🧠 AI Codebase Assistant (RAG-based)

An AI-powered Codebase Q&A system that allows you to clone any GitHub repository and ask natural language questions about the code using Retrieval-Augmented Generation (RAG).

🚀 Features
🔗 Clone any GitHub repository using URL
📂 Automatically loads code files from repo
🧹 Filters relevant programming files
📄 Converts code into LangChain Documents
🤖 Ready for RAG pipeline integration
⚡ Fast and extensible architecture
🏗️ Project Structure
AI-Codebase-Assistant/
│
├── app.py
├── rag_engine.py
├── loader.py
├── utils.py
├── requirements.txt
├── .gitignore
└── README.md
⚙️ How It Works
User provides GitHub repo URL
Repo is cloned locally
Code files are scanned and filtered
Files are converted into Document objects
These documents are used for embeddings + vector DB
LLM answers questions using retrieved context
📦 Installation
1. Clone the repo
git clone https://github.com/your-username/AI-Codebase-Assistant.git
cd AI-Codebase-Assistant
2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3. Install dependencies
pip install -r requirements.txt
▶️ Usage

Run the application:

python app.py

Then enter a GitHub repository URL like:

https://github.com/user/repo-name

Ask questions like:

What does this project do?
Explain authentication flow
How is the API structured?
Where is database logic handled?
🧠 Tech Stack
Python 🐍
GitPython
LangChain
OpenAI / Google Gemini (optional)
FAISS / ChromaDB (for vector search)
Streamlit (optional UI)
📌 File Filtering

Only these file types are processed:

.py, .js, .ts, .jsx, .tsx,
.md, .txt, .json, .html, .css,
.csv
🚫 Ignored Files

Automatically ignored:

cloned_repo/
venv/
__pycache__/
.env
.git/
node_modules/
⚠️ Known Issues
Large repositories may take time to process
Binary files are ignored
Requires API key setup for LLM integration
🔥 Future Improvements
📊 Add vector database (FAISS/Chroma)
💬 Chat UI (Streamlit / React)
⚡ Faster chunking + caching
🧾 Multi-repo support
🌐 Deploy on cloud (Render / HuggingFace)
👩‍💻 Author

Kainat Bashir

⭐ If you like this project

Give it a star ⭐ and contribute!
