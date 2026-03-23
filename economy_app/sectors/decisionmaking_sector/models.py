from sqlalchemy import String, Integer, ForeignKey, Float, Column
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base

class DecisionMakingSector(Base):
    __tablename__ = 'sectors'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    government_sector: Mapped[float] = mapped_column(Float)
    international_organizations: Mapped[float] = mapped_column(Float)
    non_profit_organizations: Mapped[float] = mapped_column(Float)
    executive_leadership: Mapped[float] = mapped_column(Float)
