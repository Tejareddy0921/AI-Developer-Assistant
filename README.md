# AI Developer Assistant (Backend)

## 📌 Project Overview

AI Developer Assistant is an AI-powered backend application that helps developers with coding tasks. It provides APIs for code generation, debugging and explaining programming concepts. It uses retrieval-augmented generation (RAG): relevant content is retrieved using embeddings and passed to the language model to ground its answers.

## ✨ Key Features

- Code generation
- Debugging support
- Programming concept explanations
- Request and response validation using Pydantic

## 🚀 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Web framework |
| Pydantic | Data validation and settings management |
| Uvicorn | ASGI server |
| Git and GitHub | Version control |

## 📂 Project Structure

```text
backend/
├── app/
│   ├── main.py        # Application entry point
│   ├── routes/        # API endpoints
│   ├── models/        # Data models
│   ├── schemas/       # Pydantic request and response schemas
│   ├── services/      # Business and AI logic
│   └── config/        # Application settings
├── .env               # Environment variables (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3
- Git

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-name>/backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

On some Linux systems, use `python3` instead of `python`.

### 3. Activate the virtual environment

Linux / macOS:

```bash
source venv/bin/activate
```

Windows (Command Prompt or PowerShell):

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the `backend` directory:

```env
APP_NAME=AI Developer Assistant
DEBUG=True
```

If the project uses an external AI service, add its API key here too.

### 6. Run the server

```bash
uvicorn app.main:app --reload
```

The server runs at http://127.0.0.1:8000. The `--reload` option is for development only.

## 🌐 API Documentation

With the server running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🔒 Security

- Store API keys and other secrets in environment variables.
- Add `.env` and `venv/` to `.gitignore`.
- Never commit secrets to GitHub.
