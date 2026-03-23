from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from crud import get, create, update, delete
from database import get_db
from sectors.service_sector.models import Finance, Transportation, Trade, Tourism, Entertainment, Education, Healthcare
from sectors.service_sector.schemas import FinanceBase, TransportationBase, TradeBase, TourismBase, EntertainmentBase, \
    EducationBase, HealthcareBase

service_sectors_router = APIRouter()

@service_sectors_router.get('/Finances/{id}', response_model=FinanceBase, tags=['Finances'])
def get_finance(id: int, db: Session = Depends(get_db)):
    finance = get(db, Finance, id)
    return finance

@service_sectors_router.post('/Finances', response_model=FinanceBase, tags=['Finances'])
def create_finance(finances_data: FinanceBase, db: Session = Depends(get_db)):
    finance = create(db, Finance, country_id=finances_data.country_id,
                     banking=finances_data.banking,
                     investment_funds=finances_data.investment_funds,
                     ensurance=finances_data.ensurance,
                     stock_exchange=finances_data.stock_exchange,
                     )
    return finance

@service_sectors_router.patch('/Finances/{id}', response_model=FinanceBase, tags=['Finances'])
def update_finance(new_data: FinanceBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_finance = update(db, Finance, id, **new_data)
    return new_finance

@service_sectors_router.delete('/Finances/{id}', tags=['Finances'])
def delete_finance(id: int, db: Session = Depends(get_db)):
    delete(db, Finance, id)
    return f"Finance {id} was successfully deleted"



@service_sectors_router.get('/Transportation/{id}', response_model=TransportationBase, tags=['Transportation'])
def get_transportation(id: int, db: Session = Depends(get_db)):
    transportation = get(db, Transportation, id)
    return transportation

@service_sectors_router.post('/Transportation', response_model=TransportationBase, tags=['Transportation'])
def create_transportation(transportation_data: TransportationBase, db: Session = Depends(get_db)):
    transportation = create(db, Finance, country_id=transportation_data.country_id,
                     maritime_shipping=transportation_data.maritime_shipping,
                     aviation=transportation_data.aviation,
                     rail_transport=transportation_data.rail_transport,
                     freight_logistics=transportation_data.freight_logistics,
                     )
    return transportation

@service_sectors_router.patch('/Transportation/{id}', response_model=TransportationBase, tags=['Transportation'])
def update_transportation(new_data: TransportationBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_transportation = update(db, Transportation, id, **new_data)
    return new_transportation

@service_sectors_router.delete('/Transportation/{id}', tags=['Transportation'])
def delete_finance(id: int, db: Session = Depends(get_db)):
    delete(db, Transportation, id)
    return f"Transportation {id} was successfully deleted"




@service_sectors_router.get('/Trade/{id}', response_model=TradeBase, tags=['Trade'])
def get_trade(id: int, db: Session = Depends(get_db)):
    trade = get(db, Trade, id)
    return trade

@service_sectors_router.post('/Trade', response_model=TradeBase, tags=['Trade'])
def create_trade(trade_data: TradeBase, db: Session = Depends(get_db)):
    trade = create(db, Trade, country_id=trade_data.country_id,
                   retail_trade=trade_data.retail_trade,
                   wholesale=trade_data.wholesale,
                   ecommerce=trade_data.ecommerce,
                     )
    return trade

@service_sectors_router.patch('/Trade/{id}', response_model=TradeBase, tags=['Trade'])
def update_trade(new_data: TradeBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_trade = update(db, Trade, id, **new_data)
    return new_trade

@service_sectors_router.delete('/Trade/{id}', tags=['Trade'])
def delete_trade(id: int, db: Session = Depends(get_db)):
    delete(db, Trade, id)
    return f"Trade {id} was successfully deleted"



@service_sectors_router.get('/Tourism/{id}', response_model=TourismBase, tags=['Tourism'])
def get_tourism(id: int, db: Session = Depends(get_db)):
    tourism = get(db, Tourism, id)
    return tourism

@service_sectors_router.post('/Tourism', response_model=TourismBase, tags=['Tourism'])
def create_tourism(tourism_data: TourismBase, db: Session = Depends(get_db)):
    tourism = create(db, Tourism, country_id=tourism_data.country_id,
                     hotel=tourism_data.hotel,
                     restaurants=tourism_data.restaurants,
                     tour_operators=tourism_data.tour_operators,
                     )
    return tourism

@service_sectors_router.patch('/Tourism/{id}', response_model=TourismBase, tags=['Tourism'])
def update_tourism(new_data: TourismBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_tourism = update(db, Tourism, id, **new_data)
    return new_tourism

@service_sectors_router.delete('/Tourism/{id}', tags=['Tourism'])
def delete_tourism(id: int, db: Session = Depends(get_db)):
    delete(db, Tourism, id)
    return f"Tourism {id} was successfully deleted"



@service_sectors_router.get('/Entertainment/{id}', response_model=EntertainmentBase, tags=['Entertainments'])
def get_entertainment(id: int, db: Session = Depends(get_db)):
    entertainment = get(db, Entertainment, id)
    return entertainment

@service_sectors_router.post('/Entertainment', response_model=EntertainmentBase, tags=['Entertainments'])
def create_entertainment(entertainment_data: EntertainmentBase, db: Session = Depends(get_db)):
    entertainment = create(db, Entertainment, country_id=entertainment_data.country_id,
                           film_industry=entertainment_data.film_industry,
                           music_industry=entertainment_data.music_industry,
                           gaming_industry=entertainment_data.gaming_industry,
                           social_media=entertainment_data.social_media,
                     )
    return entertainment

@service_sectors_router.patch('/Entertainment/{id}', response_model=EntertainmentBase, tags=['Entertainments'])
def update_entertainment(new_data: EntertainmentBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_entertainment = update(db, Entertainment, id, **new_data)
    return new_entertainment

@service_sectors_router.delete('/Entertainment/{id}', tags=['Entertainments'])
def delete_entertainment(id: int, db: Session = Depends(get_db)):
    delete(db, Entertainment, id)
    return f"Entertainment {id} was successfully deleted"




@service_sectors_router.get('/Education/{id}', response_model=EducationBase, tags=['Education'])
def get_education(id: int, db: Session = Depends(get_db)):
    education = get(db, Education, id)
    return education

@service_sectors_router.post('/Education', response_model=EducationBase, tags=['Education'])
def create_education(education_data: EducationBase, db: Session = Depends(get_db)):
    education = create(db, Entertainment, country_id=education_data.country_id,
                       schools=education_data.schools,
                       universities=education_data.universities,
                       online_education=education_data.online_education,
                     )
    return education

@service_sectors_router.patch('/Education/{id}', response_model=EducationBase, tags=['Education'])
def update_education(new_data: EducationBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_education = update(db, Education, id, **new_data)
    return new_education

@service_sectors_router.delete('/Education/{id}', tags=['Education'])
def delete_education(id: int, db: Session = Depends(get_db)):
    delete(db, Education, id)
    return f"Education {id} was successfully deleted"




@service_sectors_router.get('/Healthcare/{id}', response_model=HealthcareBase, tags=['Healthcare'])
def get_healthcare(id: int, db: Session = Depends(get_db)):
    healthcare = get(db, Healthcare, id)
    return healthcare

@service_sectors_router.post('/Healthcare', response_model=HealthcareBase, tags=['Healthcare'])
def create_healthcare(healthcare_data: HealthcareBase, db: Session = Depends(get_db)):
    healthcare = create(db, Healthcare, country_id=healthcare_data.country_id,
                        hospitals=healthcare_data.hospitals,
                        pharmaceutical_services=healthcare_data.pharmaceutical_services,
                     )
    return healthcare

@service_sectors_router.patch('/Healthcare/{id}', response_model=HealthcareBase, tags=['Healthcare'])
def update_healthcare(new_data: HealthcareBase, id: int, db: Session = Depends(get_db)):
    new_data = new_data.model_dump(exclude_unset=True)
    new_healthcare = update(db, Healthcare, id, **new_data)
    return new_healthcare

@service_sectors_router.delete('/Healthcare/{id}', tags=['Healthcare'])
def delete_healthcare(id: int, db: Session = Depends(get_db)):
    delete(db, Healthcare, id)
    return f"Healthcare {id} was successfully deleted"