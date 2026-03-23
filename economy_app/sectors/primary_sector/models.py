from sqlalchemy import String, Integer, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base

class OilGas(Base):
    __tablename__ = "oil_gas"
    id: Mapped[int] = mapped_column(primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    oil_extraction: Mapped[float] = mapped_column(Float)
    natural_gas_extraction: Mapped[float] = mapped_column(Float)
    oilfield_services: Mapped[float] = mapped_column(Float)
    geological_expedition: Mapped[float] = mapped_column(Float)

class MiningIndustry(Base):
    __tablename__ = "mining_industry"
    id: Mapped[int] = mapped_column(primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    iron_ore_mining: Mapped[float] = mapped_column(Float)
    gold_ore_mining: Mapped[float] = mapped_column(Float)
    coal_mining: Mapped[float] = mapped_column(Float)
    bauxite_mining: Mapped[float] = mapped_column(Float)
    rare_earth_metal_mining: Mapped[float] = mapped_column(Float)
    uranium_mining: Mapped[float] = mapped_column(Float)
    salt_mining: Mapped[float] = mapped_column(Float)
    quarrying_construction_stones_mining: Mapped[float] = mapped_column(Float)

class Agriculture(Base):
    __tablename__ = "agriculture"
    id: Mapped[int] = mapped_column(primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    crop_farming: Mapped[float] = mapped_column(Float)
    livestock_farming: Mapped[float] = mapped_column(Float)
    poultry_farming: Mapped[float] = mapped_column(Float)
    fishing: Mapped[float] = mapped_column(Float)
    aquaculture: Mapped[float] = mapped_column(Float)
    forestry: Mapped[float] = mapped_column(Float)
