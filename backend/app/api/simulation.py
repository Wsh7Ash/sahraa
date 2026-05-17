from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class SimulationStart(BaseModel):
    scenario: str
    duration: int
    location: str

class SimulationResponse(BaseModel):
    simulation_id: str
    status: str
    initial_state: dict

@router.post("/simulation/start", response_model=SimulationResponse)
async def start_simulation(request: SimulationStart):
    # In production, this would start the actual simulation
    return SimulationResponse(
        simulation_id="sim_123",
        status="running",
        initial_state={
            "temperature": 35,
            "humidity": 15,
            "wildlife_population": 500
        }
    )

@router.get("/simulation/{id}/state")
async def get_simulation_state(id: str):
    # In production, this would return actual simulation state
    return {
        "simulation_id": id,
        "day": 50,
        "temperature": 38,
        "dune_position": [100, 200],
        "wildlife": {
            "oryx": 120,
            "gazelle": 280,
            "fox": 45
        },
        "oasis_water_level": 75
    }
