"""
Pydantic schemas for request/response validation
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class InteractionBase(BaseModel):
    hcp_name: str = Field(..., description="Healthcare Professional Name")
    interaction_date: Optional[datetime] = Field(None, description="Date of interaction")
    interaction_time: Optional[str] = Field(None, description="Time of interaction (HH:MM format)")
    interaction_type: Optional[str] = Field(None, description="Type of interaction")
    product_discussed: Optional[str] = Field(None, description="Product discussed")
    attendees: Optional[str] = Field(None, description="Attendees of the interaction")
    topics_discussed: Optional[str] = Field(None, description="Topics discussed")
    summarize_from_voice: bool = Field(False, description="Whether to summarize from voice note")
    brochures_shared: bool = Field(False, description="Whether brochures were shared")
    materials_shared: Optional[str] = Field(None, description="Materials shared")
    samples_distributed: Optional[str] = Field(None, description="Samples distributed")
    sentiment: Optional[str] = Field(None, description="Sentiment: Positive, Neutral, Negative")
    outcomes: Optional[str] = Field(None, description="Outcomes of the interaction")
    follow_up_actions: Optional[str] = Field(None, description="Follow-up actions required")
    ai_suggested_followups: Optional[str] = Field(None, description="AI suggested follow-ups")
    summary: Optional[str] = Field(None, description="Interaction summary")


class InteractionCreate(InteractionBase):
    pass


class InteractionUpdate(BaseModel):
    hcp_name: Optional[str] = None
    interaction_date: Optional[datetime] = None
    interaction_time: Optional[str] = None
    interaction_type: Optional[str] = None
    product_discussed: Optional[str] = None
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    summarize_from_voice: Optional[bool] = None
    brochures_shared: Optional[bool] = None
    materials_shared: Optional[str] = None
    samples_distributed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    ai_suggested_followups: Optional[str] = None
    summary: Optional[str] = None


class Interaction(InteractionBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    message: str = Field(..., description="User message")
    form_data: Optional[dict] = Field(None, description="Current form data to preserve across requests")


class ChatResponse(BaseModel):
    assistant_message: str
    form_data: dict
    tool_used: Optional[str] = None
    tool_result: Optional[dict] = None
    error: Optional[str] = None
