"""
Chat API endpoint for CRM interactions
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import ChatMessage, ChatResponse
from app.database import get_db
from app.agents.graph import CRMAgent
from app.agents.state import CRMState

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(
    message: ChatMessage,
    db: Session = Depends(get_db)
) -> ChatResponse:
    """
    Chat endpoint that processes user messages through the CRM agent.
    
    The agent:
    1. Receives the user message
    2. Determines intent
    3. Selects and executes the appropriate tool
    4. Updates form data
    5. Returns assistant response
    """
    try:
        # Initialize agent (with env vars loaded)
        agent = CRMAgent()
        
        # Create initial state with form data from request (to preserve edits)
        state = CRMState()
        
        # If form_data is provided, use it to initialize the state
        if message.form_data:
            state.form_data.update(message.form_data)
        
        # Process message through agent
        updated_state = agent.process_message(state, message.message)
        
        # Get last assistant message
        assistant_messages = [
            msg for msg in updated_state.messages
            if msg.get("role") == "assistant"
        ]
        
        assistant_message = ""
        if assistant_messages:
            assistant_message = assistant_messages[-1].get("content", "")
        
        return ChatResponse(
            assistant_message=assistant_message,
            form_data=updated_state.form_data,
            tool_used=updated_state.last_tool,
            tool_result=updated_state.tool_result,
            error=updated_state.error,
        )
    
    except Exception as e:
        return ChatResponse(
            assistant_message=f"An error occurred: {str(e)}",
            form_data={},
            error=str(e),
        )
