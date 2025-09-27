import re
from typing import List

_SENTENCE_REGEX = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")

def split_sentences(text: str) -> List[str]:
    sentences = _SENTENCE_REGEX.split(text.strip())
    return [s.strip() for s in sentences if s.strip()]

def split_simple(text: str, chunk_size: int, overlap: int) -> List[str]:
    if chunk_size <= 0:
        return [text]
    stride = max(1, chunk_size - max(overlap, 0))
    chunks = []
    i = 0
    L = len(text)
    while i < L:
        chunk = text[i:i + chunk_size]
        if not chunk:
            break
        chunks.append(chunk.strip())
        if i + chunk_size >= L:
            break
        i += stride
    return chunks

def split_semantic(text: str, chunk_size: int) -> List[str]:
    import re as _re
    paragraphs = [p.strip() for p in _re.split(r"\n\s*\n", text) if p.strip()]
    if not paragraphs:
        paragraphs = [text.strip()]
    chunks = []
    for para in paragraphs:
        if len(para) <= chunk_size:
            chunks.append(para)
            continue
        sentences = split_sentences(para)
        if not sentences:
            for i in range(0, len(para), chunk_size):
                chunks.append(para[i:i + chunk_size].strip())
            continue
        buf = ""
        for s in sentences:
            if len(s) > chunk_size:
                if buf:
                    chunks.append(buf.strip())
                    buf = ""
                for i in range(0, len(s), chunk_size):
                    chunks.append(s[i:i + chunk_size].strip())
                continue
            if not buf:
                buf = s
            elif len(buf) + len(s) + 1 <= chunk_size:
                buf = f"{buf} {s}"
            else:
                chunks.append(buf.strip())
                buf = s
        if buf:
            chunks.append(buf.strip())
    return chunks

def split_text(text: str, strategy: str, chunk_size: int, overlap: int) -> List[str]:
    if strategy == "semantic":
        return split_semantic(text, chunk_size)
    return split_simple(text, chunk_size, overlap)