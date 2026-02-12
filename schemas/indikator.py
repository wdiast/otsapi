from pydantic import BaseModel
from typing import Optional, List


class IndikatorNilaiRead(BaseModel):
    id: int
    tahun: int
    nilai: float

    class Config:
        from_attributes = True

class IndikatorChild(BaseModel):
    id: int
    kode: str
    nama: str

class IndikatorRead(BaseModel):
    id: int
    kode: str
    nama: str
    deskripsi: Optional[str]
    parent_id: Optional[int]
    children: List[IndikatorChild] = []
    nilai: List[IndikatorNilaiRead] = []

    class Config:
        from_attributes = True
