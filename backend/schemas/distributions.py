from pydantic import BaseModel
from datetime import datetime
from backend.models.distribution import DistributionStatus


class CreateDitribution(BaseModel):
    campaign_id: int

class DistributionListResponse(BaseModel):
    id:int
    dateDistribution: datetime
    statut:  DistributionStatus
    campaign_id: int

    class Config:
        orm_mode = True
        from_attributes = True

class DistributionDetailResponse(DistributionListResponse):
    campaign_title: str | None = None
    
    class Config:
        orm_mode = True

class DistributionAllocation(BaseModel):
    user_id: int
    montant: float

class DistributionValidationResponse(BaseModel):
    distribution: DistributionListResponse
    repartition: list[DistributionAllocation]
