from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import simulation, scenarios

app = FastAPI(
    title="Sahraa API",
    description="Desert Ecosystem Simulator API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(simulation.router, prefix="/api", tags=["simulation"])
app.include_router(scenarios.router, prefix="/api", tags=["scenarios"])

@app.get("/")
async def root():
    return {"message": "Sahraa API - Desert Ecosystem Simulator"}
