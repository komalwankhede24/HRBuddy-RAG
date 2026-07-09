# HRBuddy-RAG

A FastAPI application that stores employee information, accepts PDF uploads per user, generates embeddings with LangChain, and answers questions using RAG retrieval.

## Features

- Add employees with `username`, `location`, and `user_id`
- Upload PDF documents linked to a user
- Process PDFs into vector embeddings using LangChain and Chroma
- Ask questions scoped to a user’s location-context via a retrieval-augmented generation chain

## Project Structure

- `app/main.py` - FastAPI application entrypoint
- `app/lifespan.py` - initializes MongoDB, embedding model, LLM, and vector store
- `app/routers/employee.py` - employee creation endpoint
- `app/routers/files.py` - file upload endpoint
- `app/routers/queries.py` - question-answer endpoint
- `app/models/schemas.py` - Pydantic request models
- `app/utils/pdf_processing.py` - PDF loading, splitting, and vectorization
- `app/services/db.py` - MongoDB connection helper
- `app/config.py` - environment configuration and settings

## Requirements

Dependencies are listed in `requirements.txt` and include:

- `fastapi`
- `uvicorn[standard]`
- `dotenv`
- `pymongo`
- `langchain-google-genai`
- `langchain-community`
- `langchain-core`
- `langchain-classic`
- `langchain-text-splitters`

## Setup

1. Create and activate a Python virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with:

```env
GOOGLE_API_KEY=your-google-genai-api-key
DATABASE_URL=mongodb://localhost:27017
```

4. Start the server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Environment Variables

- `GOOGLE_API_KEY` - Google GenAI API key used by LangChain
- `DATABASE_URL` - MongoDB connection URL
- `chroma_persist_directory` - optional, default `./chroma_db`
- `llm_model_name` - optional, default `gemini-2.5-flash`
- `embedding_model_name` - optional, default `gemini-embedding-001`

## API Endpoints

### 1. Add Employee

`POST /add_employee`

Request body (JSON):

```json
{
  "username": "john.doe",
  "location": "engineering",
  "user_id": 123
}
```

Response:

- `message`: success message
- `id`: user ID
- `name`: username
- `location`: location

### 2. Upload Files

`POST /get_file_and_id`

Form data fields:

- `user_id` (int)
- `filelist` (one or more PDF files)

Behavior:

- verifies the user exists
- saves uploads under `uploads/user_{user_id}`
- processes PDF documents into embeddings
- stores file metadata in MongoDB

Response:

- `user_id`
- `task_id`
- `message`
- `location`

### 3. Ask Question

`POST /ask_question`

Request body (JSON):

```json
{
  "query": "What is the leave policy for engineering?",
  "user_id": 123
}
```

Response:

- `answer`: generated answer from the RAG chain

## Notes

- Uploaded PDFs are split into chunks and indexed with location metadata.
- Questions are retrieved with a filter by the user’s location.
- The app uses MongoDB for employee and file metadata, and Chroma for vector storage.
- Ensure the `uploads` folder is writable and that MongoDB is running.
