from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String

Base = declarative_base()

class AssetModel(Base):
    __tablename__ = 'it_assets'
    id = Column(Integer,autoincrement=True, primary_key=True)
    asset_name = Column(String(50))
    asset_type = Column(String(50))
    assigned_to = Column(String(50))
    status = Column(String(50))