# Developer Documentation Copilot

A Retrieval-Augmented Generation (RAG) application that answers technical questions using a local knowledge base of Python and Flask documentation. It combines OpenAI embeddings, FAISS vector search, and a Flask REST API to retrieve relevant information and generate context-grounded answers with source references.

## Features

- **Document Processing:** Loads multiple text documents and splits their content into chunks using section headings.
- **Text Embeddings:** Generates document embeddings using OpenAI's `text-embedding-3-small` model.
- **Vector Search:** Uses FAISS (`IndexFlatL2`) to retrieve relevant documentation chunks.
- **Relevance Checking:** Uses `gpt-4o-mini` to classify retrieved chunks as relevant, partially relevant, or irrelevant.
- **Context-Grounded Answers:** Generates answers using retrieved documentation rather than relying solely on the model's general knowledge.
- **Source References:** Returns the document name and section heading used to generate an answer.
- **REST API:** Exposes the RAG functionality through a Flask API.
- **Error Handling:** Handles empty questions, invalid JSON, missing documentation, and retrieval or answer-generation failures.
- **Unsupported Questions:** Returns a fallback response when the provided documentation does not contain the answer.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenAI API | Text embeddings and answer generation |
| text-embedding-3-small | Generate vector embeddings |
| GPT-4o-mini | Relevance checking and answer generation |
| FAISS | Vector similarity search |
| Flask | REST API development |
| NumPy | Embedding array processing |
| python-dotenv | Environment variable management |

## Project Structure

```text
developer-documentation-copilot/
│
├── docs/
│   ├── flask_basics.txt
│   └── python_basics.txt
│
├── app.py
├── main.py
├── chunking.py
├── retrieval.py
├── relevance_checker.py
├── text_relevance.py
├── .gitignore
└── README.md
```

**Important files:**

- `app.py` – Flask application and API endpoints.
- `retrieval.py` – Document loading, embedding generation, FAISS indexing, retrieval, and answer generation.
- `chunking.py` – Splits documents into structured chunks with source and section information.
- `relevance_checker.py` – Evaluates the relevance of retrieved documentation chunks.
- `main.py` – Runs the RAG pipeline directly.
- `docs/` – Contains the local documentation knowledge base.

## How It Works

The application follows a Retrieval-Augmented Generation workflow.

```text
       Local Documentation
          (TXT Files)
               |
               v
        Document Chunking
               |
               v
       OpenAI Embeddings
               |
               v
          FAISS Index
               |
               v
       User Question (API)
               |
               v
       Query Embedding
               |
               v
       FAISS Similarity Search
               |
               v
        Relevance Checking
               |
               v
       Relevant Documentation
               |
               v
       GPT-4o-mini Answer Generation
               |
               v
       Answer + Source References
```

### Workflow Explanation

1. **Document Loading:** Reads text documents from the `docs/` directory.
2. **Chunking:** Splits document content into smaller sections while preserving document names and headings.
3. **Embedding Generation:** Converts document chunks into numerical vector representations using OpenAI embeddings.
4. **FAISS Indexing:** Stores the embeddings in a FAISS vector index.
5. **Query Processing:** Converts the user's question into an embedding and searches for similar document chunks.
6. **Relevance Checking:** Evaluates retrieved chunks and filters out irrelevant information.
7. **Answer Generation:** Uses the relevant documentation as context to generate an answer.
8. **Source References:** Returns the answer along with the source document and section information.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sakshi-dhakne/developer-documentation-copilot.git
```

Navigate to the project directory:

```bash
cd developer-documentation-copilot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install openai flask python-dotenv faiss-cpu numpy
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your own API key.

**Security:** Never upload your actual API key or `.env` file to GitHub. Keep `.env` listed in `.gitignore`.

### 5. Run the Application

```bash
python app.py
```

The Flask development server starts at:

```text
http://127.0.0.1:5000/
```

The application loads the documentation, generates embeddings, and initializes the FAISS index during startup.

## API Usage

### Base URL

```text
http://127.0.0.1:5000
```

### 1. Home Endpoint

**GET /**

Checks whether the API is running.

Example:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/"
```

Response:

```text
Developer Documentation Copilot API is running!
```

### 2. Ask a Question

**POST /ask**

Accepts a technical question in JSON format.

Request:

```json
{
  "question": "How do I define a Python function?"
}
```

PowerShell example:

```powershell
$response = Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/ask" `
    -Method POST `
    -ContentType "application/json" `
    -Body '{"question":"How do I define a Python function?"}'

$response | ConvertTo-Json -Depth 5
```

Example response:

```json
{
  "question": "How do I define a Python function?",
  "answer": "Functions are defined using the def keyword. For example: def greet(name): return 'Hello ' + name",
  "sources": [
    {
      "document": "python_basics.txt",
      "section": "FUNCTIONS"
    }
  ]
}
```

The answer and source references are generated from the retrieved documentation.

## Error Handling

The API handles different failure scenarios.

| Scenario | HTTP Status | Response |
|---|---:|---|
| Empty question | 400 | Question cannot be empty. |
| Invalid JSON | 400 | Please send valid JSON data. |
| Retrieval failure | 500 | Failed to retrieve relevant documentation. |
| Answer generation failure | 500 | Failed to generate an answer. |
| Processing exception | 500 | An error occurred while processing your question. |

For questions outside the available documentation, the application returns:

```text
The answer was not found in the provided documentation.
```

## Current Knowledge Base

The current version contains two documentation files:

| Document | Topics |
|---|---|
| `flask_basics.txt` | Routes, request data, query parameters, path parameters, HTTP methods |
| `python_basics.txt` | Variables, data types, functions, Python basics |

The current dataset contains 2 documents and 10 chunks.

## Future Improvements

- Support PDF and additional document formats.
- Expand the documentation knowledge base.
- Improve retrieval accuracy and evaluation.
- Add automated unit and integration tests.
- Add conversational memory for multi-turn interactions.
- Explore deployment using a production-ready WSGI server.

## Author

**Sakshi D.**

GitHub: [sakshi-dhakne](https://github.com/sakshi-dhakne)

---

*Developed as a practical project to explore Retrieval-Augmented Generation, vector search, LLM integration, and REST API development.*