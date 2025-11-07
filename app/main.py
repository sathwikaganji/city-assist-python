from fastapi import FastAPI
from app.api.routers import api

app = FastAPI(title="CityAssist ML API", version="1.0.0")
app.include_router(api)

@app.get("/health")
def health():
    return {"status":"ok"}
