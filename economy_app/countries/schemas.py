from pydantic import BaseModel


class RegionCreateGetUpdate(BaseModel):
    name: str

class CountriesBase(BaseModel):
    name: str
    region_id: int
    population: int
    gdp: int
    gdp_per_capita: int
    inflation: float
    sum_of_export: int
    sum_of_import: int
    government_debt: int
    hdi: float

