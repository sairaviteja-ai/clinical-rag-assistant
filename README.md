AI-Powered Clinical Knowledge Assistant
A portfolio-ready Retrieval-Augmented Generation (RAG) application for searching clinical guidelines, medical policies, and healthcare documentation using natural language.
Problem
Healthcare teams often need to search large collections of policy and clinical documents. Keyword search can be slow and may miss context.
Solution
This project implements a RAG workflow that:
Ingests PDF/text documents
Chunks and cleans content
Generates embeddings
Stores vectors for semantic retrieval
Retrieves relevant context
Uses an LLM to generate grounded answers
Returns source metadata with the response
Architecture
User → FastAPI → Query Processing → Vector Search → Retrieved Context → Azure OpenAI → Response
Document Source → Ingestion → Chunking → Embeddings → Vector Index
Tech Stack
Python
Azure OpenAI
Azure AI Search
LangChain
FastAPI
Azure AI Document Intelligence
SQL
Docker
Power BI
Suggested Repository Structure
```text
clinical-rag-assistant/
├── app/
│   ├── api/
│   ├── ingestion/
│   ├── retrieval/
│   ├── generation/
│   └── evaluation/
├── data/sample/
├── tests/
├── .env.example
├── docker-compose.yml
├── requirements.txt
└── README.md
```
Portfolio Demo Features
Upload sample healthcare policy documents
Ask natural-language questions
Display retrieved sources
Show confidence/evaluation metrics
Track document indexing status
Important
Use public or synthetic sample documents only. Do not commit proprietary, PHI, or employer data.
