from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.primary_sector.models import OilGas, MiningIndustry, Agriculture
from sectors.primary_sector.schemas import OilGasBase, MiningIndustryBase, AgricultureBase

primary_sector_router = APIRouter()

@primary_sector_router.get('/OilGas/{id}', response_model=OilGasBase, tags=['OilGas'])
def get_oil_gas(id: int, db: Session = Depends(get_db)):
    oil_gas = get(db, OilGas, id)
    return oil_gas

@primary_sector_router.post('/OilGas/', response_model=OilGasBase, tags=['OilGas'])
def create_oil_gas(oil_gas_data: OilGasBase, db: Session = Depends(get_db)):
    oil_gas = create(db, OilGas, country_id=oil_gas_data.country_id,
                                 oil_extraction_rate=oil_gas_data.oil_extraction_rate,
                                 natural_gas_extraction_rate=oil_gas_data.natural_gas_extraction_rate,
                                 oilfield_services=oil_gas_data.oilfield_services,
                                 geological_expedition_rate=oil_gas_data.geological_expedition_rate,
                     )
    return oil_gas

@primary_sector_router.patch('/OilGas/{id}', response_model=OilGasBase, tags=['OilGas'])
def update_oil_gas(new_data: OilGasBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_oil_gas = update(db, OilGas, id, **new_data)
    return new_oil_gas

@primary_sector_router.delete('/OilGas/{id}', tags=['OilGas'])
def delete_oil_gas(id: int, db: Session = Depends(get_db)):
    delete(db, OilGas, id)
    return f"OilGas {id} was successfully deleted"




@primary_sector_router.get('/MiningIndustry/{id}', response_model=MiningIndustryBase, tags=['MiningIndustry'])
def get_mining_industry(id: int, db: Session = Depends(get_db)):
    mining_industry = get(db, OilGas, id)
    return mining_industry

@primary_sector_router.post('/MiningIndustry/', response_model=MiningIndustryBase, tags=['MiningIndustry'])
def create_mining_industry(mining_industry_data: MiningIndustryBase, db: Session = Depends(get_db)):
    mining_industry = create(db, MiningIndustry, country_id=mining_industry_data.country_id,
                             iron_ore_mining=mining_industry_data.iron_ore_mining,
                             gold_ore_mining=mining_industry_data.gold_ore_mining,
                             coal_mining=mining_industry_data.coal_mining,
                             bauxite_mining=mining_industry_data.bauxite_mining,
                             rare_earth_metal_mining=mining_industry_data.rare_ear_metal_mining,
                             uranium_mining=mining_industry_data.uranium_mining,
                             salt_mining=mining_industry_data.salt_mining,
                             quarrying_construction_stones_mining=mining_industry_data.quarrying_construction_stones_mining,
                     )
    return mining_industry

@primary_sector_router.patch('/MiningIndustry/{id}', response_model=MiningIndustryBase, tags=['MiningIndustry'])
def update_mining_industry(new_data: MiningIndustryBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_mining_industry = update(db, MiningIndustry, id, **new_data)
    return new_mining_industry

@primary_sector_router.delete('/MiningIndustry/{id}', tags=['MiningIndustry'])
def delete_mining_industry(id: int, db: Session = Depends(get_db)):
    delete(db, MiningIndustry, id)
    return f"MiningIndustry {id} was successfully deleted"




@primary_sector_router.get('/Agriculture/{id}', response_model=AgricultureBase, tags=['Agriculture'])
def get_agriculture(id: int, db: Session = Depends(get_db)):
    agriculture = get(db, Agriculture, id)
    return agriculture

@primary_sector_router.post('/Agriculture/', response_model=AgricultureBase, tags=['Agriculture'])
def create_agriculture(agriculture_data: AgricultureBase, db: Session = Depends(get_db)):
    agriculture = create(db, MiningIndustry, country_id=agriculture_data.country_id,
                         crop_farming=agriculture_data.crop_farming,
                         livestock_farming=agriculture_data.livestock_farming,
                         poultry_farming=agriculture_data.poultry_farming,
                         fishing=agriculture_data.fishing,
                         aquaculture=agriculture_data.aquaculture,
                         forestry=agriculture_data.forestry,
                     )
    return agriculture

@primary_sector_router.patch('/Agriculture/{id}', response_model=AgricultureBase, tags=['Agriculture'])
def update_agriculture(new_data: AgricultureBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_agriculture = update(db, Agriculture, id, **new_data)
    return new_agriculture

@primary_sector_router.delete('/Agriculture/{id}', tags=['Agriculture'])
def delete_agriculture(id: int, db: Session = Depends(get_db)):
    delete(db, Agriculture, id)
    return f"Agriculture {id} was successfully deleted"