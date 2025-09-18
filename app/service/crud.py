from sqlalchemy.orm import Session
from app.models import Cat, Mission, Target
from app.schemas import CatCreate, MissionCreate

# Cats
def create_cat(db: Session, cat: CatCreate):
    db_cat = Cat(**cat.dict())
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

def get_cats(db: Session):
    return db.query(Cat).all()

def get_cat(db: Session, cat_id: int):
    return db.query(Cat).filter(Cat.id == cat_id).first()

def update_cat_salary(db: Session, cat_id: int, salary: float):
    cat = get_cat(db, cat_id)
    if cat:
        cat.salary = salary
        db.commit()
        db.refresh(cat)
    return cat

def delete_cat(db: Session, cat_id: int):
    cat = get_cat(db, cat_id)
    if cat:
        db.delete(cat)
        db.commit()
    return cat

# Missions + Targets
def create_mission(db: Session, mission_data: MissionCreate):
    mission = Mission(cat_id=mission_data.cat_id)
    for target in mission_data.targets:
        mission.targets.append(Target(**target.dict()))
    db.add(mission)
    db.commit()
    db.refresh(mission)
    return mission

def get_missions(db: Session):
    return db.query(Mission).all()

def get_mission(db: Session, mission_id: int):
    return db.query(Mission).filter(Mission.id == mission_id).first()

def delete_mission(db: Session, mission: Mission):
    db.delete(mission)
    db.commit()

def get_active_mission_by_cat(db: Session, cat_id: int):
    return (
        db.query(Mission)
        .filter(Mission.cat_id == cat_id, Mission.completed == False)
        .first()
    )

def get_target(db: Session, target_id: int):
    return db.query(Target).filter(Target.id == target_id).first()