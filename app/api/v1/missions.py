from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.service import crud
from app.schemas import MissionCreate, MissionOut
from app.database import get_db

router = APIRouter()


# Create mission with targets
@router.post("/", response_model=MissionOut)
def create_mission(mission_data: MissionCreate, db: Session = Depends(get_db)):
    if not (1 <= len(mission_data.targets) <= 3):
        raise HTTPException(status_code=422, detail="Mission must have 1-3 targets")

    if mission_data.cat_id:
        active_mission = crud.get_active_mission_by_cat(db, mission_data.cat_id)
        if active_mission:
            raise HTTPException(status_code=400, detail="Cat is already on an active mission")

    mission = crud.create_mission(db, mission_data)
    return mission

# Delete mission (only if not assigned)
@router.delete("/{mission_id}", response_model=dict, status_code=200)
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = crud.get_mission(db, mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")

    if mission.cat_id is not None:
        raise HTTPException(status_code=400, detail="Cannot delete mission assigned to a cat")

    crud.delete_mission(db, mission)
    return {"message": f"Mission {mission_id} deleted successfully"}


# List all missions
@router.get("/", response_model=List[MissionOut])
def list_missions(db: Session = Depends(get_db)):
    return crud.get_missions(db)

# Get single mission
@router.get("/{mission_id}", response_model=MissionOut)
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = crud.get_mission(db, mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission

# Update target notes or completed
@router.patch("/targets/{target_id}")
def update_target(target_id: int, notes: Optional[str] = None, completed: Optional[bool] = None,
                  db: Session = Depends(get_db)):
    target = crud.get_target(db, target_id)
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")

    if target.completed or target.mission.completed:
        reason = []
        if target.completed:
            reason.append("target is already completed")
        if target.mission.completed:
            reason.append("mission is already completed")
        raise HTTPException(
            status_code=400,
            detail=f"Cannot edit target because {' and '.join(reason)}."
        )

    if notes is not None:
        target.notes = notes

    if completed is not None:
        target.completed = completed
        if all(t.completed for t in target.mission.targets):
            target.mission.completed = True

    db.commit()
    db.refresh(target)
    db.refresh(target.mission)
    return target

# Assign cat to mission
@router.patch("/assign/{mission_id}/{cat_id}")
def assign_cat(mission_id: int, cat_id: int, db: Session = Depends(get_db)):
    mission = crud.get_mission(db, mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")

    if mission.cat_id is not None:
        raise HTTPException(status_code=400, detail="Mission already assigned to a cat")

    active_mission = crud.get_active_mission_by_cat(db, cat_id)
    if active_mission:
        raise HTTPException(status_code=400, detail="Cat is already on an active mission")

    mission.cat_id = cat_id
    db.commit()
    db.refresh(mission)
    return mission


