from sqlalchemy.orm import Session

from countries.models import Regions
from database import Base


def create(db: Session, model, **kwargs):
    model_object = model(**kwargs)
    db.add(model_object)
    db.commit()
    db.refresh(model_object)
    return model_object

def get(db: Session, model, obj_id: int):
    if not db.query(model).filter(model.id==obj_id).first():
        return f"Object {obj_id} not found"
    else:
        return db.query(model).filter(model.id == obj_id).first()

def get_all(db: Session, model):
    if not db.query(model).all():
        return f"{model} is empty"
    else:
        return db.query(model).all()

def delete(db: Session, model, obj_id: int):
    obj = get(db, model, obj_id)
    if not obj:
        return None
    db.delete(obj)
    db.commit()
    return True

def update(db: Session, model, obj_id: int, **kwargs):
    obj = get(db, model, obj_id)
    if not obj:
        return None
    for key, value in kwargs.items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj