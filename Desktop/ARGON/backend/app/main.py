from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import auth

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
from app.api.routes import debate
app.include_router(debate.router, prefix=f"{settings.API_V1_STR}/debate", tags=["debate"])

@app.get("/")
async def root():
    return {"message": "ARGON Online. Prepare your arguments."}
