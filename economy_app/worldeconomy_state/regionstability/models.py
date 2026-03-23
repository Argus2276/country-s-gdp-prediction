from sqlalchemy import Integer, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from economy_app.database import Base

class RegionState(Base):
    __tablename__ = "region_states"
    id: Mapped[int] = mapped_column(primary_key=True)
    year: Mapped[int] = mapped_column()
    region_id: Mapped[int] = mapped_column(Integer, ForeignKey('regions.id'))
    is_war: Mapped[bool] = mapped_column(Boolean)
    is_civil_war: Mapped[bool] = mapped_column(Boolean)
