from app.retrieval.search import retrieve_context

def generate_answer(question: str):
    context = retrieve_context(question)
    return {
        "question": question,
        "answer": "Generated answer will be returned here after Azure OpenAI integration.",
        "sources": [item["source"] for item in context]
    }
