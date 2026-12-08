from typing import Literal
from pydantic import BaseModel, Field

class Complaint(BaseModel):
    complaint_id: str = Field(pattern=r"C^\d{3}$")
    customer_id: str = Field(pattern=r"^SB\d{4}$")
    channel: Literal["app","branch","email","phone"]  
    text: str = Field(min_length=10)


class Triage(BaseModel):
    category: Literal["card","Loan","Account","Digital"]
    urgency: Literal["low","medium","high"]
    reason: str = Field(min_length=3,max_length=200)

    description: str = Field(..., description="Detailed description of the complaint")
    status: Literal["open", "in_progress", "resolved", "closed"] = Field(..., description="Current status of the complaint")
    created_at: str = Field(..., description="Timestamp when the complaint was created")
    updated_at: str = Field(..., description="Timestamp when the complaint was last updated")