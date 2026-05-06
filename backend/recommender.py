import sqlite3
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'prisma', 'dev.db')

def get_destinations():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM Destination", conn)
    conn.close()
    return df

def recommend_destinations(preferences: dict):
    # Preferences: { "travel_type": "Adventure", "climate": "Cold", "budget_range": "Medium" }
    df = get_destinations()
    
    if df.empty:
        return []

    # Simple scoring mechanism
    df['score'] = 0.0
    
    for index, row in df.iterrows():
        score = 0
        if row['travel_type'] and preferences.get('travel_type', '').lower() in row['travel_type'].lower():
            score += 3
        if row['climate'] and preferences.get('climate', '').lower() == row['climate'].lower():
            score += 2
        if row['budget_range'] and preferences.get('budget_range', '').lower() == row['budget_range'].lower():
            score += 2
            
        df.at[index, 'score'] = score
        
    # Sort by score descending and rating
    recommended = df.sort_values(by=['score', 'rating'], ascending=[False, False])
    
    # Return top 5
    results = recommended.head(5).to_dict(orient='records')
    return results

if __name__ == "__main__":
    print(recommend_destinations({"travel_type": "Adventure", "climate": "Cold", "budget_range": "Medium"}))
