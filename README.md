# Agentic RAG and RAG Pipeline

## Introduction

This project implements two Retrieval-Augmented Generation (RAG) systems:
**Note:** Although this project also implements a traditional RAG pipeline, `driver.py` uses the Agentic RAG workflow as the main application entry point.
### 1. Agentic RAG

An agentic RAG system that combines traditional retrieval with a knowledge graph to enable flexible, multi-step decision-making while maintaining reliable, context-grounded answers.

- Integrates a knowledge graph to support structured information retrieval.
- Uses OCR to extract text from PDF documents during document ingestion.
- Supports agent-driven retrieval and decision-making.

### 2. RAG Pipeline

A fundamental RAG pipeline built with LangChain and ChromaDB.

- Uses ChromaDB as the vector database.
- Converts documents into embeddings for semantic retrieval.

## Architecture

### Agentic RAG

[View Agentic RAG Architecture](https://lucid.app/lucidchart/12d40e8b-1275-4c9f-a114-7084d46e322b/edit?viewport_loc=-113%2C-976%2C2888%2C1454%2C0_0&invitationId=inv_3f4c0a5a-665a-43f3-afaa-53f3b991972f)

### RAG Pipeline

[View RAG Pipeline Architecture](https://lucid.app/lucidchart/4389089a-5c61-447c-8962-579e6d1d4fe1/edit?viewport_loc=-1573%2C767%2C1836%2C1058%2C0_0&invitationId=inv_314adb4f-b763-4ca0-a9c3-74a4be885d5a)

## How to Run

1. Start the Neo4j database:

   ```bash
   neo4j start
   ```

2. Run the application:

   ```bash
   python driver.py
   ```

## Project Structure

```text
my_langchain_rag_project/
├── agentic_rag.py           # Main agentic RAG workflow
├── build_graph.py           # Knowledge graph construction
├── build_vectorstore.py     # Document embedding and vector store construction
├── my_state.py              # Custom state definition
├── traces.jsonl             # Execution traces
├── driver.py                # Application entry point
├── rag_test.py              # Basic RAG pipeline
├── query_transformation.py  # Query rewriting and transformation
├── fudan_case.pdf           # Source PDF document
├── agentic_rag_demo.py      # Agentic RAG demo
├── .env                     # Environment variables
├── __pycache__/             # Python cache files
└── venv/                    # Python virtual environment
```

## Tech Stack

- **Frameworks:** LangChain, LangGraph
- **Graph Database:** Neo4j
- **Vector Database:** ChromaDB
- **LLM:** DeepSeek
- **Embedding Models:** Hugging Face
- **Retrieval Methods:** BM25, semantic search
- **Document Processing:** OCR

## Examples

The following examples demonstrate the system's ability to retrieve information from a source document and its knowledge graph.

**Query 1: Who was the perpetrator?**

**Answer:**

According to the source document, the perpetrator was **Lin Senhao**. He was convicted of intentional homicide for poisoning the victim, Huang, with dimethyl nitrosamine, which resulted in the victim's death.

**Query 2: What method did the perpetrator use?**

**Answer:**

According to the knowledge graph, Lin Senhao used **poisoning** as the method. Specifically, he used **dimethyl nitrosamine**, a toxic chemical, to poison the victim, Huang, resulting in the victim's death.
