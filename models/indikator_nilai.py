from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class IndikatorNilai(SQLModel, table=True):
    __tablename__ = "indikator_nilai"

    id: Optional[int] = Field(default=None, primary_key=True)
    indikator_id: int = Field(foreign_key="indikator.id")
    tahun: int
    nilai: float

    indikator: Optional["Indikator"] = Relationship()
