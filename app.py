"""
app.py — FastAPI entrypoint for the AI Codebase Service.

Start with:
    uvicorn app:app --reload

API Docs:
    http://localhost:8000/docs   (Swagger UI)
    http://localhost:8000/redoc  (ReDoc)
"""

from dotenv import load_dotenv
load_dotenv()  # Load .env before anything else imports os.getenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from api.routes import repo, query, status

app = FastAPI(
    title="AI Codebase Service",
    description=(
        "A RAG-powered API that lets you load any GitHub repository and ask natural-language "
        "questions about its code. Built with FastAPI, FAISS, SentenceTransformers, and Groq LLM."
    ),
    version="1.0.0",
)

# Allow all origins for local development. Restrict in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(repo.router, tags=["Repository"])
app.include_router(query.router, tags=["Query"])
app.include_router(status.router, tags=["Status"])

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", tags=["UI"])
def root():
    return FileResponse("static/index.html")


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
