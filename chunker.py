def chunk_pages(pages, max_chars=600):
    """
    pages: [{ page: int, text: str }]
    returns: list of chunks
    """
    chunks = []
    chunk_id = 0

    for page in pages:
        paragraphs = [p.strip() for p in page["text"].split("\n") if p.strip()]

        current_chunk = ""

        for para in paragraphs:
            # If adding paragraph exceeds size, flush chunk
            if len(current_chunk) + len(para) > max_chars:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page["page"],
                    "content": current_chunk.strip()
                })
                chunk_id += 1
                current_chunk = para + " "
            else:
                current_chunk += para + " "

        # Flush remaining chunk
        if current_chunk.strip():
            chunks.append({
                "chunk_id": chunk_id,
                "page": page["page"],
                "content": current_chunk.strip()
            })
            chunk_id += 1

    return chunks
