from fastapi import APIRouter
from api import state

router = APIRouter()


@router.get("/repo/status", summary="Check whether a repository has been indexed")
def repo_status(repo_url: str):
    """
    Returns whether the given repository URL has been loaded and indexed.
    Use this to check readiness before sending queries.

    - `loaded: true`  → safe to call `POST /repo/query`
    - `loaded: false` → call `POST /repo/load` first
    """
    repo_url = repo_url.rstrip("/")
    entry = state.repo_store.get(repo_url)

    if entry:
        return {
            "repo_url": repo_url,
            "loaded": True,
            "chunks": entry["chunks_count"],
        }

    return {
        "repo_url": repo_url,
        "loaded": False,
        "chunks": 0,
    }


@router.get("/repos", summary="List all currently loaded repositories")
def list_repos():
    """
    Returns a list of all repositories that are currently indexed in memory.
    """
    return {
        "loaded_repos": [
            {"repo_url": url, "chunks": entry["chunks_count"]}
            for url, entry in state.repo_store.items()
        ]
    }
