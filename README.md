# KIIT Kompass

AI-powered academic platform with RAG chatbot, OCR-based document processing, semantic search, and FastAPI backend.

---

## Overview

KIIT Kompass is a centralized academic companion designed for university students. The platform combines academic resources, AI-powered document querying, semantic search, and exam-focused assistance into a single system.

The project integrates a React frontend, FastAPI backend, Supabase database/storage, and Retrieval-Augmented Generation (RAG) workflows to help students interact with academic materials more efficiently.

---

## Features

- AI-powered academic assistant
- RAG-based chatbot for contextual document Q&A
- OCR-based PDF text extraction
- Semantic search using vector embeddings
- Previous Year Questions (PYQs) management
- Notes and academic resource organization
- Authentication and protected routes
- FastAPI backend APIs
- Responsive React frontend
- Supabase integration for database and storage
- Exam-oriented AI workflows

---

## Tech Stack

### Frontend
- React
- TypeScript
- Vite
- Tailwind CSS
- React Router

### Backend
- FastAPI
- Python
- Supabase

### AI / ML
- Sentence Transformers
- OpenCV
- OCR (Tesseract)
- RAG Pipeline
- Vector Embeddings
- Semantic Retrieval

---

## AI Workflow

```text
PDF Upload
→ OCR Extraction
→ Text Chunking
→ Embedding Generation
→ Vector Storage
→ Semantic Retrieval
→ Context-Aware AI Response
```

---

## Backend Modules

| File | Purpose |
|---|---|
| auth.py | Authentication workflows |
| chat.py | Chat APIs and history |
| chunking.py | OCR and text chunking |
| documents.py | Document upload/management |
| embedding.py | Embedding generation |
| rag_services.py | Retrieval and AI response generation |
| security.py | Token validation and authorization |
| ques.py | Semantic retrieval and QA testing |

---

## Project Structure

```text
KIIT-Kompass/
│
├── backend/
├── public/
├── src/
├── screenshots/
│
├── README.md
├── package.json
├── package-lock.json
```

---

## Screenshots

### Hero Page
<img width="370" height="234" alt="image" src="https://github.com/user-attachments/assets/4a95bde6-037e-429f-aef8-c5b0d10697c1" />

### Chatbot
<img width="219" height="238" alt="image" src="https://github.com/user-attachments/assets/e422e678-093f-48df-b121-7cb14634e72f" />


### Authentication
<img width="228" height="302" alt="image" src="https://github.com/user-attachments/assets/172ee40b-7cc7-48de-a526-a8f0a54df62c" />


---

## Installation

### Frontend

```bash
npm install
npm run dev
```

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## Environment Variables

Create a `.env` file inside backend:

```env
SUPABASE_URL=your_url
SUPABASE_KEY=your_key
OPENAI_API_KEY=your_key
```

---

## Future Improvements

- Better retrieval optimization
- Advanced vector database integration
- Improved UI/UX
- Dark mode support
- Notification system
- Collaborative student features
- Scalable cloud deployment

---

## License

This project is developed for academic and educational purposes.
