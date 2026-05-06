from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

import recommender
import rag_pipeline
import llm_engine
import emotion_detector

app = FastAPI(title="VoyageAI API", description="AI Travel Copilot Backend")

# Allow CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Models ---
class PreferencesInput(BaseModel):
    travel_type: Optional[str] = None
    climate: Optional[str] = None
    budget_range: Optional[str] = None

class ItineraryRequest(BaseModel):
    destination_id: str
    duration: int
    preferences: PreferencesInput

class ChatRequest(BaseModel):
    query: str

class DreamTripInput(BaseModel):
    text: str

# --- Startup ---
@app.on_event("startup")
def startup_event():
    print("Building FAISS index on startup...")
    rag_pipeline.build_faiss_index()

# --- Endpoints ---
@app.get("/")
def read_root():
    return {"message": "VoyageAI API is running"}

@app.post("/api/recommend")
def get_recommendations(prefs: PreferencesInput):
    results = recommender.recommend_destinations(prefs.dict(exclude_none=True))
    return {"recommendations": results}

@app.post("/api/generate-itinerary")
def generate_itinerary(req: ItineraryRequest):
    # Fetch destination details
    df = recommender.get_destinations()
    dest = df[df['id'] == req.destination_id]
    
    if dest.empty:
        raise HTTPException(status_code=404, detail="Destination not found")
        
    dest_dict = dest.iloc[0].to_dict()
    
    itinerary_md = llm_engine.generate_itinerary(dest_dict, req.preferences.dict(), req.duration)
    return {"itinerary": itinerary_md}

@app.post("/api/chat")
def chat(req: ChatRequest):
    # Retrieve context from RAG
    context = rag_pipeline.retrieve_destinations(req.query, top_k=3)
    # Generate response
    response = llm_engine.chat_response(req.query, context)
    return {"response": response, "context": context}

@app.post("/api/dream-trip")
def dream_trip(req: DreamTripInput):
    """
    Dream-to-Trip AI Endpoint
    Takes emotional text input and returns personalized destination recommendations
    """
    # Step 1: Detect emotion from user input
    detected_emotion, emotion_data = emotion_detector.detect_emotion(req.text)
    
    # Step 2: Get travel preferences from emotion
    travel_prefs = emotion_detector.get_travel_preferences(emotion_data)
    
    # Step 3: Get all destinations and score them
    all_destinations = recommender.get_destinations().to_dict(orient='records')
    
    # If no destinations in DB, use mock data
    if not all_destinations:
        import json
        import os
        mock_path = os.path.join(os.path.dirname(__file__), 'mock_destinations.json')
        with open(mock_path, 'r') as f:
            all_destinations = json.load(f)
    
    # Step 4: Get recommendations based on emotion
    recommendations = emotion_detector.get_destination_recommendations(emotion_data, all_destinations)
    
    # Step 5: Generate AI explanation using LLM
    try:
        ai_explanation = llm_engine.generate_dream_explanation(req.text, emotion_data, recommendations)
    except Exception as e:
        # Fallback to basic explanation if LLM fails
        ai_explanation = emotion_detector.generate_emotion_explanation(req.text, emotion_data)
    
    return {
        "detected_emotion": detected_emotion,
        "emotion_data": {
            "emotion": emotion_data.get("emotion"),
            "travel_style": emotion_data.get("travel_style"),
            "description": emotion_data.get("description")
        },
        "travel_preferences": travel_prefs,
        "recommendations": recommendations,
        "ai_explanation": ai_explanation
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
