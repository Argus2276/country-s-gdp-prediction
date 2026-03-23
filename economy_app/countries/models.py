from sqlalchemy import String, Integer, ForeignKey, Float, BigInteger
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base


class Regions(Base):
    __tablename__ = "regions"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[String] = mapped_column(String(30), unique=True)

class Countries(Base):
    __tablename__ = "countries"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), unique=True)
    region_id: Mapped[int] = mapped_column(Integer, ForeignKey("regions.id"))
    population: Mapped[int] = mapped_column(Integer)
    gdp: Mapped[int] = mapped_column(BigInteger)
    gdp_per_capita: Mapped[int] = mapped_column(Integer)
    inflation: Mapped[float] = mapped_column(Float)
    sum_of_export: Mapped[int] = mapped_column(BigInteger)
    sum_of_import: Mapped[int] = mapped_column(BigInteger)
    government_debt: Mapped[int] = mapped_column(BigInteger)
    hdi: Mapped[float] = mapped_column(Float)



