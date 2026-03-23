from pydantic import BaseModel


class DecisionMakingSectorBase(BaseModel):
    country_id: int
    government_sector: float
    international_organizations: float
    non_profit_organizations: float
    executive_leadership: float

