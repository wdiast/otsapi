from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class Indikator(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    kode: str
    nama: str
    deskripsi: Optional[str] = None

    parent_id: Optional[int] = Field(
        default=None,
        foreign_key="indikator.id"
    )

    parent: Optional["Indikator"] = Relationship(
        back_populates="children",
        sa_relationship_kwargs={"remote_side": "Indikator.id"}
    )

    children: List["Indikator"] = Relationship(
        back_populates="parent"
    )

    nilai: List["IndikatorNilai"]=Relationship(
        back_populates="indikator"
    )


class IndikatorNilai(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    indikator_id: int = Field(foreign_key="indikator.id")
    tahun: int
    nilai: float

    #relasi ke Induk
    indikator : Optional[Indikator]=Relationship(
        back_populates="nilai"
    )
