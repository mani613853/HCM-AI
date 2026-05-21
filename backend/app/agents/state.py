"""
CRM agent state.
"""

from dataclasses import dataclass, field
from typing import Optional


def default_form_data() -> dict:
    """Return the canonical Log Interaction form shape."""
    return {
        "hcp_name": None,
        "interaction_date": None,
        "interaction_time": None,
        "interaction_type": None,
        "product_discussed": None,
        "attendees": None,
        "topics_discussed": None,
        "summarize_from_voice": False,
        "brochures_shared": False,
        "materials_shared": None,
        "samples_distributed": None,
        "sentiment": None,
        "outcomes": None,
        "follow_up_actions": None,
        "ai_suggested_followups": None,
        "summary": None,
    }


@dataclass
class CRMState:
    """State passed between the FastAPI endpoint and LangGraph agent."""

    messages: list[dict] = field(default_factory=list)
    form_data: dict = field(default_factory=default_form_data)
    last_tool: Optional[str] = None
    tool_result: Optional[dict] = None
    error: Optional[str] = None
    interaction_id: Optional[str] = None

    def to_dict(self) -> dict:
        """Convert state to a dictionary for LangGraph."""
        return {
            "messages": self.messages,
            "form_data": self.form_data,
            "last_tool": self.last_tool,
            "tool_result": self.tool_result,
            "error": self.error,
            "interaction_id": self.interaction_id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CRMState":
        """Create state from a LangGraph dictionary result."""
        return cls(
            messages=data.get("messages", []),
            form_data=data.get("form_data") or default_form_data(),
            last_tool=data.get("last_tool"),
            tool_result=data.get("tool_result"),
            error=data.get("error"),
            interaction_id=data.get("interaction_id"),
        )
