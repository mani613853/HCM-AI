# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently uses CORS. For production, implement JWT authentication.

---

## Endpoints

### 1. POST /api/chat

Process a user message through the LangGraph agent.

**Request:**
```json
{
  "message": "I met with Dr. Smith and discussed Product X"
}
```

**Response:**
```json
{
  "assistant_message": "✓ Interaction logged! Extracted information for Dr. Smith.",
  "form_data": {
    "hcp_name": "Dr. Smith",
    "interaction_date": "2024-01-20T10:30:00",
    "interaction_type": null,
    "products_discussed": "Product X",
    "discussion_notes": null,
    "sentiment": null,
    "samples_shared": false,
    "brochures_shared": false,
    "follow_up_required": false,
    "follow_up_date": null,
    "summary": null
  },
  "tool_used": "log_interaction",
  "tool_result": {
    "success": true,
    "message": "✓ Interaction logged! Extracted information for Dr. Smith."
  },
  "error": null
}
```

**Status Codes:**
- `200`: Success
- `422`: Validation error

---

### 2. POST /api/interactions

Save an interaction directly.

**Request:**
```json
{
  "hcp_name": "Dr. Smith",
  "interaction_date": "2024-01-20T10:30:00",
  "sentiment": "Positive",
  "samples_shared": true,
  "brochures_shared": true,
  "follow_up_required": true,
  "follow_up_date": "2024-01-27T10:00:00"
}
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "hcp_name": "Dr. Smith",
  "interaction_date": "2024-01-20T10:30:00",
  "sentiment": "Positive",
  "samples_shared": true,
  "brochures_shared": true,
  "follow_up_required": true,
  "follow_up_date": "2024-01-27T10:00:00",
  "created_at": "2024-01-20T10:35:00",
  "updated_at": "2024-01-20T10:35:00"
}
```

---

### 3. GET /api/interactions

List all interactions.

**Query Parameters:**
- `skip`: Number of records to skip (default: 0)
- `limit`: Number of records to return (default: 10)

**Response:**
```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "hcp_name": "Dr. Smith",
    "interaction_date": "2024-01-20T10:30:00",
    "sentiment": "Positive",
    ...
  }
]
```

---

### 4. GET /api/interactions/{id}

Get a specific interaction.

**Path Parameters:**
- `id`: Interaction UUID

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "hcp_name": "Dr. Smith",
  "interaction_date": "2024-01-20T10:30:00",
  "sentiment": "Positive",
  ...
}
```

**Status Codes:**
- `200`: Success
- `404`: Not found

---

### 5. GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 6. GET /

Root endpoint.

**Response:**
```json
{
  "status": "ok",
  "message": "AI-First CRM HCP Module API"
}
```

---

## Data Types

### Interaction Object

```typescript
interface Interaction {
  id: string;                    // UUID
  hcp_name: string;              // Healthcare Professional Name (required)
  interaction_date: string;      // ISO 8601 datetime
  interaction_type?: string;     // Type of interaction
  products_discussed?: string;   // Products mentioned
  discussion_notes?: string;     // Notes from discussion
  sentiment?: string;            // "Positive" | "Neutral" | "Negative"
  samples_shared: boolean;       // Default: false
  brochures_shared: boolean;     // Default: false
  follow_up_required: boolean;   // Default: false
  follow_up_date?: string;       // ISO 8601 datetime
  summary?: string;              // AI-generated summary
  created_at: string;            // ISO 8601 datetime
  updated_at: string;            // ISO 8601 datetime
}
```

---

## Error Handling

### Error Response Format

```json
{
  "detail": "Error description"
}
```

### Common Errors

| Status | Error | Description |
|--------|-------|-------------|
| 422 | Validation Error | Missing required fields |
| 404 | Not Found | Interaction ID doesn't exist |
| 500 | Internal Server Error | Server error |

---

## Rate Limiting

- **Free Groq tier**: 30 requests per minute
- **Response**: Error message with rate limit info

---

## CORS Headers

```
Access-Control-Allow-Origins: http://localhost:5173, http://localhost:3000
Access-Control-Allow-Methods: GET, POST, PUT, DELETE
Access-Control-Allow-Headers: Content-Type, Authorization
```

---

## Example Requests

### Using cURL

```bash
# Send a message
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "I met with Dr. Smith today and discussed Product X"}'

# Get all interactions
curl http://localhost:8000/api/interactions

# Get specific interaction
curl http://localhost:8000/api/interactions/123e4567-e89b-12d3-a456-426614174000
```

### Using Python

```python
import requests

# Send message
response = requests.post(
    "http://localhost:8000/api/chat",
    json={"message": "I met with Dr. Smith and discussed Product X"}
)
print(response.json())

# Get interactions
response = requests.get("http://localhost:8000/api/interactions")
print(response.json())
```

### Using JavaScript/Axios

```javascript
import axios from 'axios';

// Send message
const response = await axios.post('http://localhost:8000/api/chat', {
  message: 'I met with Dr. Smith and discussed Product X'
});
console.log(response.data);

// Get interactions
const response = await axios.get('http://localhost:8000/api/interactions');
console.log(response.data);
```

---

## OpenAPI/Swagger Documentation

Visit: **http://localhost:8000/docs**

Interactive API documentation with try-it-out functionality.

---

## Webhooks (Future Enhancement)

Support for webhooks to notify external systems when interactions are saved:

```json
POST /webhook/interactions/created
{
  "event": "interaction.created",
  "interaction": { ... }
}
```

---

For more details, refer to FastAPI documentation: https://fastapi.tiangolo.com/
