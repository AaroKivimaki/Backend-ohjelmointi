from fastapi import APIRouter, status, Depends
from ..db.models import ShoeDb, ShoeIn
from ..crud import shoe_crud as crud
from ..db.database import get_session
from sqlmodel import Session

router = APIRouter(prefix="/shoes", tags=["shoes"])


@router.post("", response_model=ShoeDb, status_code=status.HTTP_201_CREATED)
def create_shoe(shoe_in: ShoeIn, session: Session = Depends(get_session)):
    return crud.create_shoe(session, shoe_in)


@router.delete("/{shoe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shoe(shoe_id: int):
    return crud.delete_shoe(shoe_id)


@router.get("", response_model=list[ShoeDb])
def get_shoes(manufacturer: str | None = None, Session=Depends(get_session)):
    return crud.get_shoes(manufacturer)


@router.get(
    "/{shoe_id}",
    response_model=ShoeDb,
    responses={404: {"description": "shoe not found"}},
)
def get_shoe_by_id(shoe_id: int, Session=Depends(get_session)):
    return crud.get_shoe_by_id(shoe_id)
