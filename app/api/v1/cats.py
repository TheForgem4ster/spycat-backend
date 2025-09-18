from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.service import crud, utils
from app.schemas import CatCreate, CatOut, CatUpdate
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=CatOut)
def create_cat(cat: CatCreate, db: Session = Depends(get_db)):
    """
    Create a new cat with full validation.

    Required fields in request body:
    - name: str (max 25 characters, cannot be empty)
    - years_experience: int (0-60)
    - breed: str (must be a valid breed from TheCatAPI)
    - salary: float (greater than 0, reasonable upper limit)
    """
    try:
        utils.validate_cat_data(cat.name, cat.years_experience, cat.breed, cat.salary)
        return crud.create_cat(db, cat)
    except utils.BreedApiUnavailable as e:
        raise HTTPException(status_code=503, detail=str(e))
    except utils.BreedNotFound as e:
        detail = {"error": str(e)}
        if e.suggestions:
            detail["suggestions"] = e.suggestions
        raise HTTPException(status_code=422, detail=detail)
    except utils.InvalidField as e:
        raise HTTPException(status_code=422, detail={e.field: e.message})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=list[CatOut])
def list_cats(db: Session = Depends(get_db)):
    """
    List all cats.
    """
    try:
        return crud.get_cats(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{cat_id}", response_model=CatOut)
def get_single_cat(cat_id: int, db: Session = Depends(get_db)):
    """
    Get a single cat by ID.
    """
    try:
        utils.validate_cat_id(cat_id)
        cat = crud.get_cat(db, cat_id)
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        return cat
    except utils.InvalidField as e:
        raise HTTPException(status_code=400, detail={e.field: e.message})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{cat_id}", response_model=CatOut)
def update_cat(cat_id: int, cat_update: CatUpdate, db: Session = Depends(get_db)):
    """
    Update a cat's salary.
    """
    try:
        utils.validate_cat_id(cat_id)
        utils.validate_salary(cat_update.salary)
        cat = crud.update_cat_salary(db, cat_id, cat_update.salary)
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        return cat
    except utils.InvalidField as e:
        raise HTTPException(status_code=400, detail={e.field: e.message})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{cat_id}", response_model=dict, status_code=200)
def delete_cat(cat_id: int, db: Session = Depends(get_db)):
    """
    Delete a cat by ID.
    Returns confirmation message if successful.
    """
    try:
        utils.validate_cat_id(cat_id)
        cat = crud.delete_cat(db, cat_id)
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        return {"message": f"Cat with id={cat_id} has been deleted successfully"}
    except utils.InvalidField as e:
        raise HTTPException(status_code=400, detail={e.field: e.message})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
