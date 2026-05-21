"""
Follow-up suggestion helpers for the CRM tools.
"""

import re


def should_suggest_followups(user_message: str) -> bool:
    message = user_message or ""
    return bool(
        re.search(
            r"\b(suggest|recommend|ai suggested|next follow[- ]?up|useful next|what should)\b",
            message,
            re.IGNORECASE,
        )
    )


def build_suggested_followups(form_data: dict, user_message: str = "") -> str:
    product = form_data.get("product_discussed") or "the discussed product"
    sentiment = str(form_data.get("sentiment") or "").lower()
    context = " ".join(
        str(value or "")
        for value in [
            user_message,
            form_data.get("outcomes"),
            form_data.get("follow_up_actions"),
            form_data.get("topics_discussed"),
        ]
    )

    suggestions = [f"Send {product} clinical study details."]

    if re.search(r"\b(cost|price|pricing|afford|budget)\b", context, re.IGNORECASE):
        suggestions.append("Share value and cost-support information to address pricing concerns.")

    if sentiment == "negative":
        suggestions.append("Schedule a short follow-up call to address objections and confirm remaining concerns.")
    else:
        suggestions.append("Schedule a follow-up call to answer questions and confirm interest.")

    if form_data.get("brochures_shared"):
        suggestions.append("Confirm whether the shared brochures were reviewed.")

    return " ".join(suggestions)
