from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from crud import get, create, update, delete
from database import get_db
from worldeconomy_state.worldcosts.models import ResourcesCost
from worldeconomy_state.worldcosts.schemas import ResourcesCostBase

costs_router = APIRouter()

@costs_router.get("/costs/{id}", response_model=ResourcesCostBase, tags=["Resources"])
def get_cost(id: int, db: Session = Depends(get_db)):
    return get(db, ResourcesCost, id)

@costs_router.post("/costs", response_model=ResourcesCostBase, tags=["Resources"])
def create_cost(costs_data: ResourcesCostBase ,db: Session = Depends(get_db)):
    costs = create(db, ResourcesCost , year=costs_data.year,
                        oil=costs_data.oil,
                        gold=costs_data.gold,
                        gas=costs_data.gas,
                   )
    return costs

@costs_router.patch("/costs/{id}", response_model=ResourcesCostBase, tags=["Resources"])
def update_cost(id: int, new_data: ResourcesCostBase, db: Session = Depends(get_db) ):
    new_data = new_data.model_dump(exclude_unset=True)
    costs = update(db, ResourcesCost, id, **new_data)
    return costs

@costs_router.delete("/costs/{id}", tags=["Resources"])
def delete_cost(id: int, db: Session = Depends(get_db)):
    delete(db, ResourcesCost, id)
    return f"Cost {id} deleted"