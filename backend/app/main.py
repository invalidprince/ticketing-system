from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import tickets

app = FastAPI(title="Ticketing System (Minimal)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# create tables on startup (dev)
Base.metadata.create_all(bind=engine)

@app.get("/healthz")
def health():
    return {"ok": True}

app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
