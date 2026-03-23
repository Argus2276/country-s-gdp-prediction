from sqlalchemy import String, Integer, ForeignKey, Float, Column
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base

class Metallurgy(Base):
    __tablename__ = 'metallurgy'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    ferrous_metallurgy: Mapped[float] = mapped_column(Float)
    nonferrous_metallurgy: Mapped[float] = mapped_column(Float)
    alloy_production: Mapped[float] = mapped_column(Float)

class ChemicalIndustry(Base):
    __tablename__ = 'chemical_industry'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    petrochemical: Mapped[float] = mapped_column(Float)
    plastics_production: Mapped[float] = mapped_column(Float)
    fertilizer_production: Mapped[float] = mapped_column(Float)
    dye_manufacturing:Mapped[float] = mapped_column(Float)
    household_chemicals_production: Mapped[float] = mapped_column(Float)
    pharmaceutical_production: Mapped[float] = mapped_column(Float)

class MechanicalEngineering(Base):
    __tablename__ = 'mechanical_engineering'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    automobile_manufacturing: Mapped[float] = mapped_column(Float)
    aerospace_industry: Mapped[float] = mapped_column(Float)
    ship_building: Mapped[float] = mapped_column(Float)
    machine_tools_manufacturing: Mapped[float] = mapped_column(Float)
    industrial_equipment_manufacturing: Mapped[float] = mapped_column(Float)

class Electronics(Base):
    __tablename__ = 'electronics'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    semiconductors_manufacturing: Mapped[float] = mapped_column(Float)
    computer_production: Mapped[float] = mapped_column(Float)
    smartphone_manufacturing: Mapped[float] = mapped_column(Float)
    telecommunication_equipment_production: Mapped[float] = mapped_column(Float)

class FoodIndustry(Base):
    __tablename__ = 'food_industry'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    meat_processing: Mapped[float] = mapped_column(Float)
    dairy_production: Mapped[float] = mapped_column(Float)
    beverage_manufacturing: Mapped[float] = mapped_column(Float)
    confectionery_production: Mapped[float] = mapped_column(Float)
    processed_foods: Mapped[float] = mapped_column(Float)

class LightIndustry(Base):
    __tablename__ = 'light_industry'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    textile_production: Mapped[float] = mapped_column(Float)
    clothing_manufacturing: Mapped[float] = mapped_column(Float)
    footwear_manufacturing: Mapped[float] = mapped_column(Float)
    leather_industry: Mapped[float] = mapped_column(Float)

class Construction(Base):
    __tablename__ = 'construction'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    residential_construction: Mapped[float] = mapped_column(Float)
    commercial_construction: Mapped[float] = mapped_column(Float)
    infrastructure: Mapped[float] = mapped_column(Float)

