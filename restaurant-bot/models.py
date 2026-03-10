from pydantic import BaseModel
from typing import Optional


class RestaurantContext(BaseModel):

    customer_name: str
    party_size: int = 1
    phone: Optional[str] = None


class HandoffData(BaseModel):

    to_agent_name: str
    issue_type: str
    issue_description: str
    reason: str
