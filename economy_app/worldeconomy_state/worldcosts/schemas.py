from pydantic import BaseModel


class ResourcesCostBase(BaseModel):
    year: int
    oil: float
    gold: float
    gas: float
