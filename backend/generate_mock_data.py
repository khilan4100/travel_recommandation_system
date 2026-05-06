import json
import os

destinations = [
    {
        "name": "Bali, Indonesia",
        "country": "Indonesia",
        "budget_range": "Medium",
        "best_season": "Dry Season (April - October)",
        "rating": 4.8,
        "travel_type": "Relaxation, Nature",
        "climate": "Hot",
        "description": "A beautiful tropical island known for its forested volcanic mountains, iconic rice paddies, beaches and coral reefs. Perfect for yoga, meditation, and relaxation."
    },
    {
        "name": "Swiss Alps, Switzerland",
        "country": "Switzerland",
        "budget_range": "High",
        "best_season": "Winter (December - March)",
        "rating": 4.9,
        "travel_type": "Adventure, Nature",
        "climate": "Cold",
        "description": "World-class skiing, snowboarding, and breathtaking alpine scenery. Experience luxury chalets and famous mountains like the Matterhorn."
    },
    {
        "name": "Kyoto, Japan",
        "country": "Japan",
        "budget_range": "High",
        "best_season": "Spring (March - May)",
        "rating": 4.7,
        "travel_type": "Cultural",
        "climate": "Moderate",
        "description": "Famous for its numerous classical Buddhist temples, as well as gardens, imperial palaces, Shinto shrines and traditional wooden houses."
    },
    {
        "name": "Goa, India",
        "country": "India",
        "budget_range": "Low",
        "best_season": "Winter (November - February)",
        "rating": 4.5,
        "travel_type": "Relaxation, Adventure",
        "climate": "Hot",
        "description": "Known for its stunning beaches, vibrant nightlife, Portuguese heritage architecture, and delicious seafood. A perfect affordable getaway."
    },
    {
        "name": "Patagonia, Argentina/Chile",
        "country": "Argentina/Chile",
        "budget_range": "Medium",
        "best_season": "Summer (December - February)",
        "rating": 4.9,
        "travel_type": "Adventure, Nature",
        "climate": "Cold",
        "description": "A pristine wilderness featuring dramatic mountain peaks, massive glaciers, and turquoise lakes. Ideal for trekking and exploring untouched nature."
    },
    {
        "name": "Maldives",
        "country": "Maldives",
        "budget_range": "High",
        "best_season": "Dry Season (November - April)",
        "rating": 4.8,
        "travel_type": "Luxury, Relaxation",
        "climate": "Hot",
        "description": "An archipelagic state famous for its luxurious overwater bungalows, crystal clear waters, and extensive coral reefs."
    },
    {
        "name": "Rome, Italy",
        "country": "Italy",
        "budget_range": "Medium",
        "best_season": "Spring/Autumn",
        "rating": 4.7,
        "travel_type": "Cultural, Food",
        "climate": "Moderate",
        "description": "The Eternal City, home to ancient ruins like the Colosseum and Roman Forum, spectacular art, and world-renowned Italian cuisine."
    },
    {
        "name": "Queenstown, New Zealand",
        "country": "New Zealand",
        "budget_range": "High",
        "best_season": "Summer/Winter",
        "rating": 4.8,
        "travel_type": "Adventure",
        "climate": "Moderate",
        "description": "The adventure capital of the world. Offers bungee jumping, jet boating, skiing, and stunning views of the Remarkables mountain range."
    },
    {
        "name": "Phuket, Thailand",
        "country": "Thailand",
        "budget_range": "Low",
        "best_season": "Dry Season (November - April)",
        "rating": 4.5,
        "travel_type": "Relaxation, Party",
        "climate": "Hot",
        "description": "Thailand's largest island, known for its beautiful beaches, vibrant nightlife, water sports, and affordable luxury resorts."
    },
    {
        "name": "Reykjavik, Iceland",
        "country": "Iceland",
        "budget_range": "High",
        "best_season": "Summer/Winter (for Northern Lights)",
        "rating": 4.6,
        "travel_type": "Nature, Adventure",
        "climate": "Cold",
        "description": "Gateway to Iceland's dramatic landscapes with volcanoes, geysers, hot springs and lava fields. Famous for the Blue Lagoon and Aurora Borealis."
    }
]

with open('mock_destinations.json', 'w', encoding='utf-8') as f:
    json.dump(destinations, f, indent=4)
print("Mock data generated in backend/mock_destinations.json")
