from app.cache.redis_client import redis_client
import json


CACHE_TTL =3600  # 1 hour

def get_cached_response(query):
    cache_key = f"query:{query.strip().lower()}"

    result = redis_client.get(cache_key)

    if result:
        return json.loads(result)
    
    return None


def save_cached_response(query,response):
    cache_key = f"query:{query.strip().lower()}"

    redis_client.setex(cache_key, CACHE_TTL,json.dumps(response))