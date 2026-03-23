from pydantic import BaseModel


class InformationBase(BaseModel):
    country_id: int
    information_technology: float
    artificial_intelligence: float
    scientific_research: float
    data_analytics: float
    consulting: float