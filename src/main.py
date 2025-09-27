import asyncio
from config import get_settings
from processor import DataProcessor

async def main():
    settings = get_settings()
    processor = DataProcessor(settings)
    await processor.process_all_by_category()
    await processor.cleanup()

if __name__ == "__main__":
    asyncio.run(main())