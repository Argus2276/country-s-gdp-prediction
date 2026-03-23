from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.secondary_sector.models import Metallurgy
from sectors.secondary_sector.schemas import MetallurgyBase

secondary_sectors_router = APIRouter()

@secondary_sectors_router.get('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def get_metallurgy(id: int, db: Session = Depends(get_db)):
    metallurgy = get(db, Metallurgy, id)
    return metallurgy

@secondary_sectors_router.post('/Metallurgy/', response_model=MetallurgyBase, tags=['Metallurgy'])
def create_metallurgy(metallurgy_data: MetallurgyBase, db: Session = Depends(get_db)):
    metallurgy = create(db, Metallurgy, country_id=metallurgy_data.country_id,
                        ferrous_metallurgy=metallurgy_data.ferrous_metallurgy,
                        nonferrous_metallurgy=metallurgy_data.non_ferrous_metallurgy,
                        alloy_production=metallurgy_data.alloy_production,

                     )
    return metallurgy

@secondary_sectors_router.patch('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def update_metallurgy(new_data: MetallurgyBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_metallurgy = update(db, Metallurgy, id, **new_data)
    return new_metallurgy

@secondary_sectors_router.delete('/Metallurgy/{id}', tags=['Metallurgy'])
def delete_metallurgy(id: int, db: Session = Depends(get_db)):
    delete(db, Metallurgy, id)
    return f"Metallurgy {id} was successfully deleted"



@secondary_sectors_router.get('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def get_metallurgy(id: int, db: Session = Depends(get_db)):
    metallurgy = get(db, Metallurgy, id)
    return metallurgy

@secondary_sectors_router.post('/Metallurgy/', response_model=MetallurgyBase, tags=['Metallurgy'])
def create_metallurgy(metallurgy_data: MetallurgyBase, db: Session = Depends(get_db)):
    metallurgy = create(db, Metallurgy, country_id=metallurgy_data.country_id,
                        ferrous_metallurgy=metallurgy_data.ferrous_metallurgy,
                        nonferrous_metallurgy=metallurgy_data.non_ferrous_metallurgy,
                        alloy_production=metallurgy_data.alloy_production,

                     )
    return metallurgy

@secondary_sectors_router.patch('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def update_metallurgy(new_data: MetallurgyBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_metallurgy = update(db, Metallurgy, id, **new_data)
    return new_metallurgy

@secondary_sectors_router.delete('/Metallurgy/{id}', tags=['Metallurgy'])
def delete_metallurgy(id: int, db: Session = Depends(get_db)):
    delete(db, Metallurgy, id)
    return f"Metallurgy {id} was successfully deleted"