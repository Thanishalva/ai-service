from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

from api import state
from services.retrieval import search_faiss
from services.embeddings import model
from util.prompt_builder import build_context, build_prompt
from services.llm import ask_llm

router = APIRouter()

DEFAULT_TOP_K = int(os.getenv("DEFAULT_TOP_K", "10"))


class QueryRequest(BaseModel):
    repo_url: str
    question: str


class SourceChunk(BaseModel):
    file: str
    start_line: int
    end_line: int
    score: float


class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceChunk]


@router.post("/repo/query", response_model=QueryResponse, summary="Ask a question about an indexed repository")
def query_repo(body: QueryRequest):
    """
    Searches the pre-built FAISS index for the given repository and returns
    an LLM-generated answer along with the source code chunks that were used.

    Requires the repository to be loaded first via `POST /repo/load`.
    """
    repo_url = body.repo_url.rstrip("/")

    if repo_url not in state.repo_store:
        raise HTTPException(
            status_code=404,
            detail=f"Repository '{repo_url}' is not loaded. Call POST /repo/load first.",
        )

    if not body.question.strip():
        raise HTTPException(status_code=422, detail="Question must not be empty.")

    entry = state.repo_store[repo_url]

    try:
        results = search_faiss(
            body.question, model, entry["index"], entry["data"], top_k=DEFAULT_TOP_K
        )
        context = build_context(results)
        prompt = build_prompt(body.question, context)
        answer = ask_llm(prompt)

        sources = [
            SourceChunk(
                file=chunk["file"],
                start_line=chunk["start_line"],
                end_line=chunk["end_line"],
                score=round(float(score), 4),
            )
            for score, chunk in results
        ]

        return QueryResponse(answer=answer, sources=sources)

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
