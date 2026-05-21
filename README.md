# AI-First CRM HCP Module

A production-ready Healthcare Professional (HCP) Customer Relationship Management (CRM) module with an AI-powered assistant that uses LangGraph to intelligently populate interaction forms.

## 🎯 Overview

This application demonstrates an **AI-first approach** to CRM data entry. Instead of manually filling forms, users describe their interactions naturally in conversational language, and the AI assistant:

1. **Understands intent** from natural language descriptions
2. **Extracts structured data** using LangGraph tools
3. **Populates the form automatically** without manual input
4. **Validates and saves** interactions to PostgreSQL

### Key Features

- ✅ **Split-screen UI**: Form on left, AI chat on right
- ✅ **5 LangGraph Tools**: Log, Edit, Clear, Save, Summarize
- ✅ **No Manual Form Filling**: AI populates everything
- ✅ **Production-Ready**: Docker, PostgreSQL, proper error handling
- ✅ **Modern Stack**: React, FastAPI, LangGraph, Groq LLM
- ✅ **Real-time Updates**: Form updates as you chat

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    React Frontend (Vite)                     │
│  ┌──────────────────┬──────────────────────────────────┐    │
│  │ Interaction Form │      AI Chat Assistant           │    │
│  │   (Read-only)    │   (Send Messages → Tools)        │    │
│  │  Redux Toolkit   │   Tool Execution Feedback        │    │
│  └──────────────────┴──────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
                    HTTP (Axios Client)
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  POST /api/chat  ← Processes User Messages            │   │
│  │  ┌─────────────────────────────────────────────────┐ │   │
│  │  │ LangGraph CRM Agent                             │ │   │
│  │  │  1. Receive message                             │ │   │
│  │  │  2. Determine intent with Groq LLM             │ │   │
│  │  │  3. Select tool (log, edit, clear, save, sum)  │ │   │
│  │  │  4. Execute tool with Groq LLM                 │ │   │
│  │  │  5. Return results + updated form              │ │   │
│  │  └─────────────────────────────────────────────────┘ │   │
│  │                                                       │   │
│  │  Tools:                                              │   │
│  │  • log_interaction → Extract from natural language  │   │
│  │  • edit_interaction → Update specific fields        │   │
│  │  • clear_form → Reset all fields                    │   │
│  │  • save_interaction → Validate & persist to DB      │   │
│  │  • summarize_interaction → Generate AI summary      │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  PostgreSQL Database      │    Groq API (Llama 3.3)         │
│  • interactions table     │    • LLM inference              │
│  • Full CRUD ops         │    • Intent detection            │
│  • Timestamps            │    • Data extraction             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

### Frontend
- **React 18** with Vite (fast bundling)
- **Redux Toolkit** (state management)
- **Tailwind CSS** (styling)
- **Inter Font** (typography)
- **Axios** (HTTP client)

### Backend
- **Python 3.11+**
- **FastAPI** (async web framework)
- **SQLAlchemy** (ORM)
- **Pydantic** (data validation)
- **LangChain + LangGraph** (agent framework)
- **Groq API** with configurable model support. The demo uses `llama-3.3-70b-versatile` because Groq has decommissioned `gemma2-9b-it`.

### Database
- **PostgreSQL 15** (production database)

### DevOps
- **Docker** + **Docker Compose** (containerization)

---

## 📋 Database Schema

### interactions table

```sql
CREATE TABLE interactions (
    id UUID PRIMARY KEY,
    hcp_name VARCHAR(255) NOT NULL,
    interaction_date TIMESTAMP NOT NULL,
    interaction_time VARCHAR(5),
    interaction_type VARCHAR(100),
    attendees TEXT,
    topics_discussed TEXT,
    summarize_from_voice BOOLEAN DEFAULT FALSE,
    materials_shared TEXT,
    samples_distributed TEXT,
    sentiment VARCHAR(50),  -- Positive, Neutral, Negative
    outcomes TEXT,
    follow_up_actions TEXT,
    ai_suggested_followups TEXT,
    summary TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- Groq API Key (free at https://console.groq.com)

### 1. Clone and Setup

```bash
cd ai-first-crm
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

### 2. Add Groq API Key

Edit `backend/.env`:
```env
GROQ_API_KEY=your_groq_api_key_here
DATABASE_URL=postgresql://postgres:postgres@db:5432/crm_db
MODEL_NAME=llama-3.3-70b-versatile
GROQ_FALLBACK_MODEL=llama-3.3-70b-versatile
```

Note: The original assignment names `gemma2-9b-it`, but Groq now returns `model_decommissioned` for that model. This project keeps the Groq/LangGraph requirement and runs with the allowed `llama-3.3-70b-versatile` model for a working demo.

### 3. Start with Docker Compose

```bash
docker-compose up -d
```

**Wait for services to be healthy:**
- Backend: http://localhost:8000
- Frontend: http://localhost:5173
- PostgreSQL: localhost:5432

### 4. Access the Application

Open browser: **http://localhost:5173**

---

## 💬 Using the AI Assistant

### Try These Examples

1. **Log an interaction:**
   > "Today I met with Dr. Smith and discussed Product X. The sentiment was positive and I shared brochures."

2. **Edit specific fields:**
   > "Actually, the sentiment was negative, not positive."

3. **Generate a summary:**
   > "Summarize this interaction."

4. **Save to database:**
   > "Save this interaction."

5. **Clear the form:**
   > "Clear the form."

---

## 🛠️ LangGraph Tools Explained

### Tool 1: log_interaction

**Purpose:** Extract structured data from natural language descriptions.

**How it works:**
- User describes an interaction conversationally
- LLM analyzes the text and extracts structured fields
- Form is populated automatically
- Existing data is preserved unless explicitly changed

**Example:**
```
Input: "Met Dr. Johnson, discussed Product Y, sentiment positive, samples given"
Output: {
  "hcp_name": "Dr. Johnson",
  "topics_discussed": "Product Y",
  "sentiment": "Positive",
  "samples_distributed": "Samples given"
}
```

---

### Tool 2: edit_interaction

**Purpose:** Update specific fields based on corrections.

**How it works:**
- User corrects or updates specific information
- LLM identifies only the fields to change
- Updates are merged with existing form data
- Other fields remain unchanged

**Example:**
```
Input: "Change name to Dr. Sarah and sentiment to neutral"
Output: {
  "hcp_name": "Dr. Sarah",
  "sentiment": "Neutral"
}
```

---

### Tool 3: clear_form

**Purpose:** Reset all form fields to default values.

**Trigger:** The LangGraph agent calls this tool when the LLM classifies the user request as a clear/reset/start-over action.

**Output:**
```json
{
  "hcp_name": null,
  "interaction_date": null,
  ...all fields reset...
}
```

---

### Tool 4: save_interaction

**Purpose:** Validate and persist interaction to PostgreSQL.

**Validations:**
- ✅ HCP Name is required
- ✅ Sentiment must be Positive/Neutral/Negative
- ✅ Follow-up Date required if Follow-up Required = true
- ✅ All dates in valid format

**Example Response:**
```json
{
  "success": true,
  "message": "✓ Interaction saved successfully (ID: 12a4b5c6...)",
  "interaction_id": "12a4b5c6-d7e8-4f9a-b1c2-3d4e5f6a7b8c"
}
```

---

### Tool 5: summarize_interaction

**Purpose:** Generate a concise AI-powered summary.

**How it works:**
- Analyzes all form fields
- Generates 2-3 sentence professional summary
- Includes HCP name, key products, sentiment, follow-up actions

**Example Output:**
```
"Met with Dr. Smith on Jan 15, 2024, discussing Product X with positive 
sentiment. Brochures were shared. Follow-up meeting scheduled for Jan 22."
```

---

## 📁 Project Structure

```
ai-first-crm/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── InteractionForm.jsx       # CRM form (read-only)
│   │   │   ├── ChatPanel.jsx              # AI chat interface
│   │   │   ├── ChatMessage.jsx            # Message display
│   │   │   └── ToolBadge.jsx              # Tool execution indicator
│   │   ├── store/
│   │   │   ├── store.js                   # Redux store
│   │   │   └── interactionSlice.js        # Redux slice
│   │   ├── services/
│   │   │   └── api.js                     # Axios API client
│   │   ├── App.jsx                        # Main app component
│   │   ├── main.jsx                       # Entry point
│   │   └── index.css                      # Global styles
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── Dockerfile
│   └── .env
│
├── backend/
│   ├── app/
│   │   ├── main.py                        # FastAPI app
│   │   ├── database.py                    # SQLAlchemy setup
│   │   ├── models.py                      # DB models
│   │   ├── schemas.py                     # Pydantic schemas
│   │   ├── api/
│   │   │   └── chat.py                    # Chat endpoint
│   │   ├── agents/
│   │   │   ├── graph.py                   # LangGraph agent
│   │   │   ├── state.py                   # Agent state
│   │   │   └── prompts.py                 # LLM prompts
│   │   └── tools/
│   │       ├── log_interaction.py         # Tool 1
│   │       ├── edit_interaction.py        # Tool 2
│   │       ├── clear_form.py              # Tool 3
│   │       ├── save_interaction.py        # Tool 4
│   │       └── summarize_interaction.py   # Tool 5
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
│
├── docker-compose.yml
├── README.md
├── demo-script.md
└── .gitignore
```

---

## 🔌 API Endpoints

### Chat Endpoint

**POST** `/api/chat`

Request:
```json
{
  "message": "I met with Dr. Smith today and discussed Product X"
}
```

Response:
```json
{
  "assistant_message": "✓ Interaction logged! Extracted information for Dr. Smith.",
  "form_data": {
    "hcp_name": "Dr. Smith",
    "topics_discussed": "Product X",
    "sentiment": null,
    ...
  },
  "tool_used": "log_interaction",
  "tool_result": {
    "success": true,
    "message": "✓ Interaction logged! Extracted information for Dr. Smith."
  },
  "error": null
}
```

### Other Endpoints (REST API)

- **POST** `/api/interactions` - Save interaction
- **GET** `/api/interactions` - List all interactions
- **GET** `/api/interactions/{id}` - Get specific interaction

---

## 🧪 Testing

### Run Backend Tests

```bash
cd backend
pip install pytest pytest-asyncio
pytest
```

### Run Frontend Tests

```bash
cd frontend
npm install
npm run test
```

---

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Backend port 8000
lsof -i :8000
kill -9 <PID>

# Frontend port 5173
lsof -i :5173
kill -9 <PID>
```

### Database Connection Error

```bash
# Check PostgreSQL is running
docker-compose logs db

# Verify DATABASE_URL in backend/.env
```

### Groq API Rate Limit

```
Rate limit: 30 requests per minute (free tier)
Solution: Add delays between requests in testing
```

### Form Not Updating

1. Check browser console (F12) for errors
2. Verify backend is running: `curl http://localhost:8000/health`
3. Check API response in Network tab

---

## 📚 Understanding LangGraph

LangGraph is a framework for building agentic systems. In this project:

1. **State:** Maintains conversation history and form data
2. **Nodes:** Define actions (intent detection, tool execution)
3. **Edges:** Define transitions between nodes
4. **Tools:** Executable functions that modify form data

**Agent Flow:**
```
User Message → Determine Intent → Select Tool → Execute → Update State → Respond
```

---

## 🎓 Learning Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/)
- [Redux Toolkit Guide](https://redux-toolkit.js.org/)
- [Groq API Docs](https://console.groq.com/docs)
- [Tailwind CSS](https://tailwindcss.com/)

---

## 🔐 Security Considerations

- Store Groq API keys in environment variables only
- Use HTTPS in production
- Validate all user inputs on backend
- Implement rate limiting for API endpoints
- Use PostgreSQL authentication
- Consider adding JWT for frontend-backend auth

---

## 📝 Sample Data & Demo Prompts

### Demo Prompt Sequence

1. **Initialize:**
   > "I had a meeting with Dr. Emily Chen today."

2. **Add Details:**
   > "We discussed our latest product line and also Vitamin D supplements."

3. **Add Sentiment:**
   > "The meeting went really well, sentiment was very positive."

4. **Add Materials:**
   > "I shared our product brochures and some samples."

5. **Schedule Follow-up:**
   > "We should follow up next Tuesday, so mark that I need to follow up on Jan 23."

6. **Generate Summary:**
   > "Can you summarize this interaction?"

7. **Save:**
   > "Save this to the database."

---

## 🚢 Production Deployment

### On AWS/Azure/GCP

1. Push Docker images to container registry
2. Set up managed PostgreSQL
3. Configure environment variables
4. Deploy backend service (ECS, App Service, Cloud Run)
5. Deploy frontend (S3+CloudFront, Blob Storage, Cloud Storage)
6. Set up CI/CD pipeline

---

## 📄 License

MIT License - Feel free to use this project as a reference.

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- Multi-language support
- Advanced analytics dashboard
- Bulk import from spreadsheets
- Export to PDF/Excel
- Notification system
- Mobile app

---

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review API documentation
3. Check backend logs: `docker-compose logs backend`
4. Check frontend console (F12)

---

**Built with ❤️ by AI Engineers**

Last updated: January 2024
