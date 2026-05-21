"""
SQLAlchemy models for the CRM database
"""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, DateTime, Boolean, Text, Enum as SQLEnum
from app.database import Base


class Interaction(Base):
    """Interaction model for CRM"""

    __tablename__ = "interactions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    hcp_name = Column(String(255), nullable=False, index=True)
    interaction_date = Column(DateTime, nullable=False, default=datetime.utcnow)
    interaction_time = Column(String(5), nullable=True)  # HH:MM format
    interaction_type = Column(String(100), nullable=True)
    product_discussed = Column(String(255), nullable=True)
    attendees = Column(Text, nullable=True)  # Comma-separated or JSON list
    topics_discussed = Column(Text, nullable=True)
    summarize_from_voice = Column(Boolean, default=False)
    brochures_shared = Column(Boolean, default=False)
    materials_shared = Column(Text, nullable=True)  # JSON or comma-separated
    samples_distributed = Column(Text, nullable=True)  # JSON or comma-separated
    sentiment = Column(String(50), nullable=True)  # Positive, Neutral, Negative
    outcomes = Column(Text, nullable=True)
    follow_up_actions = Column(Text, nullable=True)
    ai_suggested_followups = Column(Text, nullable=True)  # JSON list
    summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Interaction(id={self.id}, hcp_name={self.hcp_name})>"

    def to_dict(self):
        return {
            "id": str(self.id),
            "hcp_name": self.hcp_name,
            "interaction_date": self.interaction_date.isoformat(),
            "interaction_time": self.interaction_time,
            "interaction_type": self.interaction_type,
            "product_discussed": self.product_discussed,
            "attendees": self.attendees,
            "topics_discussed": self.topics_discussed,
            "summarize_from_voice": self.summarize_from_voice,
            "brochures_shared": self.brochures_shared,
            "materials_shared": self.materials_shared,
            "samples_distributed": self.samples_distributed,
            "sentiment": self.sentiment,
            "outcomes": self.outcomes,
            "follow_up_actions": self.follow_up_actions,
            "ai_suggested_followups": self.ai_suggested_followups,
            "summary": self.summary,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
