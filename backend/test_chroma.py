import chromadb
from chromadb.config import Settings
import os

try:
    print("Initializing ChromaDB...")
    client = chromadb.PersistentClient(
        path="./test_data",
        settings=Settings(anonymized_telemetry=False, allow_reset=True)
    )
    print("Getting or creating collection...")
    collection = client.get_or_create_collection(name="test")
    print(f"Collection count: {collection.count()}")
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
