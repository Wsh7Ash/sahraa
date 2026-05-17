# Sahraa - Desert Ecosystem Simulator

## Overview

Sahraa is an open-source desert ecosystem simulator for education and research. It models Arabian desert ecosystems including dunes, oases, wildlife, and climate patterns.

## Problem Statement

Desert ecosystems are complex and fragile. Climate change and human activity threaten these ecosystems. Educational tools for understanding desert dynamics are limited, especially for MENA students.

## Solution

An interactive simulator that:
- Models Arabian desert ecosystems realistically
- Simulates climate patterns and dune formation
- Tracks wildlife populations and migration
- Visualizes oasis water dynamics
- Educational scenarios for students
- Research tool for ecologists

## Tech Stack

### Simulation Engine (Python)
- **Python** - Core simulation logic
- **NumPy** - Numerical computations
- **Matplotlib** - Data visualization
- **Pandas** - Data management

### Web Interface (React)
- **React 18** with TypeScript
- **D3.js** - Interactive visualizations
- **Three.js** - 3D terrain rendering
- **TailwindCSS** - Styling

### Backend (Python)
- **FastAPI** - API framework
- **Redis** - Caching simulation state
- **PostgreSQL** - Data persistence

## Installation

### Simulation Engine

```bash
cd simulation
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Web Interface

```bash
cd web-interface
npm install
npm start
```

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Project Structure

```
sahraa/
├── simulation/
│   ├── main.py
│   ├── ecosystem.py
│   ├── climate.py
│   ├── wildlife.py
│   ├── dunes.py
│   └── oasis.py
├── web-interface/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── TerrainView.tsx
│   │   │   ├── ClimateChart.tsx
│   │   │   └── WildlifeTracker.tsx
│   │   └── lib/
│   │       └── api.ts
│   └── package.json
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── simulation.py
│   │   │   └── scenarios.py
│   │   └── db/
│   │       └── models.py
│   └── requirements.txt
└── README.md
```

## Features

### Ecosystem Modeling
- Dune formation and migration
- Oasis water table dynamics
- Vegetation growth patterns
- Wildlife population dynamics
- Predator-prey relationships

### Climate Simulation
- Temperature variations
- Rainfall patterns
- Wind direction and speed
- Sandstorm events
- Seasonal changes

### Wildlife Tracking
- Arabian Oryx populations
- Sand gazelle herds
- Desert fox territories
- Bird migration patterns
- Insect populations

### Educational Scenarios
- Climate change impact
- Human activity effects
- Conservation strategies
- Restoration projects
- Species reintroduction

## API Documentation

### Start Simulation

**POST** `/api/simulation/start`

```json
{
  "scenario": "climate_change",
  "duration": 365,
  "location": "rub_al_khali"
}
```

**Response:**

```json
{
  "simulation_id": "sim_123",
  "status": "running",
  "initial_state": {
    "temperature": 35,
    "humidity": 15,
    "wildlife_population": 500
  }
}
```

### Get Simulation State

**GET** `/api/simulation/{id}/state`

**Response:**

```json
{
  "simulation_id": "sim_123",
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
```

## Contributing

### For Ecologists
- Validate simulation accuracy
- Add species data
- Improve climate models
- Contribute field data

### For Educators
- Create educational scenarios
- Develop lesson plans
- Add assessment tools
- Translate content

### For Developers
- Improve simulation performance
- Add visualization features
- Optimize rendering
- Create mobile app

## License

MIT License - See LICENSE file for details

## Target Ecosystems

- **Rub' al Khali** - Empty Quarter, Saudi Arabia
- **Arabian Desert** - Saudi Arabia, Oman, UAE
- **Nefud Desert** - Northern Saudi Arabia
- **Wadi Rum** - Jordan
- **Sinai Desert** - Egypt

## Educational Use

Sahraa is designed for:
- Middle school students (ages 11-14)
- High school biology classes
- University ecology courses
- Environmental science programs
- Public education programs

## Research Applications

- Climate change impact studies
- Conservation planning
- Species reintroduction modeling
- Desertification research
- Water resource management

## Roadmap

- [ ] Mobile app for field use
- [ ] VR/AR visualization
- [ ] Multiplayer scenarios
- [ ] Real-time satellite data integration
- [ ] Machine learning for prediction
- [ ] Collaborative research platform

## Performance

- **Simulation Speed**: 1 day = 0.1s real-time
- **Memory Usage**: < 500MB for large simulations
- **Max Entities**: 10,000 wildlife units
- **Terrain Resolution**: 1m per grid cell

## Contact

- GitHub: https://github.com/Wsh7Ash/sahraa
- Issues: https://github.com/Wsh7Ash/sahraa/issues

## Acknowledgments

- Saudi Wildlife Authority
- UAE Ministry of Climate Change
- Desert Research Center
- Local ecologists and researchers
- Educational institutions in MENA
