import os
from typing import List

class Settings:
    def __init__(self):
        self.minio_endpoint = os.getenv("MINIO_ENDPOINT", "localhost:9000")
        self.minio_access_key = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
        self.minio_secret_key = os.getenv("MINIO_SECRET_KEY", "minioadmin")
        self.minio_secure = os.getenv("MINIO_SECURE", "false").lower() == "true"
        self.storage_bucket = os.getenv("STORAGE_BUCKET", "data")

        self.vector_db_type = os.getenv("VECTOR_DB_TYPE", "inmemory")
        self.ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "nomic-embed-text")

        self.chunk_size = int(os.getenv("CHUNK_SIZE", "1000"))
        self.chunk_overlap = int(os.getenv("CHUNK_OVERLAP", "200"))
        self.splitter_strategy = os.getenv("SPLITTER_STRATEGY", "semantic").lower()
        if self.splitter_strategy not in ("simple", "semantic"):
            raise ValueError("SPLITTER_STRATEGY must be 'simple' or 'semantic'")

        self.allowed_exts: List[str] = [
            e.strip().lower() for e in os.getenv("ALLOWED_EXTS", ".pdf,.txt,.md,.log").split(",") if e.strip()
        ]
        self.max_file_mb = int(os.getenv("MAX_FILE_MB", "50"))

        self.report_dir = os.getenv("REPORT_DIR", "./reports")
        self.write_report_json = os.getenv("WRITE_REPORT_JSON", "true").lower() == "true"

def get_settings():
    return Settings()