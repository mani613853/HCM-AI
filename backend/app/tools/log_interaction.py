"""
Log Interaction Tool - Extracts data from natural language
"""

import json
from datetime import datetime
import re
from app.tools.followup_suggestions import build_suggested_followups, should_suggest_followups


def log_interaction_tool(user_message: str, current_form_data: dict, agent=None) -> dict:
    """
    Extract structured interaction data from natural language.
    
    Example:
    Input: "Today I met with Dr. Smith and discussed Product X. Sentiment was positive and shared brochures."
    Output: Updated form_data with extracted fields
    """
    try:
        if not agent:
            return {
                "success": False,
                "error": "Agent not provided",
                "form_data": current_form_data
            }

        extraction_prompt = f"""Extract structured CRM data from this message and return ONLY valid JSON:

Message: "{user_message}"

Current form data (use as context):
{json.dumps(current_form_data, indent=2)}

IMPORTANT RULES:
1. Extract ONLY information explicitly mentioned
2. Keep existing form data for fields not mentioned
3. Sentiment must be "Positive", "Neutral", or "Negative" if mentioned
4. Boolean fields are False unless explicitly stated
5. Dates should be ISO format. If "today" or "now", use current date: {datetime.utcnow().isoformat()}
6. If "today" or "now" is mentioned and no exact time is provided, set interaction_time to the current time in HH:MM format.
7. If the user asks to suggest follow-ups, populate ai_suggested_followups with concrete sales next steps.
8. Return ONLY valid JSON, no other text

Return JSON with these possible fields:
{{
  "hcp_name": "string or null",
  "interaction_date": "ISO datetime or null",
  "interaction_time": "HH:MM string or null",
  "interaction_type": "string or null",
  "product_discussed": "product name such as Product X or null",
  "attendees": "string or null",
  "topics_discussed": "string or null",
  "summarize_from_voice": boolean or null,
  "brochures_shared": boolean or null,
  "materials_shared": "string or null",
  "samples_distributed": "string or null",
  "sentiment": "Positive/Neutral/Negative or null",
  "outcomes": "string or null",
  "follow_up_actions": "string or null",
  "ai_suggested_followups": "string or null",
  "summary": "string or null"
}}
"""

        response_text = agent.call_groq_api(
            messages=[{"role": "user", "content": extraction_prompt}],
            temperature=0.1
        )
        
        # Parse the response
        try:
            extracted_data = json.loads(response_text)
        except json.JSONDecodeError:
            # Try to extract JSON from the response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                extracted_data = json.loads(json_match.group())
            else:
                return {
                    "success": False,
                    "error": "Could not parse extraction response",
                    "form_data": current_form_data
                }

        extracted_data = _normalize_extracted_fields(user_message, extracted_data)

        valid_fields = {
            "hcp_name",
            "interaction_date",
            "interaction_time",
            "interaction_type",
            "product_discussed",
            "attendees",
            "topics_discussed",
            "summarize_from_voice",
            "brochures_shared",
            "materials_shared",
            "samples_distributed",
            "sentiment",
            "outcomes",
            "follow_up_actions",
            "ai_suggested_followups",
            "summary",
        }

        # Merge with current form data
        updated_form_data = current_form_data.copy()
        for key, value in extracted_data.items():
            if key in valid_fields and value is not None:
                updated_form_data[key] = value

        if should_suggest_followups(user_message) and not updated_form_data.get("ai_suggested_followups"):
            updated_form_data["ai_suggested_followups"] = build_suggested_followups(
                updated_form_data,
                user_message,
            )

        return {
            "success": True,
            "message": f"Interaction logged. Extracted information for {updated_form_data.get('hcp_name', 'HCP')}.",
            "form_data": updated_form_data,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Extraction failed: {str(e)}",
            "form_data": current_form_data
        }


def _normalize_extracted_fields(user_message: str, extracted_data: dict) -> dict:
    """Make assignment demo fields reliable even when the LLM uses synonyms."""
    normalized = extracted_data.copy()
    message = user_message or ""
    current_time = datetime.now().strftime("%H:%M")

    if not normalized.get("product_discussed"):
        product_match = re.search(r"\bproduct\s+([A-Za-z0-9-]+)\b", message, re.IGNORECASE)
        if product_match:
            normalized["product_discussed"] = f"Product {product_match.group(1).upper()}"

    if not normalized.get("interaction_time") and re.search(r"\b(today|now)\b", message, re.IGNORECASE):
        normalized["interaction_time"] = current_time

    materials = str(normalized.get("materials_shared") or "")
    if re.search(r"\bbrochures?\b", f"{message} {materials}", re.IGNORECASE):
        normalized["brochures_shared"] = True
        if not normalized.get("materials_shared"):
            normalized["materials_shared"] = "Brochures"

    return normalized
