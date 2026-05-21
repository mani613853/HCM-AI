"""
CRM agent implemented with LangGraph and Groq.
"""

import os
import json
from datetime import datetime
from typing import Optional, TypedDict

import requests
from langgraph.graph import END, StateGraph

from app.agents.state import CRMState
from app.tools.clear_form import clear_form_tool
from app.tools.edit_interaction import edit_interaction_tool
from app.tools.log_interaction import log_interaction_tool
from app.tools.save_interaction import save_interaction_tool
from app.tools.summarize_interaction import summarize_interaction_tool


class CRMGraphState(TypedDict, total=False):
    """LangGraph state shared between CRM agent nodes."""

    messages: list[dict]
    form_data: dict
    last_tool: Optional[str]
    tool_result: Optional[dict]
    error: Optional[str]
    interaction_id: Optional[str]
    current_message: str
    intent: str


class CRMAgent:
    """CRM Agent that routes user messages through a LangGraph workflow."""

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
        self.fallback_model = os.getenv("GROQ_FALLBACK_MODEL", "llama-3.3-70b-versatile")
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"

        if not self.api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")

        self.tools = {
            "log_interaction": log_interaction_tool,
            "edit_interaction": edit_interaction_tool,
            "clear_form": clear_form_tool,
            "save_interaction": save_interaction_tool,
            "summarize_interaction": summarize_interaction_tool,
        }
        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(CRMGraphState)
        workflow.add_node("capture_message", self._capture_message_node)
        workflow.add_node("classify_intent", self._classify_intent_node)
        workflow.add_node("execute_tool", self._execute_tool_node)

        workflow.set_entry_point("capture_message")
        workflow.add_edge("capture_message", "classify_intent")
        workflow.add_edge("classify_intent", "execute_tool")
        workflow.add_edge("execute_tool", END)
        return workflow.compile()

    def call_groq_api(self, messages: list, temperature: float = 0.3) -> str:
        """
        Call Groq's OpenAI-compatible chat completions API.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        try:
            attempted_models = [self.model]
            if self.fallback_model and self.fallback_model not in attempted_models:
                attempted_models.append(self.fallback_model)

            last_error = None
            for model in attempted_models:
                payload = {
                    "model": model,
                    "messages": messages,
                    "temperature": temperature,
                    "max_completion_tokens": 1024,
                }
                response = requests.post(
                    self.api_url,
                    headers=headers,
                    json=payload,
                    timeout=30,
                )

                if response.ok:
                    result = response.json()
                    return result["choices"][0]["message"]["content"]

                error_message, error_code = self._parse_groq_error(response)
                last_error = f"{response.status_code} {error_message}"

                if error_code != "model_decommissioned":
                    break

                print(
                    f"[Groq] Model {model} is decommissioned; "
                    f"trying fallback model {self.fallback_model}"
                )

            raise Exception(f"Groq API error: {last_error}")
        except requests.exceptions.RequestException as e:
            raise Exception(f"Groq API error: {str(e)}")

    @staticmethod
    def _parse_groq_error(response: requests.Response) -> tuple[str, Optional[str]]:
        try:
            error = response.json().get("error", {})
            return (
                error.get("message", response.text or response.reason),
                error.get("code") or error.get("type"),
            )
        except ValueError:
            return response.text or response.reason, None

    def process_message(self, state: CRMState, user_message: str) -> CRMState:
        """Process a user message through the LangGraph workflow."""
        graph_state = state.to_dict()
        graph_state["current_message"] = user_message

        try:
            updated_state = self.graph.invoke(graph_state)
            return CRMState.from_dict(updated_state)
        except Exception as e:
            state.error = str(e)
            state.messages.append({
                "role": "assistant",
                "content": f"An error occurred: {str(e)}",
                "timestamp": datetime.utcnow().isoformat(),
            })
            return state

    def _capture_message_node(self, state: CRMGraphState) -> CRMGraphState:
        messages = list(state.get("messages", []))
        messages.append({
            "role": "user",
            "content": state["current_message"],
            "timestamp": datetime.utcnow().isoformat(),
        })
        return {**state, "messages": messages, "error": None}

    def _classify_intent_node(self, state: CRMGraphState) -> CRMGraphState:
        intent = self._determine_intent(
            state["current_message"],
            state.get("form_data", {}),
        )
        return {**state, "intent": intent, "last_tool": intent}

    def _execute_tool_node(self, state: CRMGraphState) -> CRMGraphState:
        intent = state.get("intent")
        form_data = state.get("form_data", {})
        messages = list(state.get("messages", []))

        if intent not in self.tools:
            assistant_message = (
                "I'm not sure what you'd like me to do. You can ask me to log "
                "interactions, edit fields, save, clear, or summarize."
            )
            messages.append({
                "role": "assistant",
                "content": assistant_message,
                "tool_used": None,
                "timestamp": datetime.utcnow().isoformat(),
            })
            return {**state, "messages": messages, "last_tool": None}

        tool_result = self.tools[intent](state["current_message"], form_data, self)
        updated_form_data = form_data
        interaction_id = state.get("interaction_id")
        error = None

        if tool_result.get("success"):
            updated_form_data = tool_result.get("form_data", form_data)
            interaction_id = tool_result.get("interaction_id", interaction_id)
            assistant_message = tool_result.get("message", "Done!")
        else:
            error = tool_result.get("error", "Unknown error")
            assistant_message = f"Error: {error}"

        messages.append({
            "role": "assistant",
            "content": assistant_message,
            "tool_used": intent,
            "timestamp": datetime.utcnow().isoformat(),
        })

        return {
            **state,
            "messages": messages,
            "form_data": updated_form_data,
            "last_tool": intent,
            "tool_result": tool_result,
            "error": error,
            "interaction_id": interaction_id,
        }

    def _determine_intent(self, message: str, form_data: Optional[dict] = None) -> str:
        """
        Determine which tool to use based on user message.
        Uses the configured Groq LLM to classify intent before LangGraph routes
        to the matching tool.
        """
        current_form = json.dumps(form_data or {}, indent=2, default=str)
        intent_prompt = f"""You are the intent classifier for an AI-first Healthcare CRM Log Interaction screen.

Your job is to select exactly ONE LangGraph tool to call for the user's message.

CATEGORIES:
1. log_interaction - User is logging a new HCP interaction or adding new interaction details.
2. edit_interaction - User is correcting, changing, replacing, or updating data already in the form.
3. clear_form - User wants to clear/reset/erase the form or start over.
4. save_interaction - User wants to save/store/submit the current interaction.
5. summarize_interaction - User wants a summary/recap of the current interaction.

EXAMPLES:
- "Log interaction with Dr. Smith, discussed meds" -> log_interaction
- "Actually Dr. John, not Smith" -> edit_interaction
- "Clear everything" -> clear_form
- "Save this" -> save_interaction
- "Summarize please" -> summarize_interaction

CURRENT FORM DATA:
{current_form}

USER MESSAGE: "{message}"

RESPOND WITH ONLY ONE CATEGORY NAME. Do not include explanation, punctuation, or markdown."""

        try:
            intent_response = self.call_groq_api(
                messages=[{"role": "user", "content": intent_prompt}],
                temperature=0.0,
            ).strip().lower()

            valid_intents = [
                "log_interaction",
                "edit_interaction",
                "clear_form",
                "save_interaction",
                "summarize_interaction",
            ]

            for intent in valid_intents:
                if intent in intent_response:
                    print(f"[Intent] LLM classified as: {intent}")
                    return intent

            print("[Intent] No match, defaulting to log_interaction")
            return "log_interaction"
        except Exception as e:
            print(f"[Intent] Error: {e}, defaulting to log_interaction")
            return "log_interaction"
