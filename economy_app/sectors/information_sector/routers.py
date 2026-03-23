from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.information_sector.models import Information
from sectors.information_sector.schemas import InformationBase

information_sector_router = APIRouter()

@information_sector_router.get('/Information/{id}', response_model=InformationBase, tags=['Information'])
def get_information(id: int, db: Session = Depends(get_db)):
    information = get(db, Information, id)
    return information

@information_sector_router.post('/Information/', response_model=InformationBase, tags=['Information'])
def create_information(information_data: InformationBase, db: Session = Depends(get_db)):
    information = create(db, Information, country_id=information_data.country_id,
                         information_technology=information_data.information_technology,
                         artificial_intelligence=information_data.artificial_intelligence,
                         scientific_research=information_data.scientific_research,
                         data_analytics=information_data.data_analytics,
                         consulting=information_data.consulting,
                     )
    return information

@information_sector_router.patch('/Information/{id}', response_model=InformationBase, tags=['Information'])
def update_information(new_data: InformationBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_information = update(db, Information, id, **new_data)
    return new_information

@information_sector_router.delete('/Information/{id}', tags=['Information'])
def delete_information(id: int, db: Session = Depends(get_db)):
    delete(db, Information, id)
    return f"Information {id} was successfully deleted"