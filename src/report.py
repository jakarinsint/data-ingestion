import json
import os
import time
import statistics
from dataclasses import dataclass, asdict

@dataclass
class RunReport:
    categories: int = 0
    files_total: int = 0
    files_processed: int = 0
    files_skipped_duplicates: int = 0
    files_empty: int = 0
    files_too_large: int = 0
    chunks_created: int = 0
    avg_chunk_length: float = 0.0
    strategy: str = ""
    embedding_model: str = ""
    started_at: float = 0.0
    finished_at: float = 0.0
    duration_sec: float = 0.0

    def finalize(self, chunk_lengths):
        self.finished_at = time.time()
        self.duration_sec = self.finished_at - self.started_at
        if chunk_lengths:
            self.avg_chunk_length = statistics.mean(chunk_lengths)

    def to_dict(self):
        return asdict(self)

def print_report(report: RunReport):
    print("\n=== Ingestion Run Summary ===")
    for k, v in report.to_dict().items():
        print(f"{k}: {v}")

def write_report(report: RunReport, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report.to_dict(), f, indent=2)