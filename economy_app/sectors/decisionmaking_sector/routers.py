from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.decisionmaking_sector.models import DecisionMakingSector
from sectors.decisionmaking_sector.schemas import DecisionMakingSectorBase
from sectors.information_sector.models import Information
from sectors.information_sector.schemas import InformationBase

decision_making_sector_router = APIRouter()

@decision_making_sector_router.get('/DecisionMakingSector/{id}', response_model=DecisionMakingSectorBase, tags=['DecisionMakingSector'])
def get_decision_making_sector(id: int, db: Session = Depends(get_db)):
    decision_making_sector = get(db, DecisionMakingSector, id)
    return decision_making_sector

@decision_making_sector_router.post('/DecisionMakingSector/', response_model=DecisionMakingSectorBase, tags=['DecisionMakingSector'])
def create_decision_making_sector(decision_making_sector_data: DecisionMakingSectorBase, db: Session = Depends(get_db)):
    decision_making_sector = create(db, DecisionMakingSector, country_id=decision_making_sector_data.country_id,
                                    government_sector_id=decision_making_sector_data.government_sector_id,
                                    international_organizations=decision_making_sector_data.international_organizations,
                                    non_profit_organizations=decision_making_sector_data.non_profit_organizations,
                                    executive_leadership=decision_making_sector_data.executive_leadership
                     )
    return decision_making_sector

@decision_making_sector_router.patch('/DecisionMakingSector/{id}', response_model=DecisionMakingSectorBase, tags=['DecisionMakingSector'])
def update_decision_making_sector(new_data: DecisionMakingSectorBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_decision_making_sector = update(db, DecisionMakingSector, id, **new_data)
    return new_decision_making_sector

@decision_making_sector_router.delete('/DecisionMakingSector/{id}', tags=['DecisionMakingSector'])
def delete_decision_making_sector(id: int, db: Session = Depends(get_db)):
    delete(db, DecisionMakingSector, id)
    return f"DecisionMakingSector {id} was successfully deleted"