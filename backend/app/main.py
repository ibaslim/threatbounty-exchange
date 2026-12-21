import os

import psycopg
import redis

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Threat-Bounty API")


@app.get("/api")
def root():
    return {"message": "Threat-Bounty API is running"}


@app.get("/api/health")
def health_check():
    try:
        with psycopg.connect(
            host=os.environ["POSTGRES_HOST"],
            dbname=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"],
            connect_timeout=3,
        ) as connection:
            connection.execute("SELECT 1")

        with redis.Redis(
            host=os.environ["REDIS_HOST"],
            port=6379,
            socket_timeout=3,
            socket_connect_timeout=3,
        ) as client:
            client.ping()

    except (psycopg.Error, redis.RedisError):
        raise HTTPException(
            status_code=503,
            detail="A database service is unavailable",
        )

    return {
        "backend": "healthy",
        "postgres": "connected",
        "redis": "connected",
    }