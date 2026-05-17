from fastapi import APIRouter

router = APIRouter()

@router.get("/scenarios")
async def get_scenarios():
    return {
        "scenarios": [
            {
                "id": "climate_change",
                "name": "Climate Change Impact",
                "description": "Simulate effects of increasing temperatures on desert ecosystem",
                "duration": 365
            },
            {
                "id": "conservation",
                "name": "Conservation Strategy",
                "description": "Test different conservation approaches",
                "duration": 365
            },
            {
                "id": "restoration",
                "name": "Ecosystem Restoration",
                "description": "Simulate restoration of degraded desert areas",
                "duration": 365
            }
        ]
    }
