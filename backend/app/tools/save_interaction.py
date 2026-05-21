"""
Save Interaction Tool - Validates and saves to database
"""

import json
from datetime import datetime
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Interaction


def save_interaction_tool(user_message: str, form_data: dict, agent=None) -> dict:
    """
    Validate and save the interaction to PostgreSQL database.
    
    Example:
    Input: "Save this interaction"
    Output: Saves to DB and returns interaction ID
    """
    try:
        # Validation
        if not form_data.get("hcp_name"):
            return {
                "success": False,
                "error": "HCP Name is required",
                "form_data": form_data
            }

        # Parse dates
        interaction_date = form_data.get("interaction_date")
        if isinstance(interaction_date, str):
            interaction_date = datetime.fromisoformat(interaction_date)
        elif not interaction_date:
            interaction_date = datetime.utcnow()

        # Validate sentiment
        if form_data.get("sentiment"):
            valid_sentiments = ["Positive", "Neutral", "Negative"]
            if form_data.get("sentiment") not in valid_sentiments:
                return {
                    "success": False,
                    "error": f"Sentiment must be one of: {', '.join(valid_sentiments)}",
                    "form_data": form_data
                }

        # Create interaction record
        db = SessionLocal()
        try:
            interaction = Interaction(
                hcp_name=form_data.get("hcp_name"),
                interaction_date=interaction_date,
                interaction_time=form_data.get("interaction_time"),
                interaction_type=form_data.get("interaction_type"),
                product_discussed=form_data.get("product_discussed"),
                attendees=form_data.get("attendees"),
                topics_discussed=form_data.get("topics_discussed"),
                summarize_from_voice=form_data.get("summarize_from_voice", False),
                brochures_shared=form_data.get("brochures_shared", False),
                materials_shared=form_data.get("materials_shared"),
                samples_distributed=form_data.get("samples_distributed"),
                sentiment=form_data.get("sentiment"),
                outcomes=form_data.get("outcomes"),
                follow_up_actions=form_data.get("follow_up_actions"),
                ai_suggested_followups=form_data.get("ai_suggested_followups"),
                summary=form_data.get("summary"),
            )
            
            db.add(interaction)
            db.commit()
            db.refresh(interaction)

            return {
                "success": True,
                "message": f"Interaction saved successfully (ID: {str(interaction.id)[:8]}...)",
                "form_data": form_data,
                "interaction_id": str(interaction.id),
            }

        finally:
            db.close()

    except Exception as e:
        return {
            "success": False,
            "error": f"Save failed: {str(e)}",
            "form_data": form_data
        }
