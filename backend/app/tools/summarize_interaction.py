"""
Summarize Interaction Tool - Generates a concise summary
"""

import json
from datetime import datetime


def summarize_interaction_tool(user_message: str, form_data: dict, agent=None) -> dict:
    """
    Generate a concise summary of the interaction.
    
    Example:
    Input: "Summarize this interaction"
    Output: Generated summary text
    """
    try:
        if not agent:
            return {
                "success": False,
                "error": "Agent not provided",
                "form_data": form_data
            }

        summary_prompt = f"""Generate a brief, professional summary of this CRM interaction:

Form Data:
{json.dumps(form_data, indent=2, default=str)}

Guidelines:
1. Keep it to 2-3 sentences
2. Include HCP name, product_discussed, sentiment, and brochures_shared status
3. Mention any follow-up actions if present
4. Be professional and concise

Return ONLY the summary text, nothing else:
"""

        try:
            summary_text = agent.call_groq_api(
                messages=[{"role": "user", "content": summary_prompt}],
                temperature=0.3
            ).strip()
        except Exception:
            summary_text = ""

        summary_text = _build_assignment_summary(form_data) or summary_text

        # Update form_data with summary
        updated_form_data = form_data.copy()
        updated_form_data["summary"] = summary_text

        return {
            "success": True,
            "message": "Summary generated.",
            "form_data": updated_form_data,
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Summary generation failed: {str(e)}",
            "form_data": form_data
        }


def _build_assignment_summary(form_data: dict) -> str:
    hcp_name = form_data.get("hcp_name")
    product = form_data.get("product_discussed")
    sentiment = form_data.get("sentiment")

    if not all([hcp_name, product, sentiment]):
        return ""

    date_label = _format_date_label(form_data.get("interaction_date"))
    sentences = [
        f"Met {hcp_name} {date_label} to discuss {product}.",
        f"Sentiment was {str(sentiment).lower()}.",
    ]

    if form_data.get("brochures_shared"):
        sentences.append("Brochures were shared.")

    return " ".join(sentences)


def _format_date_label(interaction_date) -> str:
    if not interaction_date:
        return "today"

    try:
        parsed = datetime.fromisoformat(str(interaction_date).replace("Z", "+00:00"))
        if parsed.date() == datetime.utcnow().date():
            return "today"
        return f"on {parsed.date().isoformat()}"
    except ValueError:
        return "today"
