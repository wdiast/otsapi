from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database import get_session
from models.indikator import Indikator
from sqlalchemy.orm import selectinload
from schemas.indikator import IndikatorRead

router = APIRouter(prefix="/indikator", tags=["Indikator"])


@router.get("/", response_model=list[IndikatorRead])
def list_indikator(session: Session = Depends(get_session)):
    statement = select(Indikator).options(
        selectinload(Indikator.nilai),
        selectinload(Indikator.children)
    )
    return session.exec(statement).all()


@router.get("/{indikator_id}", response_model=IndikatorRead)
def get_indikator_by_id(indikator_id: int, session: Session = Depends(get_session)):
    statement = select(Indikator).where(
        Indikator.id == indikator_id
    ).options(
        selectinload(Indikator.nilai),
        selectinload(Indikator.children)
    )

    indikator = session.exec(statement).first()

    if not indikator:
        raise HTTPException(
            status_code=404, detail="Indikator tidak ditemukan")

    return indikator


@router.post("/")
def create_indikator(
    data: Indikator,
    session: Session = Depends(get_session)
):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data
