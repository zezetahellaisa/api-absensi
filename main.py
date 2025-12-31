from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API Absensi")

data_absen = []
next_id = 1


class Absen(BaseModel):
    nama : str
    status : str

@app.get("/")
def status_api():
    return {
        "success": True, "message": "API absensi aktif"
    }

@app.post("/absen")
def tambah_absen(absen: Absen):
    global next_id

    if absen.status not in ["hadir", "izin", "alpha"]:
        raise HTTPException(
            status_code=400,
            detail="Status harus: hadir / izin / alpha"
        )
    
    item = {
        "id": next_id,
        "nama": absen.nama,
        "status": absen.status
    }

    next_id += 1
    data_absen.append(item)

    return {
        "success": True,
        "message": "Absen berhasil ditambahkan",
        "data": item
    }

@app.get("/absen")
def lihat_absen():
    return {
        "success": True,
        "total": len(data_absen),
        "data": data_absen
    }

@app.put("/absen/{id}")
def update_absen(id: int, absen: Absen):
    for item in data_absen:
        if item["id"] == id:
            if absen.status not in ["hadir", "izin", "alpha"]:
                raise HTTPException(
                    status_code=400,
                    detail="Status harus: hadir / izin / alpha"
                )
            item["nama"] = absen.nama
            item["status"] = absen.status

            return {
                "success": True,
                "message": "Absensi berhasil diupdate",
                "data": item
            }
        
    raise HTTPException(
        status_code=404,
        detail="Data tidak ditemukan"
    )

@app.delete("/absen/{id}")
def hapus_absen(id: int):
    for i, item in enumerate(data_absen):
        if item["id"] == id:
            data_absen.pop(i)
            return {
                "success": True, "message": "Absensi berhasil di hapus"
            }
        
    raise HTTPException(
        status_code=404,
        detail="Data tidak ditemukan"
    )