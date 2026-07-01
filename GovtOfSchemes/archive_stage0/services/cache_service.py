import json
import os

CACHE_PATH = os.path.join("database", "cached_schemes.json")

def get_cached_result(query):
    """
    Check if the query is already in the cache.
    """
    if not os.path.exists(CACHE_PATH):
        return None
        
    try:
        with open(CACHE_PATH, "r") as f:
            cache = json.load(f)
            return cache.get(query.lower())
    except Exception as e:
        print(f"Cache read error: {e}")
        return None

def save_to_cache(query, results):
    """
    Save the search results for a query to the cache.
    """
    cache = {}
    if os.path.exists(CACHE_PATH):
        try:
            with open(CACHE_PATH, "r") as f:
                cache = json.load(f)
        except Exception:
            pass
            
    cache[query.lower()] = results
    
    try:
        with open(CACHE_PATH, "w") as f:
            json.dump(cache, f, indent=4)
    except Exception as e:
        print(f"Cache write error: {e}")
