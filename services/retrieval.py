import faiss
import numpy as np

def build_faiss_index(embedded_data):
    if not embedded_data:
        print("Warning: No data to index. Returning None.")
        return None

    vectors = np.array([item["vector"] for item in embedded_data]).astype("float32")

    if len(vectors.shape) < 2:
        print("Warning: Vectors have incorrect shape. Returning None.")
        return None

    dimension = vectors.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(vectors)

    return index




def search_faiss(query, model, index, embedded_data, top_k=3):
    if index is None or not embedded_data:
        return []

    # Ensure top_k is not larger than the number of items
    top_k = min(top_k, len(embedded_data))
    if top_k == 0:
        return []

    query_vector = model.encode([query], normalize_embeddings=True).astype("float32")

    scores, indices = index.search(query_vector, top_k)

    results = []

    for i in range(top_k):
        idx = indices[0][i]
        score = scores[0][i]

        results.append((score, embedded_data[idx]))

    return results