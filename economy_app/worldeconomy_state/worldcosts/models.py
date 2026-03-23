from sqlalchemy import Float, Integer
from sqlalchemy.orm import Mapped, mapped_column

from economy_app.database import Base

class ResourcesCost(Base):
    __tablename__ = "resources_costs"
    id: Mapped[int] = mapped_column(primary_key=True)
    year: Mapped[int] = mapped_column(Integer)
    oil: Mapped[float] = mapped_column(Float)
    gold: Mapped[float] = mapped_column(Float)
    gas: Mapped[float] = mapped_column(Float)
