import ollama

from app.service.Embeddings_service import create_Embedding
from app.service.vector_service import search_documents

def ask_llm(message: str):

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response["message"]["content"]


def ask_rag(question:str):
    query_embedding = create_Embedding(question)
      
    results =search_documents(query_embedding)
    
    documents = results["documents"]
    
    
    context ="\n\n".join(documents[0])
    
    prompt =f"""
    Use the following context to answer the question.

    Context:
    {context}

    Question:
    {question}

    Answer only using the information from the context.
    """
    
    
    return ask_llm(prompt)