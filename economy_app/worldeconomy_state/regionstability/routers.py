from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from crud import get, create, update, delete
from database import get_db
from worldeconomy_state.regionstability.models import RegionState
from worldeconomy_state.regionstability.schemas import RegionStateBase


reg_stab_router = APIRouter()

@reg_stab_router.get("/region_state/{id}", response_model=RegionStateBase, tags=["region_stability"])
def get_region_state(id: int, db: Session = Depends(get_db)):
    return get(db, RegionState, id)

@reg_stab_router.post("/region_state/", response_model=RegionStateBase, tags=["region_stability"])
def create_region_state(costs_data: RegionStateBase ,db: Session = Depends(get_db)):
    region_state = create(db, RegionState , year=costs_data.year,
                        region_id=costs_data.region_id,
                        is_war=costs_data.is_war,
                        is_civil_war=costs_data.is_civil_war,
                   )
    return region_state

@reg_stab_router.patch("/region_state/{id}", response_model=RegionStateBase, tags=["region_stability"])
def update_region_state(id: int, new_data: RegionStateBase, db: Session = Depends(get_db) ):
    new_data = new_data.model_dump(exclude_unset=True)
    region_state = update(db, RegionState, id, **new_data)
    return region_state

@reg_stab_router.delete("/region_state/{id}", tags=["region_stability"])
def delete_region_state(id: int, db: Session = Depends(get_db)):
    delete(db, RegionState, id)
    return f"Cost {id} deleted"