import httpx

class OllamaClient:
    def __init__(self, settings):
        self.host = settings.ollama_host
        self.model = settings.ollama_model

    async def embed_texts(self, texts):
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self.host}/api/embeddings",
                json={"model": self.model, "prompt": texts},
                timeout=60,
            )
            resp.raise_for_status()
            data = resp.json()
        return data.get("embeddings", [])

    async def cleanup(self):
        pass