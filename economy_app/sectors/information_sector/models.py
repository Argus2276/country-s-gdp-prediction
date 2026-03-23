from sqlalchemy import String, Integer, ForeignKey, Float, Column
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base

class Information(Base):
    __tablename__ = 'information'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    information_technology: Mapped[float] = mapped_column(Float)
    artificial_intelligence: Mapped[float] = mapped_column(Float)
    scientific_research: Mapped[float] = mapped_column(Float)
    data_analytics: Mapped[float] = mapped_column(Float)
    consulting: Mapped[float] = mapped_column(Float)

