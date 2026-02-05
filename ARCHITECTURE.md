# System Architecture & Data Flow

## High-Level Architecture

\`\`\`
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                    (Indian Farmer)                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Interacts via Browser
                         │
┌────────────────────────▼────────────────────────────────────┐
│                   FRONTEND (React)                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  - Language Selector (4 languages)                   │  │
│  │  - Chat Interface (Message Bubbles)                  │  │
│  │  - Text Input Field                                  │  │
│  │  - Tailwind CSS Styling                              │  │
│  └──────────────────────────────────────────────────────┘  │
│                    Port: 5173 (Vite)                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP POST /chat
                         │ { query, language_code }
                         │
┌────────────────────────▼────────────────────────────────────┐
│                  BACKEND (FastAPI)                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Endpoints:                                          │  │
│  │  - GET  /health  (Health check)                     │  │
│  │  - POST /chat    (Main chat endpoint)               │  │
│  └──────────────────────────────────────────────────────┘  │
│                    Port: 8000                               │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ RAG Pipeline
                         │
        ┌────────────────┴────────────────┐
        │                                  │
        ▼                                  ▼
┌───────────────────┐            ┌────────────────────┐
│   ChromaDB        │            │   Groq API         │
│   (Vector DB)     │            │   (Llama 3.1)      │
│                   │            │                    │
│ - Stores PDF      │            │ - Generates        │
│   embeddings      │            │   responses        │
│ - Semantic search │            │ - Uses context     │
│ - Returns context │            │ - Agriculture      │
│                   │            │   expert prompt    │
└───────────────────┘            └────────────────────┘
        ▲                                  
        │                                  
        │ Embeddings via                  
        │ Sentence Transformers           
        │                                  
┌───────┴───────────────┐                 
│  PDF Documents        │                 
│  (documents/ folder)  │                 
│                       │                 
│ - Agriculture guides  │                 
│ - Fertilizer manuals  │                 
│ - Pest control docs   │                 
└───────────────────────┘                 
\`\`\`

## Data Flow: Chat Request

\`\`\`
1. USER types question
   ↓
2. FRONTEND sends POST /chat
   {
     "query": "What is the best fertilizer for rice?",
     "language_code": "en"
   }
   ↓
3. BACKEND receives request
   ↓
4. CHROMA_DB searches for relevant context
   - Converts query to embedding
   - Finds top 3 similar chunks
   - Returns context text
   ↓
5. GROQ_CLIENT generates response
   - Combines context + query
   - Sends to Llama 3.1
   - Gets AI-generated answer
   ↓
6. BACKEND returns response
   {
     "answer": "For rice cultivation, NPK fertilizers...",
     "language_code": "en",
     "model": "llama-3.1-70b-versatile",
     "has_context": true,
     "timestamp": "2026-02-05T15:30:00"
   }
   ↓
7. FRONTEND displays answer in chat bubble
   ↓
8. USER sees response
\`\`\`

## Data Flow: PDF Ingestion

\`\`\`
1. USER adds PDF to documents/ folder
   ↓
2. RUN: python scripts/ingest_pdfs.py
   ↓
3. SCRIPT reads PDF files
   ↓
4. EXTRACT text from each page
   ↓
5. CHUNK text (500 chars, 50 overlap)
   ↓
6. GENERATE embeddings
   - Uses Sentence Transformers
   - Model: all-MiniLM-L6-v2
   ↓
7. STORE in ChromaDB
   - Text chunks
   - Embeddings
   - Metadata (source, chunk_index)
   ↓
8. READY for semantic search
\`\`\`

## Component Interactions

\`\`\`
┌─────────────────────────────────────────────────────────┐
│  App.jsx (Main Component)                               │
│  ┌───────────────────┐  ┌──────────────────────────┐  │
│  │ LanguageSelector  │  │  ChatInterface           │  │
│  │                   │  │  ┌────────────────────┐  │  │
│  │ - Dropdown        │  │  │ MessageBubble      │  │  │
│  │ - 4 languages     │  │  │ - User/Bot avatar  │  │  │
│  │ - onChange        │  │  │ - Timestamp        │  │  │
│  └───────────────────┘  │  └────────────────────┘  │  │
│                         │                          │  │
│                         │  - Input field           │  │
│                         │  - Send button           │  │
│                         │  - Auto-scroll           │  │
│                         └──────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         │
                         │ Uses
                         ▼
              ┌──────────────────┐
              │  api.js          │
              │  - sendMessage() │
              │  - checkHealth() │
              │  - Axios client  │
              └──────────────────┘
\`\`\`

## RAG System Details

\`\`\`
RAG = Retrieval-Augmented Generation

┌─────────────────────────────────────────────────────────┐
│  Why RAG?                                                │
│  - Provides accurate, source-based answers              │
│  - Reduces AI hallucinations                            │
│  - Allows custom knowledge base                         │
│  - No need to fine-tune LLM                             │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│  RAG Pipeline:                                           │
│                                                          │
│  1. RETRIEVAL (ChromaDB)                                │
│     - Semantic search in vector database                │
│     - Finds relevant document chunks                    │
│                                                          │
│  2. AUGMENTATION (Groq Client)                          │
│     - Combines retrieved context with query             │
│     - Creates enhanced prompt                           │
│                                                          │
│  3. GENERATION (Llama 3.1)                              │
│     - LLM generates answer using context                │
│     - Returns accurate, grounded response               │
└─────────────────────────────────────────────────────────┘
\`\`\`

## Technology Choices

| Component | Technology | Why? |
|-----------|-----------|------|
| Frontend Framework | React 18 | Modern, component-based, large ecosystem |
| Build Tool | Vite | Fast HMR, optimized builds |
| Styling | Tailwind CSS | Utility-first, rapid development |
| Backend Framework | FastAPI | Fast, async, auto-docs, Python |
| Vector DB | ChromaDB | Easy setup, persistent storage |
| Embeddings | Sentence Transformers | Open-source, high quality |
| LLM | Groq (Llama 3.1) | Fast inference, free tier |
| PDF Processing | PyPDF2 | Simple, reliable |

## Future Architecture (Week 3+)

\`\`\`
┌─────────────────────────────────────────────────────────┐
│  Additional Components:                                  │
│                                                          │
│  ┌──────────────────┐  ┌──────────────────┐            │
│  │ Faster-Whisper   │  │  Coqui TTS       │            │
│  │ (Speech-to-Text) │  │  (Text-to-Speech)│            │
│  └──────────────────┘  └──────────────────┘            │
│                                                          │
│  ┌──────────────────┐  ┌──────────────────┐            │
│  │ Ollama LLaVA     │  │  Translation API │            │
│  │ (Image Analysis) │  │  (Multi-language)│            │
│  └──────────────────┘  └──────────────────┘            │
└─────────────────────────────────────────────────────────┘
\`\`\`
