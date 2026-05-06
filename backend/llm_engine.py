import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# We need an API key for Gemini. The user should set GEMINI_API_KEY in backend/.env
# If not set, we'll try to use a placeholder or handle the error gracefully.
api_key = os.getenv("GEMINI_API_KEY", "")
if api_key:
    genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-1.5-pro')

def generate_itinerary(destination: dict, preferences: dict, duration: int):
    if not api_key:
        return "GEMINI_API_KEY is not set. Please set it in backend/.env to use the AI itinerary generator."
    
    prompt = f"""
    You are an expert AI Travel Agent. Generate a highly detailed, personalized travel itinerary.
    
    Destination: {destination['name']} ({destination['country']})
    Duration: {duration} days
    Budget Level: {preferences.get('budget_range', 'Medium')}
    Travel Style: {preferences.get('travel_type', 'Any')}
    Climate: {preferences.get('climate', 'Any')}
    
    The output should be in Markdown format and include:
    1. A catchy title for the trip.
    2. A brief overview.
    3. Day-by-Day itinerary with specific activities, places to visit, and recommended time.
    4. Estimated Budget Breakdown (Accommodation, Food, Activities, Local Transport).
    5. Top 3 Travel Tips (Local customs, weather, packing).
    6. Food & Dining recommendations.
    
    Make it sound exciting and premium, matching the style of a luxury travel magazine.
    """
    
    response = model.generate_content(prompt)
    return response.text

def chat_response(query: str, context: list):
    if not api_key:
        return "GEMINI_API_KEY is not set. Please set it in backend/.env to chat with the AI assistant."
        
    context_str = "\n".join([f"- {c['name']} ({c['country']}): {c['description']}" for c in context])
    
    prompt = f"""
    You are VoyageAI, a premium AI travel copilot. The user is asking a travel-related question.
    Here is some relevant destination context from our database:
    {context_str}
    
    User Query: {query}
    
    Respond in a helpful, conversational, and inspiring tone. If the database context is relevant, suggest those destinations.
    """
    
    response = model.generate_content(prompt)
    return response.text

def generate_dream_explanation(user_text: str, emotion_data: dict, recommendations: list):
    """
    Generate AI-powered explanation for Dream-to-Trip feature
    """
    if not api_key:
        return emotion_data.get("description", "Start your journey to reconnect with yourself.")
    
    dest_list = "\n".join([
        f"- {r.get('name', 'Unknown')}: {r.get('description', '')[:100]}..."
        for r in recommendations[:3]
    ])
    
    prompt = f"""
    You are VoyageAI, an empathetic AI travel copilot. The user has shared their emotional state:
    
    User's words: "{user_text}"
    
    Detected emotion: {emotion_data.get('emotion', 'Unknown')}
    Travel style: {emotion_data.get('travel_style', 'Adventure')}
    Why this fits: {emotion_data.get('description', '')}
    
    Top destination recommendations:
    {dest_list}
    
    Write a warm, personalized response (2-3 paragraphs) that:
    1. Acknowledges their emotional needs
    2. Explains why these destinations are perfect for them
    3. Inspires them to start their journey
    4. Uses a conversational, caring tone
    
    Keep it concise but emotionally intelligent.
    """
    
    response = model.generate_content(prompt)
    return response.text
