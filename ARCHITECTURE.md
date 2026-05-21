# ARCHITECTURE DIAGRAM

```mermaid
graph TB
    subgraph Frontend["🖥️ Frontend (React + Vite)"]
        App["App.jsx<br/>Main App"]
        Form["InteractionForm.jsx<br/>Read-only CRM Form"]
        Chat["ChatPanel.jsx<br/>Chat Interface"]
        Redux["Redux Toolkit<br/>State Management"]
        API["API Service<br/>Axios Client"]
    end

    subgraph Backend["⚙️ Backend (FastAPI)"]
        FastAPI["FastAPI Application<br/>main.py"]
        ChatAPI["Chat Endpoint<br/>POST /api/chat"]
        Agent["LangGraph Agent<br/>graph.py"]
        Intent["Intent Detection<br/>Keyword + LLM"]
    end

    subgraph Tools["🛠️ LangGraph Tools"]
        Tool1["Tool 1<br/>log_interaction.py<br/>Extract from text"]
        Tool2["Tool 2<br/>edit_interaction.py<br/>Update fields"]
        Tool3["Tool 3<br/>clear_form.py<br/>Reset form"]
        Tool4["Tool 4<br/>save_interaction.py<br/>Persist to DB"]
        Tool5["Tool 5<br/>summarize_interaction.py<br/>Generate summary"]
    end

    subgraph External["☁️ External Services"]
        Groq["Groq LLM API<br/>gemma2-9b-it<br/>LLM Inference"]
    end

    subgraph Database["🗄️ Database"]
        PostgreSQL["PostgreSQL 15<br/>interactions Table"]
    end

    subgraph Models["📊 Data Models"]
        SQLAlchemy["SQLAlchemy Models<br/>models.py"]
        Pydantic["Pydantic Schemas<br/>schemas.py"]
        State["Agent State<br/>state.py"]
    end

    App --> Form
    App --> Chat
    Form --> Redux
    Chat --> Redux
    Redux --> API
    API -->|HTTP POST /api/chat| ChatAPI
    ChatAPI --> Agent
    Agent --> Intent
    Intent -->|Select Tool| Tool1
    Intent -->|Select Tool| Tool2
    Intent -->|Select Tool| Tool3
    Intent -->|Select Tool| Tool4
    Intent -->|Select Tool| Tool5
    Tool1 -->|LLM Call| Groq
    Tool5 -->|LLM Call| Groq
    Tool4 -->|Save| PostgreSQL
    Tool4 -->|Query| PostgreSQL
    Agent --> State
    ChatAPI -->|Response| API
    API -->|Update Form| Redux
    Redux --> Form
    Redux --> Chat

    style Frontend fill:#e1f5ff,stroke:#01579b
    style Backend fill:#f3e5f5,stroke:#4a148c
    style Tools fill:#e8f5e9,stroke:#1b5e20
    style External fill:#fff3e0,stroke:#e65100
    style Database fill:#fce4ec,stroke:#880e4f
    style Models fill:#f1f8e9,stroke:#33691e
```

---

## Component Interaction Flow

```mermaid
sequenceDiagram
    User->>ChatPanel: "I met Dr. Smith..."
    ChatPanel->>Redux: Dispatch sendMessage
    Redux->>API: POST /api/chat
    API->>FastAPI: HTTP Request
    FastAPI->>Agent: process_message()
    Agent->>Intent: Determine intent
    Intent->>Tool1: "log_interaction"
    Tool1->>Groq: Extract entities
    Groq-->>Tool1: Extracted data
    Tool1-->>Agent: Updated form_data
    Agent-->>FastAPI: Response
    FastAPI-->>API: JSON Response
    API->>Redux: Update state
    Redux->>Form: Re-render with data
    Redux->>Chat: Add message
    Form-->>User: Form populated ✓
    Chat-->>User: Message + tool badge
```

---

## Technology Stack Diagram

```mermaid
graph LR
    React["⚛️ React 18<br/>Vite"]
    Redux["🔄 Redux Toolkit<br/>State"]
    Tailwind["🎨 Tailwind CSS<br/>Styling"]
    Axios["📡 Axios<br/>HTTP"]
    
    FastAPI["⚡ FastAPI<br/>Web Framework"]
    SQLAlchemy["🗄️ SQLAlchemy<br/>ORM"]
    Pydantic["✅ Pydantic<br/>Validation"]
    
    LangGraph["🔗 LangGraph<br/>Agent"]
    LangChain["⛓️ LangChain<br/>Framework"]
    Groq["🤖 Groq API<br/>gemma2-9b-it"]
    
    Postgres["🐘 PostgreSQL<br/>Database"]
    Docker["🐳 Docker<br/>Containers"]
    
    React --> Redux
    Redux --> Axios
    Axios --> FastAPI
    FastAPI --> SQLAlchemy
    SQLAlchemy --> Postgres
    FastAPI --> Pydantic
    FastAPI --> LangGraph
    LangGraph --> LangChain
    LangChain --> Groq
    FastAPI --> Docker
    React --> Tailwind
    React --> Docker
    
    style React fill:#61dafb
    style Redux fill:#764abc
    style FastAPI fill:#009688
    style LangGraph fill:#3f51b5
    style Groq fill:#ff9800
    style Postgres fill:#336791
    style Docker fill:#2496ed
```

---

## Data Flow Diagram

```mermaid
graph TD
    Start["User Message<br/>Natural Language"]
    Start --> A["Message reaches<br/>ChatPanel"]
    A --> B["Redux Thunk<br/>sendMessage()"]
    B --> C["HTTP POST<br/>/api/chat"]
    C --> D["FastAPI Endpoint<br/>chat.py"]
    D --> E["Create CRMState"]
    E --> F["CRM Agent<br/>Determines Intent"]
    F --> G{Intent?}
    G -->|log_interaction| H1["Tool 1: Log"]
    G -->|edit_interaction| H2["Tool 2: Edit"]
    G -->|clear_form| H3["Tool 3: Clear"]
    G -->|save_interaction| H4["Tool 4: Save"]
    G -->|summarize| H5["Tool 5: Summarize"]
    H1 --> I["Groq LLM<br/>Extract Data"]
    H2 --> I
    H5 --> I
    H3 --> J["Reset Form"]
    H4 --> K["Validate & Save<br/>to PostgreSQL"]
    I --> L["Return Result"]
    J --> L
    K --> L
    L --> M["Update State<br/>form_data"]
    M --> N["Return Response<br/>JSON"]
    N --> O["Redux Updates"]
    O --> P["Form Re-renders"]
    O --> Q["Chat Message Added"]
    P --> R["User sees<br/>populated form"]
    Q --> S["User sees<br/>tool badge"]
    R --> End["✅ Complete"]
    S --> End
```

---

## Deployment Architecture

```mermaid
graph TB
    subgraph Local["📱 Local Development"]
        React_Dev["React Dev Server<br/>:5173"]
        FastAPI_Dev["FastAPI Dev<br/>:8000"]
        Postgres_Dev["PostgreSQL<br/>:5432"]
    end

    subgraph Docker["🐳 Docker Compose"]
        React_Docker["React Container"]
        FastAPI_Docker["FastAPI Container"]
        Postgres_Docker["PostgreSQL Container"]
    end

    subgraph Production["☁️ Production (AWS/Azure)"]
        LB["Load Balancer<br/>ALB/App Gateway"]
        Backend_Prod["ECS/App Service<br/>FastAPI"]
        Frontend_Prod["CloudFront/Static<br/>React SPA"]
        RDS["RDS PostgreSQL<br/>Managed DB"]
    end

    Local -->|docker-compose up| Docker
    Docker -->|Push to ECR| Production
    LB --> Backend_Prod
    LB --> Frontend_Prod
    Backend_Prod --> RDS
    Frontend_Prod -->|API Calls| Backend_Prod
```

---

This architecture demonstrates:

- **Separation of Concerns**: Clear frontend/backend/database boundaries
- **Tool-based Design**: Modular, extensible LangGraph tools
- **State Management**: Redux for frontend state, CRMState for agent
- **Validation**: Pydantic for request validation, tool validation
- **Scalability**: Docker-ready, microservices-compatible
- **Monitoring**: Clear data flows for debugging

---

**For detailed implementation, refer to README.md and API_DOCS.md**
