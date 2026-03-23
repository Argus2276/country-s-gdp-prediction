from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.secondary_sector.models import Metallurgy, ChemicalIndustry, MechanicalEngineering, Electronics, \
    FoodIndustry, LightIndustry, Construction
from sectors.secondary_sector.schemas import MetallurgyBase, ChemicalIndustryBase, MechanicalEngineeringBase, \
    ElectronicsBase, FoodIndustryBase, LightIndustryBase, ConstructionBase

secondary_sector_router = APIRouter()

@secondary_sector_router.get('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def get_metallurgy(id: int, db: Session = Depends(get_db)):
    metallurgy = get(db, Metallurgy, id)
    return metallurgy

@secondary_sector_router.post('/Metallurgy/', response_model=MetallurgyBase, tags=['Metallurgy'])
def create_metallurgy(metallurgy_data: MetallurgyBase, db: Session = Depends(get_db)):
    metallurgy = create(db, Metallurgy, country_id=metallurgy_data.country_id,
                        ferrous_metallurgy=metallurgy_data.ferrous_metallurgy,
                        nonferrous_metallurgy=metallurgy_data.non_ferrous_metallurgy,
                        alloy_production=metallurgy_data.alloy_production,

                     )
    return metallurgy

@secondary_sector_router.patch('/Metallurgy/{id}', response_model=MetallurgyBase, tags=['Metallurgy'])
def update_metallurgy(new_data: MetallurgyBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_metallurgy = update(db, Metallurgy, id, **new_data)
    return new_metallurgy

@secondary_sector_router.delete('/Metallurgy/{id}', tags=['Metallurgy'])
def delete_metallurgy(id: int, db: Session = Depends(get_db)):
    delete(db, Metallurgy, id)
    return f"Metallurgy {id} was successfully deleted"



@secondary_sector_router.get('/ChemicalIndustry/{id}', response_model=ChemicalIndustryBase, tags=['ChemicalIndustry'])
def get_chemical_industry(id: int, db: Session = Depends(get_db)):
    chemical_industry = get(db, ChemicalIndustry, id)
    return chemical_industry

@secondary_sector_router.post('/ChemicalIndustry/', response_model=ChemicalIndustryBase, tags=['ChemicalIndustry'])
def create_chemical_industry(chemical_industry_data: ChemicalIndustryBase, db: Session = Depends(get_db)):
    chemical_industry = create(db, ChemicalIndustry, country_id=chemical_industry_data.country_id,
                               petrochemical=chemical_industry_data.petrochemical,
                               plastics_production=chemical_industry_data.plastics_production,
                               fertilizer_production=chemical_industry_data.fertilizer_production,
                               dye_manufacturing=chemical_industry_data.dye_manufacturing,
                               household_chemical_production=chemical_industry_data.household_chemical_production,
                               pharmaceutical_production=chemical_industry_data.pharmaceutical_production,
                     )
    return chemical_industry

@secondary_sector_router.patch('/ChemicalIndustry/{id}', response_model=ChemicalIndustryBase, tags=['ChemicalIndustry'])
def update_chemical_industry(new_data: ChemicalIndustryBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_chemical_industry = update(db, ChemicalIndustry, id, **new_data)
    return new_chemical_industry

@secondary_sector_router.delete('/ChemicalIndustry/{id}', tags=['ChemicalIndustry'])
def delete_chemical_industry(id: int, db: Session = Depends(get_db)):
    delete(db, ChemicalIndustry, id)
    return f"ChemicalIndustry {id} was successfully deleted"




@secondary_sector_router.get('/MechanicalEngineering/{id}', response_model=MechanicalEngineeringBase, tags=['MechanicalEngineering'])
def get_mechanical_engineering(id: int, db: Session = Depends(get_db)):
    mechanical_engineering = get(db, MechanicalEngineering, id)
    return mechanical_engineering

@secondary_sector_router.post('/MechanicalEngineering/', response_model=MechanicalEngineeringBase, tags=['MechanicalEngineering'])
def create_mechanical_engineering(mechanical_engineering_data: MechanicalEngineeringBase, db: Session = Depends(get_db)):
    mechanical_engineering = create(db, MechanicalEngineering, country_id=mechanical_engineering_data.country_id,
                                    automobile_manufacturing=mechanical_engineering_data.automobile_manufacturing,
                                    aerospace_industry=mechanical_engineering_data.aerospace_industry,
                                    ship_building=mechanical_engineering_data.ship_building,
                                    machine_tools_manufacturing=mechanical_engineering_data.machine_tools_manufacturing,
                                    industrial_equipment_manufacturing=mechanical_engineering_data.inductive_equipment_manufacturing,
                     )
    return mechanical_engineering

@secondary_sector_router.patch('/MechanicalEngineering/{id}', response_model=MechanicalEngineeringBase, tags=['MechanicalEngineering'])
def update_mechanical_engineering(new_data: MechanicalEngineeringBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_mechanical_engineering = update(db, MechanicalEngineering, id, **new_data)
    return new_mechanical_engineering

@secondary_sector_router.delete('/MechanicalEngineering/{id}', tags=['MechanicalEngineering'])
def delete_mechanical_engineering(id: int, db: Session = Depends(get_db)):
    delete(db, MechanicalEngineering, id)
    return f"MechanicalEngineering {id} was successfully deleted"



@secondary_sector_router.get('/Electronics/{id}', response_model=ElectronicsBase, tags=['Electronics'])
def get_electronics(id: int, db: Session = Depends(get_db)):
    electronics = get(db, Electronics, id)
    return electronics

@secondary_sector_router.post('/Electronics/', response_model=ElectronicsBase, tags=['Electronics'])
def create_electronics(electronics_data: ElectronicsBase, db: Session = Depends(get_db)):
    electronics = create(db, Electronics, country_id=electronics_data.country_id,
                         semicunductors_manufacturing=electronics_data.semicunductors_manufacturing,
                         computer_production=electronics_data.computer_production,
                         smartphone_manufacturing=electronics_data.smartphone_manufacturing,
                         telecommunication_equipment_production=electronics_data.telecommunication_equipment_production,
                     )
    return electronics

@secondary_sector_router.patch('/Electronics/{id}', response_model=ElectronicsBase, tags=['Electronics'])
def update_electronics(new_data: ElectronicsBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_electronics = update(db, Electronics, id, **new_data)
    return new_electronics

@secondary_sector_router.delete('/Electronics/{id}', tags=['Electronics'])
def delete_electronics(id: int, db: Session = Depends(get_db)):
    delete(db, Electronics, id)
    return f"Electronics {id} was successfully deleted"




@secondary_sector_router.get('/FoodIndustry/{id}', response_model=FoodIndustryBase, tags=['FoodIndustry'])
def get_food_industry(id: int, db: Session = Depends(get_db)):
    food_industry = get(db, FoodIndustry, id)
    return food_industry

@secondary_sector_router.post('/FoodIndustry/', response_model=FoodIndustryBase, tags=['FoodIndustry'])
def create_food_industry(food_industry_data: FoodIndustryBase, db: Session = Depends(get_db)):
    food_industry = create(db, FoodIndustry, country_id=food_industry_data.country_id,
                           meat_processing=food_industry_data.meat_processing,
                           dairy_production=food_industry_data.dairy_production,
                           beverage_manufacturing=food_industry_data.beverage_manufacturing,
                           confectionery_production=food_industry_data.confectionery_production,
                           processed_foods=food_industry_data.processed_foods,
                     )
    return food_industry

@secondary_sector_router.patch('/FoodIndustry/{id}', response_model=FoodIndustryBase, tags=['FoodIndustry'])
def update_food_industry(new_data: FoodIndustryBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_food_industry = update(db, FoodIndustry, id, **new_data)
    return new_food_industry

@secondary_sector_router.delete('/FoodIndustry/{id}', tags=['FoodIndustry'])
def delete_food_industry(id: int, db: Session = Depends(get_db)):
    delete(db, FoodIndustry, id)
    return f"FoodIndustry {id} was successfully deleted"




@secondary_sector_router.get('/LightIndustry/{id}', response_model=LightIndustryBase, tags=['LightIndustry'])
def get_light_industry(id: int, db: Session = Depends(get_db)):
    light_industry = get(db, LightIndustry, id)
    return light_industry

@secondary_sector_router.post('/LightIndustry/', response_model=LightIndustryBase, tags=['LightIndustry'])
def create_light_industry(light_industry_data: LightIndustryBase, db: Session = Depends(get_db)):
    light_industry = create(db, LightIndustry, country_id=light_industry_data.country_id,
                            textile_production=light_industry_data.textile_production,
                            clothing_manufacturing=light_industry_data.clothing_manufacturing,
                            footwear_manufacturing=light_industry_data.footwear_manufacturing,
                            leather_industry=light_industry_data.leather_industry,
                     )
    return light_industry

@secondary_sector_router.patch('/LightIndustry/{id}', response_model=LightIndustryBase, tags=['LightIndustry'])
def update_light_industry(new_data: LightIndustryBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_light_industry = update(db, LightIndustry, id, **new_data)
    return new_light_industry

@secondary_sector_router.delete('/LightIndustry/{id}', tags=['LightIndustry'])
def delete_light_industry(id: int, db: Session = Depends(get_db)):
    delete(db, LightIndustry, id)
    return f"LightIndustry {id} was successfully deleted"




@secondary_sector_router.get('/Construction/{id}', response_model=ConstructionBase, tags=['Construction'])
def get_construction(id: int, db: Session = Depends(get_db)):
    construction = get(db, Construction, id)
    return construction

@secondary_sector_router.post('/Construction/', response_model=ConstructionBase, tags=['Construction'])
def create_construction(construction_data: ConstructionBase, db: Session = Depends(get_db)):
    construction = create(db, Construction, country_id=construction_data.country_id,
                          residential_construction=construction_data.residential_construction,
                          commercial_construction=construction_data.commercial_construction,
                          infrastructure=construction_data.infrastructure,
                     )
    return construction

@secondary_sector_router.patch('/Construction/{id}', response_model=ConstructionBase, tags=['Construction'])
def update_construction(new_data: ConstructionBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_construction = update(db, Construction, id, **new_data)
    return new_construction

@secondary_sector_router.delete('/Construction/{id}', tags=['Construction'])
def delete_construction(id: int, db: Session = Depends(get_db)):
    delete(db, Construction, id)
    return f"Construction {id} was successfully deleted"