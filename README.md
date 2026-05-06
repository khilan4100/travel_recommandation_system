# 🌍 VoyageAI – Next-Gen AI Travel Copilot

VoyageAI is a production-grade, Apple-level premium AI travel recommendation platform. It features a React/Next.js frontend with 3D UI and Framer Motion animations, powered by a Python FastAPI backend that orchestrates Scikit-learn Machine Learning, FAISS RAG pipelines, and Google Gemini LLM for personalized itineraries and chat.

## Tech Stack
- **Frontend**: Next.js 14, React, TypeScript, Tailwind CSS, ShadCN UI, Framer Motion, React Three Fiber (3D Earth).
- **Backend**: Python, FastAPI, Uvicorn, Scikit-learn, Sentence-Transformers, FAISS, LangChain/Gemini.
- **Database**: SQLite & Prisma ORM.

---

## 🚀 How to Run the Platform

You need **two terminal windows** to run this full-stack application.

### 1. Start the AI Backend (Terminal 1)

The backend handles AI recommendations, RAG, and LLM generation.

1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd "backend"
   ```
2. Activate the virtual environment:
   ```bash
   .\venv\Scripts\activate
   ```
3. Set your **Gemini API Key** (Required for Itinerary & Chat):
   - Create a `.env` file in the `backend` folder.
   - Add the following line:
     ```env
     GEMINI_API_KEY="your-gemini-api-key-here"
     ```
   *(If you skip this, the ML recommender will still work, but the LLM text generation will return a fallback message).*
4. Start the FastAPI server (using the Python module directly to avoid policy errors):
   ```bash
   python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

### 2. Start the Frontend (Terminal 2)

The frontend is the Next.js web application.

1. Open a second terminal and navigate to the `frontend` folder:
   ```bash
   cd "frontend"
   ```
2. Start the Next.js development server:
   ```bash
   npm run dev
   ```
3. Open your browser and go to **[http://localhost:3000](http://localhost:3000)**.

---

## ✨ Features to Explore
- **3D Landing Page**: Scroll through the interactive 3D globe.
- **Smart Search Dashboard**: Go to `/search` to find destinations based on your budget, climate, and travel style preferences.
- **AI Itinerary Generator**: Click on "Generate AI Itinerary" on any destination card to see the LLM and RAG in action!
- **AI Travel Assistant**: Head over to `/chat` to converse with VoyageAI about your travel plans.
