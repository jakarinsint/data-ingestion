import asyncio
from extractors import get_extractor
from cleaning import clean_text, deduplicate
from embeddings import OllamaClient
from vector_db import get_vector_db
from minio_client import MinIOClient
from utils import split_text
from crawler import WebCrawler  # keep if still using crawling

class DataProcessor:
    def __init__(self, settings):
        self.settings = settings
        self.storage = MinIOClient(settings)
        self.embedder = OllamaClient(settings)
        self.vector_db = get_vector_db(settings)

    async def process_all_by_category(self):
        categories = await self.storage.list_category_folders()
        for category in categories:
            files = await self.storage.list_files(prefix=category)
            for f in files:
                await self.process_file(f["path"], category.rstrip("/"))

        if self.settings.web_crawl_seeds and self.settings.web_crawl_depth > 0:
            await self.process_web()

    async def process_file(self, file_path, category):
        try:
            local_path = await self.storage.download_file(file_path)
            extractor = get_extractor(local_path, self.settings.html_depth)
            raw = await extractor.extract(local_path)
            cleaned = clean_text(raw)
            if not cleaned:
                return
            if deduplicate(cleaned):
                return
            chunks = split_text(
                cleaned,
                strategy=self.settings.splitter_strategy,
                chunk_size=self.settings.chunk_size,
                chunk_overlap=self.settings.chunk_overlap
            )
            embeddings = await self.embedder.embed_texts(chunks)
            await self.vector_db.add_documents(
                chunks,
                embeddings,
                {
                    "category": category,
                    "source": file_path,
                    "strategy": self.settings.splitter_strategy
                }
            )
        except Exception as e:
            print(f"Error processing {file_path}: {e}")

    async def process_web(self):
        crawler = WebCrawler(self.settings.web_crawl_seeds, self.settings.web_crawl_depth)
        pages = await crawler.crawl()
        for page in pages:
            text = page["text"]
            if not text or deduplicate(text):
                continue
            chunks = split_text(
                text,
                strategy=self.settings.splitter_strategy,
                chunk_size=self.settings.chunk_size,
                chunk_overlap=self.settings.chunk_overlap
            )
            embeddings = await self.embedder.embed_texts(chunks)
            await self.vector_db.add_documents(
                chunks,
                embeddings,
                {
                    "category": "web",
                    "url": page["url"],
                    "depth": page["depth"],
                    "strategy": self.settings.splitter_strategy
                }
            )

    async def cleanup(self):
        await self.embedder.cleanup()
        await self.vector_db.cleanup()