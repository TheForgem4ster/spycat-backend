from pydantic import BaseModel
from typing import List, Optional

# -------------------- Cat --------------------
class CatBase(BaseModel):
    name: str
    years_experience: int
    breed: str
    salary: float

class CatCreate(CatBase):
    pass

class CatUpdate(BaseModel):
    salary: float

class CatOut(CatBase):
    id: int
    model_config = {
        "from_attributes": True
    }

# -------------------- Target --------------------
class TargetBase(BaseModel):
    name: str
    country: str
    notes: Optional[str] = ""
    completed: Optional[bool] = False

class TargetCreate(TargetBase):
    pass

class TargetOut(TargetBase):
    id: int
    model_config = {
        "from_attributes": True
    }

class TargetUpdate(BaseModel):
    notes: Optional[str] = None
    completed: Optional[bool] = None
    id: int
    model_config = {
        "from_attributes": True
    }

# -------------------- Mission --------------------
class MissionBase(BaseModel):
    cat_id: Optional[int] = None
    completed: Optional[bool] = False

class MissionCreate(MissionBase):
    targets: List[TargetCreate]

class MissionOut(MissionBase):
    id: int
    targets: List[TargetOut]
    model_config = {
        "from_attributes": True
    }