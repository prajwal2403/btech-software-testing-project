from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
import database
from routers_with_fallback import router
import uvicorn

app = FastAPI(title="Online Feedback Collection System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables if they don't exist (disabled during startup)
# We'll create tables when we first use the database
# models.Base.metadata.create_all(bind=database.engine)

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Online Feedback Collection System API", "status": "running"}

@app.get("/health")
def health_check():
    try:
        # Test database connection
        db = database.SessionLocal()
        db.execute("SELECT 1 FROM DUAL")
        db.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "healthy", "database": "disconnected", "error": str(e)}
