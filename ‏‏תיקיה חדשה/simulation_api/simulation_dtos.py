from typing import Dict, List, Literal, Optional, Any, Tuple
from pydantic import BaseModel, Field

# --- Request DTOs ---

class SimulationRulesDTO(BaseModel):
    num_entries: int
    num_exits: int
    num_parking_spots: int

class SimulationRequest(BaseModel):
    # Grid source configuration
    source: Literal["generate", "load"]
    
    # For source="generate"
    width: Optional[int] = None
    height: Optional[int] = None
    rules: Optional[SimulationRulesDTO] = None
    
    # For source="load"
    parkingLotId: Optional[str] = None

    # Simulation parameters
    planning_horizon: int = 100
    goal_reserve_horizon: int = 200
    arrival_lambda: float = 0.3
    max_arriving_cars: int = 30
    initial_parked_cars: int = 2
    initial_active_cars: int = 0
    initial_active_exit_rate: float = 1.0  # Probability per step for an initial car to start exiting
    
    # Safety stop
    max_steps: int = 1000

# --- Response DTOs ---

class TimestepDTO(BaseModel):
    t: int
    # cars: car_id -> [x, y]
    cars: Dict[str, List[int]]

class SimulationMetaDTO(BaseModel):
    total_steps: int
    total_cars: int
    total_parked: int
    total_failed_plans: int

class SimulationResponse(BaseModel):
    grid: Dict[str, Any]
    timesteps: List[TimestepDTO]
    meta: SimulationMetaDTO
