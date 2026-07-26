import json
import os
import redis

# Railway automatically injects REDIS_URL when you add a Redis database
redis_url = os.environ.get("REDIS_URL")
if redis_url:
    redis_client = redis.Redis.from_url(redis_url, decode_responses=True)
else:
    redis_host = os.environ.get("REDIS_HOST", "localhost")
    redis_client = redis.Redis(host=redis_host, port=6379, decode_responses=True)

def write_state(data):
    try:
        redis_client.set("system_state", json.dumps(data))
    except Exception as e:
        print(f"Redis write error: {e}")

def read_state():
    try:
        data = redis_client.get("system_state")
        if data:
            return json.loads(data)
        return None
    except Exception as e:
        return None