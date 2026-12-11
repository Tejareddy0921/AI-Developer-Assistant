import chromadb


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="documents"
)


def add_document(
    document_id: str,
    text: str,
    embedding: list,
    metadata: dict
):

    collection.add(
        ids=[document_id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[metadata]
    )


def search_documents(
    query_embedding: list,
    top_k: int = 3
):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results