# AI Codebase Service

A RAG-powered (Retrieval-Augmented Generation) assistant that allows you to chat with any GitHub repository. This service clones a repository, chunks the code, generates embeddings using SentenceTransformers, and stores them in a FAISS index for fast semantic retrieval.

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- [Groq API Key](https://console.groq.com/keys) (for the LLM)

### 2. Setup Environment
Clone this repository and create a virtual environment:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
Create a `.env` file in the root directory (or update the existing one):
```env
GROQ_API_KEY=your_groq_api_key_here
DEFAULT_TOP_K=10
```

### 5. Launch the Application
Start the FastAPI server:
```bash
uvicorn app:app --reload
```

The application will be available at:
- **Frontend UI**: [http://localhost:8000](http://localhost:8000)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 🛠️ Tech Stack
- **Backend**: FastAPI
- **Embeddings**: SentenceTransformers (`all-MiniLM-L6-v2`)
- **Vector Store**: FAISS
- **LLM**: Groq (Llama 3 70B)
- **Frontend**: Vanilla JS, HTML, CSS (Glassmorphism design)

## 📂 Project Structure
- `/api`: FastAPI routes and global state.
- `/services`: Core logic for repository loading, chunking, embeddings, and LLM interaction.
- `/static`: Frontend assets (HTML, CSS, JS).
- `/util`: Helper functions for prompt building.
- `main.py`: CLI-based entry point for testing.
- `app.py`: Main FastAPI entry point.
