from pydantic import BaseModel


class OilGasBase(BaseModel):
    country_id: int
    oil_extraction: float
    natural_gas_extraction: float
    oilfield_services: float
    geological_expedition: float

class MiningIndustryBase(BaseModel):
    country_id: int
    iron_ore_mining: float
    gold_ore_mining: float
    coal_mining: float
    bauxite_mining: float
    rare_earth_metal_mining: float
    uranium_mining: float
    salt_mining: float
    quarrying_construction_stones_mining: float

class AgricultureBase(BaseModel):
    country_id: int
    crop_farming: float
    livestock_farming: float
    poultry_farming: float
    fishing: float
    aquaculture: float
    forestry: float