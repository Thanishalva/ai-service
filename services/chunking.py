def chunk_documents(documents):
    chunks = []
    max_chunk_size = 40  # max lines per chunk

    for doc in documents:
        file_path = doc["file_path"]
        content = doc["content"]

        temp = file_path.split("\\repos\\")
        file_relative_path = temp[1]

        lines = content.split("\n")

        current_chunk = []
        start_line = 0

        for i, line in enumerate(lines):
            stripped = line.strip()

            # Heuristics for "logical boundaries"
            is_boundary = (
                stripped.startswith(("def ", "class ", "function ", "public ", "private ", "void ", "int ", "if ", "for ", "while ")) or
                stripped.endswith("{") or
                stripped == ""
            )

            # If chunk is big OR new logical block starts → split
            if (len(current_chunk) >= max_chunk_size) or (is_boundary and len(current_chunk) > 10):
                chunks.append({
                    "text": "\n".join(current_chunk),
                    "file": file_relative_path,
                    "start_line": start_line + 1,
                    "end_line": i
                })
                current_chunk = []
                start_line = i

            current_chunk.append(line)

        # last chunk
        if current_chunk:
            chunks.append({
                "text": "\n".join(current_chunk),
                "file": file_relative_path,
                "start_line": start_line + 1,
                "end_line": len(lines)
            })

    return chunks
