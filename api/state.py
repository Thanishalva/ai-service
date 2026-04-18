"""
Shared in-memory state for the API.

repo_store maps a repo_url string to a dict containing:
  - index: faiss.IndexFlatIP  — the built FAISS index
  - data: list[dict]          — embedded chunks with text, file, lines, vector
  - chunks_count: int         — total number of indexed chunks
"""

from typing import Dict, Any

repo_store: Dict[str, Any] = {}

# Tracks the status of repository indexing: "PENDING", "PROCESSING", "COMPLETED", "FAILED"
indexing_status: Dict[str, Dict[str, Any]] = {}
