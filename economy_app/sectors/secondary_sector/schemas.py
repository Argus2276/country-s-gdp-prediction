from pydantic import BaseModel


class MetallurgyBase(BaseModel):
    country_id: int
    ferrous_metallurgy_id: float
    nonferrous_metallurgy_id: float
    alloy_production: float

class ChemicalIndustryBase(BaseModel):
    country_id: int
    petrochemical: float
    plastics_production: float
    fertilizer_production: float
    dye_manufacturing: float
    household_chemicals_production: float
    pharmaceutical_production: float

class MechanicalEngineeringBase(BaseModel):
    country_id: int
    automobile_manufacturing: float
    aerospace_industry: float
    ship_building: float
    machine_tools_manufacturing: float
    industrial_equipment_manufacturing: float

class ElectronicsBase(BaseModel):
    country_id: int
    semiconductors_manufacturing: float
    computer_production: float
    smartphone_manufacturing: float
    telecommunication_equipment_production: float

class FoodIndustryBase(BaseModel):
    country_id: int
    meat_processing: float
    dairy_production: float
    beverage_manufacturing: float
    confectionery_production: float
    processed_foods: float

class LightIndustryBase(BaseModel):
    country_id: int
    textile_production: float
    clothing_manufacturing: float
    footwear_manufacturing: float
    leather_industry: float

class ConstructionBase(BaseModel):
    country_id: int
    residential_construction: float
    commercial_construction: float
    infrastructure: float
