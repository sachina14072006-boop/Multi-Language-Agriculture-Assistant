# 🌾 Voice-First Multilingual AI Assistant for Indian Farmers

A web-based AI assistant that helps Indian farmers get answers to agriculture questions in their preferred language (Tamil, Malayalam, Hindi, English). Built with React, FastAPI, and powered by RAG (Retrieval-Augmented Generation) using ChromaDB and Groq's Llama 3.1.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [Adding Documents](#adding-documents)
- [Testing](#testing)
- [API Documentation](#api-documentation)
- [Future Enhancements](#future-enhancements)

## ✨ Features

### Current MVP Features (Week 1-2)

- ✅ **Multilingual Interface**: Support for 4 languages (English, Hindi, Tamil, Malayalam)
- ✅ **Text-based Chat**: Clean, intuitive chat interface
- ✅ **RAG System**: Retrieval-Augmented Generation for accurate agriculture answers
- ✅ **ChromaDB Integration**: Vector database for semantic search
- ✅ **Groq API**: Fast AI responses using Llama 3.1
- ✅ **Responsive Design**: Mobile-first, farmer-friendly UI
- ✅ **PDF Ingestion**: Easy document upload system

### Coming Soon

- 🎤 Voice Input (Speech-to-Text with Faster-Whisper)
- 🔊 Voice Output (Text-to-Speech with Coqui TTS)
- 📸 Image Analysis (Crop/pest identification with Ollama LLaVA)
- 🌐 Response Translation (Multi-language output)

## 🛠️ Tech Stack

### Frontend
- **React 18** with Vite
- **Tailwind CSS** for styling
- **Lucide React** for icons
- **Axios** for API calls

### Backend
- **FastAPI** (Python 3.11+)
- **ChromaDB** for vector storage
- **Sentence Transformers** for embeddings
- **Groq API** with Llama 3.1
- **PyPDF2** for document processing

## 📁 Project Structure

\`\`\`
project/
├── frontend/                 # React Vite application
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── LanguageSelector.jsx
│   │   │   └── ChatInterface.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── .env.example
│
├── backend/                  # FastAPI application
│   ├── app/
│   │   ├── rag/
│   │   │   ├── chroma_db.py      # ChromaDB manager
│   │   │   ├── embeddings.py     # Sentence Transformers
│   │   │   └── groq_client.py    # Groq API client
│   │   ├── main.py               # FastAPI app
│   │   └── config.py             # Configuration
│   ├── scripts/
│   │   └── ingest_pdfs.py        # PDF ingestion script
│   ├── documents/                # Place PDF files here
│   ├── chroma_data/              # ChromaDB storage (auto-generated)
│   ├── requirements.txt
│   └── .env
│
├── README.md
└── .gitignore
\`\`\`

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v18 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.11 or higher) - [Download](https://www.python.org/)
- **Git** - [Download](https://git-scm.com/)
- **Groq API Key** - [Get free key](https://console.groq.com/)

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project

\`\`\`bash
cd c:\\Users\\Sachin-Navin\\Documents\\sem_4\\WEBD\\project
\`\`\`

### 2. Backend Setup

\`\`\`bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
.\\venv\\Scripts\\activate
# On Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
\`\`\`

**Note**: The `.env` file is already created with your Groq API key.

### 3. Frontend Setup

\`\`\`bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install
\`\`\`

## ▶️ Running the Application

### Start Backend Server

\`\`\`bash
# From backend directory
cd backend

# Activate virtual environment if not already activated
.\\venv\\Scripts\\activate

# Run FastAPI server
uvicorn app.main:app --reload --port 8000
\`\`\`

The backend will start at: **http://localhost:8000**
- API docs available at: **http://localhost:8000/docs**

### Start Frontend Development Server

Open a **new terminal** and run:

\`\`\`bash
# From frontend directory
cd frontend

# Start Vite dev server
npm run dev
\`\`\`

The frontend will start at: **http://localhost:5173**

## 📚 Adding Documents

The RAG system works best with agriculture-related PDF documents. Here's how to add them:

### Step 1: Add PDF Files

1. Place your PDF files in the `backend/documents/` folder
2. Recommended document types:
   - Crop cultivation guides
   - Fertilizer usage manuals
   - Pest control handbooks
   - Irrigation techniques
   - Soil management guides

### Step 2: Run Ingestion Script

\`\`\`bash
# From backend directory
cd backend

# Activate virtual environment
.\\venv\\Scripts\\activate

# Run ingestion script
python scripts/ingest_pdfs.py
\`\`\`

The script will:
- Extract text from all PDFs
- Chunk the text (500 characters with 50 character overlap)
- Generate embeddings using Sentence Transformers
- Store in ChromaDB for semantic search

### Optional: Reset Database

To clear all documents and start fresh:

\`\`\`bash
python scripts/ingest_pdfs.py --reset
\`\`\`

## 🧪 Testing

### Sample Questions to Test

Try these agriculture questions in the chat:

1. **"What is the best fertilizer for rice cultivation?"**
2. **"How to prevent pest attacks in tomato plants?"**
3. **"What are the symptoms of leaf blight disease?"**
4. **"When is the best time to plant wheat in North India?"**
5. **"How much water does a cotton crop need?"**

### Backend Health Check

\`\`\`bash
# Test if backend is running
curl http://localhost:8000/health
\`\`\`

Expected response:
\`\`\`json
{
  "status": "healthy",
  "timestamp": "2026-02-05T15:30:00",
  "chroma_db_docs": 0,
  "groq_model": "llama-3.1-70b-versatile"
}
\`\`\`

### Test Chat Endpoint

\`\`\`bash
curl -X POST http://localhost:8000/chat \\
  -H "Content-Type: application/json" \\
  -d "{\"query\": \"What is the best fertilizer for rice?\", \"language_code\": \"en\"}"
\`\`\`

## 📖 API Documentation

### Endpoints

#### `GET /health`
Health check endpoint

**Response:**
\`\`\`json
{
  "status": "healthy",
  "timestamp": "2026-02-05T15:30:00",
  "chroma_db_docs": 42,
  "groq_model": "llama-3.1-70b-versatile"
}
\`\`\`

#### `POST /chat`
Send a chat message and get AI response

**Request:**
\`\`\`json
{
  "query": "What is the best fertilizer for rice cultivation?",
  "language_code": "en"
}
\`\`\`

**Response:**
\`\`\`json
{
  "answer": "For rice cultivation, the recommended fertilizers are...",
  "language_code": "en",
  "model": "llama-3.1-70b-versatile",
  "has_context": true,
  "timestamp": "2026-02-05T15:30:00"
}
\`\`\`

**Language Codes:**
- `en` - English
- `hi` - Hindi
- `ta` - Tamil
- `ml` - Malayalam

### Interactive API Docs

Visit **http://localhost:8000/docs** for interactive Swagger UI documentation.

## 🎨 UI/UX Design

The interface follows these principles:

- **Farmer-Friendly**: Simple, intuitive design with large touch targets
- **Green/Earthy Theme**: Custom color palette using Tailwind
- **Mobile-First**: Responsive design that works on all devices
- **Clear Feedback**: Loading states, error messages, timestamps
- **Accessibility**: Semantic HTML, proper labels, keyboard navigation

## 🔧 Configuration

### Environment Variables

**Backend** (`.env`):
\`\`\`env
GROQ_API_KEY=your_groq_api_key_here
CHROMA_DB_PATH=./chroma_data
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
\`\`\`

**Frontend** (`.env`):
\`\`\`env
VITE_API_URL=http://localhost:8000
\`\`\`

### Customization

You can customize the RAG system in `backend/app/config.py`:

\`\`\`python
max_context_chunks: int = 3      # Number of context chunks to retrieve
chunk_size: int = 500            # Size of text chunks
chunk_overlap: int = 50          # Overlap between chunks
\`\`\`

## 🚧 Future Enhancements (Week 3+)

1. **Voice Input/Output**
   - Faster-Whisper for Speech-to-Text
   - Coqui TTS for Text-to-Speech
   - Support for Indian language audio

2. **Image Analysis**
   - Ollama LLaVA for crop/pest identification
   - Upload photos of plants/pests
   - Visual disease diagnosis

3. **Translation Layer**
   - Translate responses to user's language
   - Support for regional dialects

4. **Advanced Features**
   - Weather integration
   - Crop price information
   - Government scheme recommendations
   - Personalized farming calendar

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.11+ is installed
- Activate virtual environment
- Check if port 8000 is available
- Verify Groq API key in `.env`

### Frontend won't start
- Ensure Node.js 18+ is installed
- Delete `node_modules` and run `npm install` again
- Check if port 5173 is available

### No responses from AI
- Check backend logs for errors
- Verify Groq API key is valid
- Test `/health` endpoint
- Check internet connection

### ChromaDB errors
- Delete `chroma_data` folder and re-run ingestion
- Check file permissions
- Ensure enough disk space

## 📝 License

This project is created for educational purposes as part of a Web Development course.

## 👨‍💻 Author

**Sachin Navin**  
Web Development Course - Semester 4

## 🙏 Acknowledgments

- Groq for providing free API access
- ChromaDB for the vector database
- Hugging Face for Sentence Transformers
- Indian Council of Agricultural Research (ICAR) for agriculture knowledge

---

**For course review**: This MVP demonstrates core functionality of a RAG-based AI assistant. Voice and image features will be added in subsequent weeks.
