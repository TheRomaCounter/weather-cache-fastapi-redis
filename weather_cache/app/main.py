import json
import os
import random
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import redis.asyncio as aioredis
from app.config import settings

redis_client = None

CITIES = {
    "moscow": "Moscow",
    "london": "London",
    "new-york": "New York",
    "tokyo": "Tokyo"
}

@asynccontextmanager
async def lifespan(app: FastAPI):
    global redis_client
    redis_client = aioredis.from_url(settings.REDIS_URL, decode_responses=True)
    yield
    await redis_client.close()

app = FastAPI(title="Weather Cache API", version="1.0.0", lifespan=lifespan)

@app.get("/", response_class=HTMLResponse)
async def serve_home_page():
    template_path = os.path.join("app", "templates", "index.html")
    with open(template_path, "r", encoding="utf-8") as f:
        return f.read()

@app.get("/api/weather/{city}")
async def get_weather(city: str):
    city_key = city.lower().strip()
    if city_key not in CITIES:
        raise HTTPException(status_code=404, detail="City not supported.")
    
    # 1. Проверяем кэш Redis
    cached_data = await redis_client.get(city_key)
    if cached_data:
        return {"source": "cache", "data": json.loads(cached_data)}
    
    # 2. Локальная генерация данных вместо внешнего API
    generated_temp = round(random.uniform(-10.0, 35.0), 1)
    generated_wind = round(random.uniform(2.0, 25.0), 1)
    
    result = {
        "city": CITIES[city_key],
        "temperature": generated_temp,
        "windspeed": generated_wind
    }
    
    # 3. Сохраняем в кэш на 10 минут
    await redis_client.set(city_key, json.dumps(result), ex=600)
    
    return {"source": "api", "data": result}
