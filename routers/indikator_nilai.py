from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session
from models.indikator import IndikatorNilai
from schemas.indikator import IndikatorNilaiRead
 

router = APIRouter(prefix="/indikator-nilai", tags=["Indikator Nilai"])

@router.get("/",response_model=list[IndikatorNilaiRead])
def list_nilai(session: Session = Depends(get_session)):
    return session.exec(select(IndikatorNilai)).all()


@router.post("/")
def create_nilai(
    data: IndikatorNilai,
    session: Session = Depends(get_session)
):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data
