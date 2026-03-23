from pydantic import BaseModel


class RegionStateBase(BaseModel):
    year: int
    region_id: int
    is_war: bool
    is_civil_war: bool