import faiss
import numpy as np
from recommender import get_destinations
import os

# Lazy load the model only when needed
_model = None
_index = None
_destinations_list = []

def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def build_faiss_index():
    global _index, _destinations_list
    df = get_destinations()
    
    if df.empty:
        return
    
    destinations_list = df.to_dict(orient='records')
    
    # Create text to embed
    texts = []
    for d in destinations_list:
        text = f"{d['name']} in {d['country']}. Type: {d['travel_type']}. Climate: {d['climate']}. Description: {d['description']}"
        texts.append(text)
        
    model = _get_model()
    embeddings = model.encode(texts)
    
    dimension = embeddings.shape[1]
    _index = faiss.IndexFlatL2(dimension)
    _index.add(np.array(embeddings).astype('float32'))
    _destinations_list = destinations_list
    print("FAISS index built successfully.")

def retrieve_destinations(query: str, top_k=3):
    global _index, _destinations_list
    if _index is None:
        build_faiss_index()
        
    model = _get_model()
    query_embedding = model.encode([query])
    distances, indices = _index.search(np.array(query_embedding).astype('float32'), top_k)
    
    results = []
    for i in indices[0]:
        if i < len(_destinations_list):
            results.append(_destinations_list[i])
            
    return results

if __name__ == "__main__":
    build_faiss_index()
    print(retrieve_destinations("northern lights and cold weather"))
