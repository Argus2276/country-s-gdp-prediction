from fastapi import FastAPI, APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from countries.models import Regions, Countries
from countries.schemas import RegionCreateGetUpdate, CountriesBase
from crud import create, get, update, delete, get_all
from database import get_db

router = APIRouter()

@router.post("/regions/", response_model=RegionCreateGetUpdate, tags=["Regions"])
def create_region(region_data: RegionCreateGetUpdate, db: Session = Depends(get_db)):
    region = create(db, Regions, name=region_data.name)
    return region

@router.get("/regions/{id}", response_model=RegionCreateGetUpdate, tags=["Regions"])
def get_region(id: int, db: Session = Depends(get_db)):
    return get(db, Regions, id)

@router.get("/regions/",  tags=["Regions"])
def list_regions(db: Session = Depends(get_db)):
    return get_all(db, Regions)

@router.put("/regions/{id}", response_model=RegionCreateGetUpdate, tags=["Regions"])
def update_region(id: int, new_data: RegionCreateGetUpdate, db: Session = Depends(get_db)):
    region = update(db, Regions, id, name=new_data.name)
    return region

@router.delete("/regions/{id}", tags=["Regions"])
def delete_region(id: int, db: Session = Depends(get_db)):
    delete(db, Regions, id)
    return f"Region {id} was successfully deleted"

@router.get("/countries/{id}", response_model=CountriesBase, tags=["Countries"])
def get_country(id: int, db: Session = Depends(get_db)):
    return get(db, Countries, id)



@router.post("/countries/", response_model=CountriesBase, tags=["Countries"])
def create_country(country_data: CountriesBase, db: Session = Depends(get_db)):
    country = create(db, Countries, name=country_data.name,
                                    region_id=country_data.region_id,
                                    population=country_data.population,
                                    gdp=country_data.gdp,
                                    gdp_per_capita=country_data.gdp_per_capita,
                                    inflation=country_data.inflation,
                                    sum_of_export=country_data.sum_of_export,
                                    sum_of_import=country_data.sum_of_import,
                                    government_debt=country_data.government_debt,
                                    hdi=country_data.hdi
                     )
    return country

@router.patch("/countries/{id}", response_model=CountriesBase, tags=["Countries"])
def update_country(id: int, new_data: CountriesBase, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    country = update(db, Countries, id, **new_data)
    return country

@router.delete("/countries/{id}", tags=["Countries"])
def delete_country(id: int, db: Session = Depends(get_db)):
    delete(db, Countries, id)
    return f"Country {id} was successfully deleted"