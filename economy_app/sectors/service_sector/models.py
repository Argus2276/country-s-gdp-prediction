from sqlalchemy import String, Integer, ForeignKey, Float, Column
from sqlalchemy.orm import Mapped, mapped_column
from economy_app.database import Base

class Finance(Base):
    __tablename__ = 'finance'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    banking: Mapped[float] = mapped_column(Float)
    investment_funds: Mapped[float] = mapped_column(Float)
    insurance: Mapped[float] = mapped_column(Float)
    stock_exchange: Mapped[float] = mapped_column(Float)

class Transportation(Base):
    __tablename__ = 'transportation'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    maritime_shipping: Mapped[float] = mapped_column(Float)
    aviation: Mapped[float] = mapped_column(Float)
    rail_transport: Mapped[float] = mapped_column(Float)
    freight_logistics: Mapped[float] = mapped_column(Float)

class Trade(Base):
    __tablename__ = 'trade'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    retail_trade: Mapped[float] = mapped_column(Float)
    wholesale_trade: Mapped[float] = mapped_column(Float)
    ecommerce: Mapped[float] = mapped_column(Float)

class Tourism(Base):
    __tablename__ = 'tourism'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    hotel: Mapped[float] = mapped_column(Float)
    restaurants: Mapped[float] = mapped_column(Float)
    tour_operators: Mapped[float] = mapped_column(Float)

class Entertainment(Base):
    __tablename__ = 'entertainment'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    film_industry: Mapped[float] = mapped_column(Float)
    music_industry: Mapped[float] = mapped_column(Float)
    gaming_industry: Mapped[float] = mapped_column(Float)
    social_media: Mapped[float] = mapped_column(Float)

class Education(Base):
    __tablename__ = 'education'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    schools: Mapped[float] = mapped_column(Float)
    universities: Mapped[float] = mapped_column(Float)
    online_education: Mapped[float] = mapped_column(Float)

class Healthcare(Base):
    __tablename__ = 'healthcare'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey('countries.id'))
    hospitals: Mapped[float] = mapped_column(Float)
    pharmaceutical_services: Mapped[float] = mapped_column(Float)
    medical_services: Mapped[float] = mapped_column(Float)

