import asyncio
from minio import Minio

class MinIOClient:
    def __init__(self, settings):
        self.client = Minio(
            settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=settings.minio_secure,
        )
        self.bucket = settings.minio_bucket

    async def list_category_folders(self):
        def _list_prefixes():
            return [obj.prefix for obj in self.client.list_objects(self.bucket, delimiter="/", recursive=False) if hasattr(obj, "prefix")]
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, _list_prefixes)

    async def list_files(self, prefix):
        def _list():
            return [{"path": obj.object_name} for obj in self.client.list_objects(self.bucket, prefix=prefix, recursive=True)]
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, _list)

    async def download_file(self, file_path):
        import tempfile
        local_path = tempfile.mktemp()
        def _download():
            self.client.fget_object(self.bucket, file_path, local_path)
            return local_path
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, _download)

    async def cleanup(self):
        pass