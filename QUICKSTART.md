# 🚀 Quick Start Guide

## For Your Course Review Presentation

### 1. Install Dependencies (5 minutes)

**Backend:**
\`\`\`bash
cd backend
python -m venv venv
.\\venv\\Scripts\\activate
pip install -r requirements.txt
\`\`\`

**Frontend:**
\`\`\`bash
cd frontend
npm install
\`\`\`

### 2. Start Both Servers (2 minutes)

**Terminal 1 - Backend:**
\`\`\`bash
cd backend
.\\venv\\Scripts\\activate
uvicorn app.main:app --reload --port 8000
\`\`\`

**Terminal 2 - Frontend:**
\`\`\`bash
cd frontend
npm run dev
\`\`\`

### 3. Demo Flow for Teacher

1. **Open** http://localhost:5173
2. **Show** the language selector (4 languages)
3. **Ask** sample questions:
   - "What is the best fertilizer for rice cultivation?"
   - "How to prevent pest attacks in tomato plants?"
   - "What are the symptoms of leaf blight disease?"
4. **Explain** the RAG system:
   - User query → ChromaDB search → Groq AI → Response
5. **Show** the API docs at http://localhost:8000/docs
6. **Demonstrate** adding PDFs (if you have time)

### 4. Key Points to Mention

✅ **Tech Stack**: React + FastAPI + ChromaDB + Groq API  
✅ **RAG System**: Retrieval-Augmented Generation for accurate answers  
✅ **Multilingual**: 4 Indian languages supported  
✅ **Scalable**: Easy to add voice/image features later  
✅ **Farmer-Friendly**: Simple, mobile-first design  

### 5. Sample Test Questions

\`\`\`
1. What is the best fertilizer for rice cultivation?
2. How to prevent pest attacks in tomato plants?
3. What are the symptoms of leaf blight disease?
4. When is the best time to plant wheat?
5. How much water does cotton need?
\`\`\`

### 6. If Asked About Future Features

- 🎤 Voice input/output (Faster-Whisper + Coqui TTS)
- 📸 Image analysis (Ollama LLaVA for crop/pest ID)
- 🌐 Multi-language responses (translation layer)
- 📊 Analytics and usage tracking

### 7. Troubleshooting

**Backend Error?**
- Check if Groq API key is in `.env`
- Make sure port 8000 is free

**Frontend Error?**
- Run `npm install` again
- Check if port 5173 is free

**No AI Response?**
- Check backend terminal for errors
- Verify internet connection
- Test `/health` endpoint

---

## Project Highlights

- ✅ Complete full-stack application
- ✅ Modern tech stack (React 18, FastAPI, Vite)
- ✅ AI-powered with RAG system
- ✅ Production-ready code structure
- ✅ Comprehensive documentation
- ✅ Mobile-responsive design
- ✅ Easy to extend and scale

**Good luck with your presentation! 🌾**
