from pydantic import BaseModel

class CreateAsset(BaseModel):
    asset_name: str
    asset_type: str
    assigned_to: str
    status: str
class UpdateAsset(BaseModel):
    asset_name: str
    asset_type: str
    assigned_to: str
    status: str