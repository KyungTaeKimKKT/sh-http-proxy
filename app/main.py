from fastapi import FastAPI, HTTPException
import redis.asyncio as redis
import httpx
import json

from api.routes.cached_proxy import router as cache_get_router

app = FastAPI()
app.include_router(cache_get_router)



@app.get("/")
async def root():
    return {"message": "Hello World from FastAPI"}
