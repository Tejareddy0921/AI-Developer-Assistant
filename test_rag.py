from app.service.Embeddings_service import create_Embedding
from app.service.vector_service import add_document, search_documents


text = """
FastAPI is a modern Python web framework.
It can be used to build REST APIs.
"""


# Create embedding for document
embedding = create_Embedding(text)


# Store document in ChromaDB
add_document(
    document_id="doc1",
    text=text,
    embedding=embedding,
    metadata={
        "filename": "fastapi.txt"
    }
)

print("Document stored successfully!")


# Search
query = "What is FastAPI?"

query_embedding = create_Embedding(query)

results = search_documents(query_embedding)


print("\nSearch results:")
print(results["documents"])
