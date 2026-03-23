from pydantic import BaseModel


class FinanceBase(BaseModel):
    country_id: int
    banking: float
    investment_funds: float
    ensurance: float
    stock_exchange: float

class TransportationBase(BaseModel):
    country_id: int
    maritime_shipping: float
    aviation: float
    rail_transport: float
    freight_logistics: float

class TradeBase(BaseModel):
    country_id: int
    retail_trade: float
    wholesale: float
    ecommerce: float

class TourismBase(BaseModel):
    country_id: int
    hotel: float
    restaurants: float
    tour_operators: float

class EntertainmentBase(BaseModel):
    country_id: int
    film_industry: float
    music_industry: float
    gaming_industry: float
    social_media: float

class EducationBase(BaseModel):
    country_id: int
    schools: float
    universities: float
    online_education: float

class HealthcareBase(BaseModel):
    country_id: int
    hospitals: float
    pharmaceutical_services: float
    medical_services: float