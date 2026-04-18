from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl

from api import state
from services.repo_loader import clone_repo, get_code_files, read_files
from services.chunking import chunk_documents
from services.embeddings import generate_embeddings
from services.retrieval import build_faiss_index

router = APIRouter()


class LoadRepoRequest(BaseModel):
    repo_url: str
    force_reload: bool = False


@router.post("/repo/load", summary="Clone, embed and index a GitHub repository")
def load_repo(body: LoadRepoRequest):
    """
    Clones the repository (if not already cloned), chunks all code files,
    generates embeddings, and builds a FAISS index stored in memory.

    - Pass `force_reload: true` to delete the cached index and start fresh.
    - Safe to call multiple times — subsequent calls are no-ops unless force_reload is set.
    """
    repo_url = body.repo_url.rstrip("/")

    if repo_url in state.repo_store and not body.force_reload:
        entry = state.repo_store[repo_url]
        return {
            "status": "already_loaded",
            "repo_url": repo_url,
            "chunks": entry["chunks_count"],
            "message": "Repository is already indexed. Use force_reload=true to re-index.",
        }

    try:
        path = clone_repo(repo_url, force=body.force_reload)
        files = get_code_files(path)

        if not files:
            raise HTTPException(
                status_code=422,
                detail="No supported code files found in the repository.",
            )

        docs = read_files(files)
        chunks = chunk_documents(docs)
        data = generate_embeddings(chunks)
        index = build_faiss_index(data)

        state.repo_store[repo_url] = {
            "index": index,
            "data": data,
            "chunks_count": len(data),
        }

        return {
            "status": "loaded",
            "repo_url": repo_url,
            "files_indexed": len(files),
            "chunks": len(data),
            "message": "Repository indexed successfully.",
        }

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
