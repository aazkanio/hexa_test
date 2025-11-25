from fastapi import FastAPI
from app.core.settings import settings
# from app.routers import geoprocess, gee

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

# app.include_router(geoprocess.router)
# app.include_router(gee.router)

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/buffer")
async def post_file():
    file = await file.read()