"""
Emotion Detection Module for Dream-to-Trip AI
Uses keyword-based emotion classification with travel style mapping
"""

from typing import Dict, List, Tuple
import re

# Emotion patterns mapped to travel styles and destinations
EMOTION_MAPPING = {
    "tired": {
        "emotion": "Fatigue/Exhaustion",
        "travel_style": "Relaxation",
        "keywords": ["tired", "exhausted", "fatigued", "burnout", "drained", "worn out", "need rest", "need peace"],
        "climate": "Moderate",
        "budget_range": "Medium",
        "description": "You need rest and tranquility. Calm environments with minimal itinerary.",
        "destinations": ["Bali, Indonesia", "Maldives", "Goa, India", "Swiss Alps, Switzerland"]
    },
    "peaceful": {
        "emotion": "Peace/Serenity",
        "travel_style": "Relaxation",
        "keywords": ["peaceful", "calm", "serene", "tranquil", "quiet", "meditation", "zen"],
        "climate": "Moderate",
        "budget_range": "Medium",
        "description": "You seek inner peace and serenity. Perfect for meditation retreats and quiet nature.",
        "destinations": ["Bali, Indonesia", "Kyoto, Japan", "Swiss Alps, Switzerland", "Reykjavik, Iceland"]
    },
    "adventurous": {
        "emotion": "Adventure/Excitement",
        "travel_style": "Adventure",
        "keywords": ["adventurous", "adventure", "exciting", "thrill", "explore", "discover", "wild", "extreme"],
        "climate": "Any",
        "budget_range": "Medium",
        "description": "You crave excitement and new experiences. Off-the-beaten-path destinations await.",
        "destinations": ["Patagonia, Argentina/Chile", "Queenstown, New Zealand", "Swiss Alps, Switzerland", "Reykjavik, Iceland"]
    },
    "romantic": {
        "emotion": "Romance/Love",
        "travel_style": "Luxury",
        "keywords": ["romantic", "love", "couple", "honeymoon", "intimate", "passionate", "sweet"],
        "climate": "Hot",
        "budget_range": "High",
        "description": "You desire romance and intimacy. Perfect for couples and special occasions.",
        "destinations": ["Maldives", "Bali, Indonesia", "Rome, Italy", "Kyoto, Japan"]
    },
    "cultural": {
        "emotion": "Curiosity/Intellect",
        "travel_style": "Cultural",
        "keywords": ["cultural", "history", "museum", "heritage", "ancient", "tradition", "art", "architecture"],
        "climate": "Moderate",
        "budget_range": "Medium",
        "description": "You want to immerse in history and culture. Rich heritage destinations await.",
        "destinations": ["Kyoto, Japan", "Rome, Italy", "Bali, Indonesia", "Goa, India"]
    },
    "nature": {
        "emotion": "Connection/Nature",
        "travel_style": "Nature",
        "keywords": ["nature", "mountains", "beach", "forest", "wildlife", "scenic", "landscape", "outdoor"],
        "climate": "Any",
        "budget_range": "Medium",
        "description": "You crave connection with nature. Pristine natural landscapes and eco-retreats.",
        "destinations": ["Patagonia, Argentina/Chile", "Swiss Alps, Switzerland", "Queenstown, New Zealand", "Reykjavik, Iceland"]
    },
    "luxury": {
        "emotion": "Indulgence/Luxury",
        "travel_style": "Luxury",
        "keywords": ["luxury", "luxurious", "premium", "exclusive", "spa", "resort", "VIP", "pamper"],
        "climate": "Hot",
        "budget_range": "High",
        "description": "You want the finest experiences. World-class resorts and exclusive services.",
        "destinations": ["Maldives", "Bali, Indonesia", "Swiss Alps, Switzerland", "Rome, Italy"]
    },
    "party": {
        "emotion": "Fun/Social",
        "travel_style": "Party",
        "keywords": ["party", "fun", "nightlife", "dance", "celebrate", "social", "vibrant", "energetic"],
        "climate": "Hot",
        "budget_range": "Low",
        "description": "You want fun and excitement. Vibrant destinations with great nightlife.",
        "destinations": ["Goa, India", "Phuket, Thailand", "Bali, Indonesia", "Maldives"]
    },
    "spiritual": {
        "emotion": "Spiritual/Inner",
        "travel_style": "Spiritual",
        "keywords": ["spiritual", "soul", "enlightenment", "yoga", "temple", "sacred", "pilgrimage", "mindful"],
        "climate": "Moderate",
        "budget_range": "Low",
        "description": "You seek spiritual growth. Sacred sites and yoga retreats for inner journey.",
        "destinations": ["Bali, Indonesia", "Kyoto, Japan", "Goa, India", "Rishikesh, India"]
    },
    "spontaneous": {
        "emotion": "Freedom/Spontaneity",
        "travel_style": "Adventure",
        "keywords": ["spontaneous", "random", "surprise", "anywhere", "explore", "wandering", "last minute"],
        "climate": "Any",
        "budget_range": "Any",
        "description": "You embrace the unknown. Flexible itineraries with room for adventure.",
        "destinations": ["Queenstown, New Zealand", "Patagonia, Argentina/Chile", "Bali, Indonesia", "Phuket, Thailand"]
    }
}

def detect_emotion(text: str) -> Tuple[str, Dict]:
    """
    Detect emotion from user input text
    
    Args:
        text: User's free-text emotion input
        
    Returns:
        Tuple of (detected_emotion_key, emotion_data)
    """
    text_lower = text.lower()
    
    # Score each emotion category
    emotion_scores = {}
    
    for emotion_key, emotion_data in EMOTION_MAPPING.items():
        score = 0
        for keyword in emotion_data["keywords"]:
            # Count occurrences of keyword
            pattern = r'\b' + re.escape(keyword) + r'\b'
            matches = len(re.findall(pattern, text_lower))
            score += matches
        
        if score > 0:
            emotion_scores[emotion_key] = score
    
    # Find the highest scoring emotion
    if emotion_scores:
        detected_key = max(emotion_scores, key=emotion_scores.get)
        return detected_key, EMOTION_MAPPING[detected_key]
    
    # Default fallback - analyze for any keywords
    for emotion_key, emotion_data in EMOTION_MAPPING.items():
        for keyword in emotion_data["keywords"]:
            if keyword in text_lower:
                return emotion_key, EMOTION_MAPPING[emotion_key]
    
    # Default to "adventurous" if no match
    return "adventurous", EMOTION_MAPPING["adventurous"]


def get_travel_preferences(emotion_data: Dict) -> Dict:
    """
    Convert emotion data to travel preferences
    
    Args:
        emotion_data: Emotion mapping data
        
    Returns:
        Travel preferences dictionary
    """
    return {
        "travel_style": emotion_data.get("travel_style", "Adventure"),
        "climate": emotion_data.get("climate", "Any"),
        "budget_range": emotion_data.get("budget_range", "Medium")
    }


def get_destination_recommendations(emotion_data: Dict, all_destinations: List[Dict]) -> List[Dict]:
    """
    Get destination recommendations based on emotion
    
    Args:
        emotion_data: Emotion mapping data
        all_destinations: List of all available destinations
        
    Returns:
        List of recommended destinations with match scores
    """
    preferred_style = emotion_data.get("travel_style", "")
    preferred_climate = emotion_data.get("climate", "Any")
    preferred_budget = emotion_data.get("budget_range", "Medium")
    
    recommendations = []
    
    for dest in all_destinations:
        score = 0
        
        # Travel style match
        if dest.get("travel_type", "") and preferred_style.lower() in dest.get("travel_type", "").lower():
            score += 5
        
        # Climate match
        if dest.get("climate", "") and preferred_climate.lower() != "any":
            if dest.get("climate", "").lower() == preferred_climate.lower():
                score += 3
        
        # Budget match
        if dest.get("budget_range", "") == preferred_budget:
            score += 2
        
        if score > 0:
            dest_copy = dest.copy()
            dest_copy["match_score"] = score
            recommendations.append(dest_copy)
    
    # Sort by score
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)
    
    return recommendations[:5]


def generate_emotion_explanation(user_text: str, emotion_data: Dict) -> str:
    """
    Generate a personalized explanation based on detected emotion
    
    Args:
        user_text: Original user input
        emotion_data: Detected emotion mapping
        
    Returns:
        Personalized explanation string
    """
    emotion = emotion_data.get("emotion", "")
    travel_style = emotion_data.get("travel_style", "")
    description = emotion_data.get("description", "")
    
    explanation = f"""
Based on what you shared: "{user_text}"

I detected that you're feeling {emotion.lower()}. {description}

This translates to a {travel_style} travel style, which is perfect for recharging and finding what you need right now.
    """.strip()
    
    return explanation