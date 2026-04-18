_model = None

def get_model():
    """Lazily loads and returns the SentenceTransformer model."""
    global _model
    if _model is None:
        print("Loading SentenceTransformer model (this may take a few seconds)...")
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

# Module-level property-like access for external imports
def __getattr__(name):
    if name == "model":
        return get_model()
    raise AttributeError(f"module {__name__} has no attribute {name}")

def generate_embeddings(chunks):
    texts = [chunk["text"] for chunk in chunks]

    vectors = get_model().encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    embedded_data = []

    for chunk, vector in zip(chunks, vectors):
        embedded_data.append({
            "vector": vector.tolist(),
            "text": chunk["text"],
            "file": chunk["file"],
            "start_line": chunk["start_line"],
            "end_line": chunk["end_line"]
        })

    return embedded_data