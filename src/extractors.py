import aiofiles
from PyPDF2 import PdfReader
from bs4 import BeautifulSoup

class PDFExtractor:
    async def extract(self, file_path):
        def _sync():
            with open(file_path, 'rb') as f:
                reader = PdfReader(f)
                return "\n".join(page.extract_text() for page in reader.pages if page.extract_text())
        import asyncio
        return await asyncio.get_event_loop().run_in_executor(None, _sync)

class TextExtractor:
    async def extract(self, file_path):
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            return (await f.read()).strip()

def get_extractor(file_path):
    ext = file_path.lower().split(".")[-1]
    if ext == "pdf":
        return PDFExtractor()
    elif ext in ["txt", "md", "csv", "log"]:
        return TextExtractor()
    elif ext in ["html", "htm", "xml"]:
        return HTMLExtractor()
    else:
        raise ValueError(f"Unsupported file type: {ext}")