import chromadb
from datetime import datetime

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="customer_memory"
)

def store_memory(user_id: str, summary: str, conversation_id: str):
    collection.add(
        documents=[summary],
        metadatas=[{
            "user_id": user_id,
            "timestamp": datetime.utcnow().isoformat()
        }],
        ids=[conversation_id]
    )

def retrieve_memory(query: str, n_results: int = 3):
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results
