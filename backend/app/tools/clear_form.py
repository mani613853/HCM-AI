"""
Clear Form Tool - Resets all fields to default values
"""


def clear_form_tool(user_message: str, current_form_data: dict, agent=None) -> dict:
    """
    Clear/reset the entire form to default values.
    
    Example:
    Input: "Clear the form"
    Output: All fields reset to None/False
    """
    try:
        cleared_form = {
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

        return {
            "success": True,
            "message": "Form cleared. Ready for new interaction.",
            "form_data": cleared_form,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Clear operation failed: {str(e)}",
            "form_data": current_form_data
        }
