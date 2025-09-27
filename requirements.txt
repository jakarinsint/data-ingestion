class ChromaDB:
    def __init__(self, settings):
        pass  # connect as needed

    async def add_documents(self, texts, embeddings, metadata):
        # Dummy implementation
        print(f"Storing {len(texts)} chunks to ChromaDB with metadata {metadata}")

    async def cleanup(self):
        pass

def get_vector_db(settings):
    # Only ChromaDB for simplicity
    return ChromaDB(settings)