"""
Edit Interaction Tool - Updates specific fields
"""

import json
import re
from app.tools.followup_suggestions import build_suggested_followups, should_suggest_followups


def edit_interaction_tool(user_message: str, current_form_data: dict, agent=None) -> dict:
   

    """
    Update specific fields based on user correction/update message.

    
    Example:
    Input: "Actually, the sentiment was negative, not positive."
    Output: form_data with sentiment updated to "Negative"
    """
    try:
        if not agent:
            return {
                "success": False,
                "error": "Agent not provided",
                "form_data": current_form_data
            }

        update_prompt = f"""Extract ONLY the fields the user wants to UPDATE/CORRECT from this message:

Message: "{user_message}"

Current form data:
{json.dumps(current_form_data, indent=2)}

IMPORTANT:
1. Extract ONLY fields explicitly mentioned in the update request
2. Do NOT include fields that aren't being changed
3. Sentiment must be "Positive", "Neutral", or "Negative" if mentioned
4. Boolean fields only if explicitly mentioned
5. If the user asks to suggest follow-ups, include ai_suggested_followups with concrete sales next steps
6. Return ONLY valid JSON with ONLY the fields to update
CRITICAL: DO NOT REMOVE FIELDS UNLESS USER EXPLICITLY SAYS TO CLEAR/REMOVE/RESET THEM. If user says "Actually, the sentiment was negative, not positive", only update sentiment to "Negative" and do NOT remove any other fields.

Allowed fields:
- hcp_name
- interaction_date
- interaction_time
- interaction_type
- product_discussed
- attendees
- topics_discussed
- summarize_from_voice
- brochures_shared
- materials_shared
- samples_distributed
- sentiment
- outcomes
- follow_up_actions
- ai_suggested_followups
- summary

Example response format:
{{
  "sentiment": "Negative",
  "hcp_name": "Dr. John"
}}

Return ONLY the fields to update:
"""

        response_text = agent.call_groq_api(
            messages=[{"role": "user", "content": update_prompt}],
            temperature=0.1
        )
        

        try:
            updates = json.loads(response_text)
        except json.JSONDecodeError:
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                updates = json.loads(json_match.group())
            else:
                return {
                    "success": False,
                    "error": "Could not parse update fields",
                    "form_data": current_form_data
                }

        # Apply updates - only update fields that exist and have values
        updated_form_data = current_form_data.copy()
        updated_count = 0
        
        for key, value in updates.items():
            if value is not None:
                # Check if field exists in current form data
                if key in updated_form_data:
                    updated_form_data[key] = value
                    updated_count += 1
                    print(f"Updated {key}: {updated_form_data[key]}")
                else:
                    print(f"Field '{key}' not in form schema, skipping")

        if should_suggest_followups(user_message) and not updated_form_data.get("ai_suggested_followups"):
            updated_form_data["ai_suggested_followups"] = build_suggested_followups(
                updated_form_data,
                user_message,
            )
            updates["ai_suggested_followups"] = updated_form_data["ai_suggested_followups"]
            updated_count += 1
        
        if updated_count == 0:
            return {
                "success": False,
                "error": "No valid fields to update",
                "form_data": current_form_data
            }

        updated_fields = [k for k in updates.keys() if k in current_form_data]
        print(f"Successfully updated: {', '.join(updated_fields)}")
        
        return {
            "success": True,
            "message": f"Updated: {', '.join(updated_fields)}",
            "form_data": updated_form_data,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Update failed: {str(e)}",
            "form_data": current_form_data
        }
