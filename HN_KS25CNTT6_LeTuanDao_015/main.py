from fastapi import FastAPI, Depends,status, HTTPException
from database import engine,get_db
from models import Base
from schemas import CreateAsset,UpdateAsset
from sqlalchemy.orm import Session
from services import create_asset, read_asset,read_detail_asset,update_detail_asset,delete_asset

app = FastAPI()
Base.metadata.create_all(engine)


@app.post('/it-assets')
def make_new_asset(new_asset: CreateAsset,db: Session = Depends(get_db)):
    add_asset = create_asset(new_asset,db)
    return{
        "message": 'thành công',
        "data": add_asset
    }

@app.get('/it-assets')
def get_all_asset(db: Session = Depends(get_db)):
    all_asset = read_asset(db)
    return{
        "message": 'thành công',
        "data": all_asset
    }

@app.get('/it-assets/{asset_id}')
def get_detail_asset(id: int,db: Session = Depends(get_db)):
    detail_asset = read_detail_asset(id,db)
    if detail_asset is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    return{
        "message": 'thành công',
        "data": detail_asset
    }

@app.put('/it-assets/{asset_id}')
def update_detail_asset(id: int,update:UpdateAsset,db: Session = Depends(get_db)):
    update_asset = update_detail_asset(id,update,db)
    if update_asset is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    return{
        "message": 'thành công',
        "data": update_asset
    }

@app.delete('/it-assets/{asset_id}')
def deleted_asset(id: int,db: Session = Depends(get_db)):
    deletes_asset = delete_asset(id,db)
    if deletes_asset is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    return{
        "message": 'thành công',
        "data": deletes_asset
    }