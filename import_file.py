import pandas as pd
import sqlite3

DB_NAME = "data.db"
EXCEL_FILE = "indikator_nilai.xlsx"

# baca excel
df = pd.read_excel(EXCEL_FILE)

# koneksi sqlite
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# pastikan tabel ada
cursor.execute("""
CREATE TABLE IF NOT EXISTS indikatornilai(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kode TEXT NOT NULL UNIQUE,
    nama TEXT NOT NULL,
    deskripsi TEXT,
    parent_id INTEGER
)
""")

# insert data
for _, row in df.iterrows():
    cursor.execute("""
        INSERT OR IGNORE INTO indikator (kode, nama, deskripsi, parent_id)
        VALUES (?, ?, ?, ?)
    """, (
        row["kode"],
        row["nama"],
        row["deskripsi"],
        None if pd.isna(row["parent_id"]) else int(row["parent_id"])
    ))

conn.commit()
conn.close()

print("Data indikator dari Excel berhasil di-import")
