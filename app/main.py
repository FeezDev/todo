from fastapi import FastAPI
from app.database import Base, engine
from app.models import note, user
from app.routers import note, user
from fastapi.middleware.cors import CORSMiddleware

# Create database tables
Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Notes API",
    description="A simple API for managing notes and users",
    version="1.0.0"
)

origins=["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # or use ["*"] for all origins (during dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Initialize FastAPI app


# Include routers
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(note.router, prefix="/notes", tags=["Notes"])

# Root route
@app.get("/")
def root():
    return {"message": "Welcome to the Notes API"}
