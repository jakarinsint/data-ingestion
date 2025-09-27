_seen_hashes = set()

def clean_text(text):
    import re
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def deduplicate(text):
    import hashlib
    h = hashlib.sha256(text.encode()).hexdigest()
    if h in _seen_hashes:
        return True
    _seen_hashes.add(h)
    return False