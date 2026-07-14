from sqlalchemy.orm import Session
from models import AssetModel
from schemas import CreateAsset,UpdateAsset

def create_asset(new_assets: CreateAsset, db: Session):
    asset = AssetModel(**new_assets.model_dump())

    db.add(asset)
    db.commit()
    db.refresh(asset)
    return asset

def read_asset(db: Session):
    asset = db.query(AssetModel).all()

    return asset

def read_detail_asset(id: int,db: Session):
    asset = db.query(AssetModel).filter(AssetModel.id == id).first()
    if asset is None:
        return None
    return asset

def update_detail_asset(id: int,update:UpdateAsset,db: Session):
    asset = db.query(AssetModel).filter(AssetModel.id == id).first()
    if asset is None:
        return None
    for key, value in update.model_dump().items():
        setattr(asset,key,value)
    db.commit()
    db.refresh(asset)
    return asset

def delete_asset(id: int,db: Session):
    asset = db.query(AssetModel).filter(AssetModel.id == id).first()
    if asset is None:
        return None
    db.commit()
    db.delete(asset)
    return asset
