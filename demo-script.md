# Demo Script - AI-First CRM HCP Module

**Duration:** 15 minutes  
**Audience:** Product managers, engineers, stakeholders

---

## Pre-Demo Checklist

- [ ] All services running (`docker-compose up -d`)
- [ ] Backend health check: `curl http://localhost:8000/health`
- [ ] Frontend accessible: http://localhost:5173
- [ ] Groq API key is set in `backend/.env`
- [ ] Test one message to verify connection

---

## Demo Flow

### Part 1: Introduction (2 minutes)

**Talking Points:**

> "Today I want to show you a revolutionary approach to CRM data entry. Instead of having sales reps spend 20+ minutes manually filling out forms after every client meeting, our AI-first approach lets them describe what happened in natural language, and the AI assistant automatically populates the entire form.

> The key differentiator? Users never touch the form fields directly. The AI agent uses LangGraph tools to extract, validate, and save all data.

> This is built with modern technologies: React frontend, FastAPI backend, LangGraph for agent logic, and Groq LLM for intelligence."

**Show Architecture Diagram:**

Display the architecture diagram on screen:
- React UI ↔ FastAPI ↔ LangGraph ↔ Groq LLM ↔ PostgreSQL

---

### Part 2: UI Walkthrough (2 minutes)

**Navigate to:** http://localhost:5173

**Show:**
1. **Left Panel - Interaction Form**
   - Point out all form fields are read-only
   - Explain it's like a CRM dashboard
   - Show the organized sections:
     - Basic Information
     - Interaction Details
     - Sentiment & Materials
     - Follow-up
     - Summary

2. **Right Panel - AI Chat**
   - Clean chat interface
   - Input box at the bottom
   - Explain that this is where the magic happens
   - Tool badges will show which AI tool was used

---

### Part 3: Demo - Tool 1: Log Interaction (2 minutes)

**In Chat Panel, Type:**
```
I met with Dr. Sarah Johnson today and discussed our Product X and Product Y. 
The sentiment was positive and I shared brochures.
```

**Show Results:**
- ✅ Form updates automatically
- ✅ Tool badge shows "📝 Logged Interaction"
- Point out:
  - HCP Name: Dr. Sarah Johnson
  - Products Discussed: Product X and Product Y
  - Sentiment: Positive
  - Brochures Shared: Yes

**Explain:**
> "The LLM extracted all this structured data from a natural language description. Notice the user never touched a single form field - the AI did all the work."

---

### Part 4: Demo - Tool 2: Edit Interaction (2 minutes)

**In Chat Panel, Type:**
```
Actually, I made a mistake. The HCP's name is Dr. Sarah Chen, not Johnson. 
And the sentiment was neutral, not positive.
```

**Show Results:**
- ✅ Form updates with corrections
- ✅ Tool badge shows "✏️ Edited Fields"
- Only the mentioned fields are updated
- All other data is preserved

**Explain:**
> "The edit tool is smart enough to identify only the fields you want to change and applies corrections without overwriting other data."

---

### Part 5: Demo - Tool 3: Clear Form (1 minute)

**In Chat Panel, Type:**
```
Clear the form.
```

**Show Results:**
- ✅ All fields reset to empty
- ✅ Tool badge shows "🗑️ Form Cleared"

**Explain:**
> "When you're done with one interaction and want to start fresh, just ask the AI to clear."

---

### Part 6: Demo - Tool 4: Summarize (1 minute)

**Fill the form again first. Type:**
```
I had a meeting with Dr. Michael Brown. We discussed Product X and Product Z. 
The sentiment was very positive and we shared samples and brochures. 
Follow-up is required for January 25th.
```

**Then say:**
```
Summarize this interaction.
```

**Show Results:**
- ✅ Summary is generated and added to form
- ✅ Tool badge shows "📋 Summary Generated"
- ✅ Summary section is populated

**Example Summary Generated:**
> "Met with Dr. Michael Brown on Jan 15, 2024, discussing Products X and Z with positive sentiment. Both samples and brochures shared. Follow-up scheduled for Jan 25."

---

### Part 7: Demo - Tool 5: Save Interaction (1 minute)

**In Chat Panel, Type:**
```
Save this interaction.
```

**Show Results:**
- ✅ Tool badge shows "💾 Saved to Database"
- ✅ Success message with interaction ID
- ✅ Data is now in PostgreSQL

**Explain:**
> "The save tool validates all required fields and stores the interaction in our PostgreSQL database with timestamps and UUID for tracking."

---

### Part 8: Code Walkthrough (2 minutes)

**Show Backend Structure:**

Open `backend/app/agents/graph.py`

```python
class CRMAgent:
    def process_message(self, state: CRMState, user_message: str):
        # 1. Determine intent
        intent = self._determine_intent(user_message)
        
        # 2. Select and execute tool
        tool_func = self.tools[intent]
        tool_result = tool_func(user_message, state.form_data)
        
        # 3. Update state and return response
```

**Explain:**
> "The CRM Agent uses keyword-based intent detection plus the Groq LLM to understand what the user wants. Once it determines the intent, it selects the appropriate tool and executes it. The results flow back to the frontend in real-time."

**Show Frontend Integration:**

Open `frontend/src/store/interactionSlice.js`

```javascript
export const sendMessage = createAsyncThunk(
  'interaction/sendMessage',
  async (message) => {
    const response = await chatWithAgent(message);
    return response;  // Updates Redux state
  }
);
```

**Explain:**
> "The frontend uses Redux Toolkit for state management. When a message is sent, it dispatches an async thunk that calls the FastAPI `/api/chat` endpoint. The response automatically updates the form data."

---

### Part 9: Summary & Key Takeaways (2 minutes)

**Key Points:**

1. ✅ **AI-First Design:** No manual form filling
2. ✅ **5 Powerful Tools:** Log, Edit, Clear, Save, Summarize
3. ✅ **Natural Language:** Users describe interactions naturally
4. ✅ **Production Ready:** Docker, PostgreSQL, proper validation
5. ✅ **Modern Tech Stack:** React, FastAPI, LangGraph, Groq
6. ✅ **Extensible:** Easy to add more tools

**Business Impact:**

> "By automating form population:
> - Sales reps save 20+ minutes per interaction
> - Zero manual data entry errors
> - Consistent data quality
> - Better CRM hygiene
> - More time for actual sales work"

---

## Q&A Session

**Likely Questions:**

**Q: Can it handle complex scenarios?**
> "Yes! The LLM can understand nuanced descriptions. Multiple products, different sentiment values, follow-up schedules - all extracted accurately."

**Q: What about data validation?**
> "The save tool validates everything: required fields, sentiment values, follow-up dates. Invalid data is rejected with clear error messages."

**Q: How does it scale?**
> "With Docker Compose and PostgreSQL, it scales horizontally. You can add more backend instances and use a managed database service for production."

**Q: Can we customize the tools?**
> "Absolutely! The tool system is modular. You can add new tools for PDF export, email notifications, or integration with other systems."

**Q: What about data security?**
> "Production deployment should use HTTPS, JWT authentication, and proper database access controls. API keys are stored as environment variables."

---

## Sample Test Prompts (if needed)

1. **Simple:** "Met Dr. Smith, discussed Product X, positive sentiment"
2. **Complex:** "Had a 2-hour discussion with Dr. Johnson and Dr. Lee about our Q1 offerings. Very positive feedback. Shared samples and brochures. Need follow-up on Feb 15."
3. **Correction:** "Actually that was Dr. Chen, not Dr. Johnson"
4. **Data Extraction:** "The meeting was on January 15, 2024"
5. **Timestamp:** "Just now I met with someone at 3 PM"

---

## Recording Tips (if you want to screen record)

1. Zoom to 125% for better visibility
2. Use Dark mode for contrast
3. Test microphone audio beforehand
4. Speak clearly about what you're doing
5. Pause between steps to let viewers follow along
6. Highlight errors gracefully (they show system robustness)

---

## Post-Demo Follow-up

**Thank you slide:**

> "Thank you for watching. Here are resources to get started:
> - GitHub repo: [link]
> - Documentation: See README.md
> - Quick start: docker-compose up -d
> - Groq API key: https://console.groq.com"

**Next Steps:**
- Gather feedback
- Discuss customization needs
- Plan integration with existing systems
- Training for sales team

---

## Troubleshooting During Demo

| Issue | Solution |
|-------|----------|
| API timeout | Groq free tier rate limit (30/min). Wait 2 min and retry. |
| Form not updating | Refresh page (F5). Check backend logs. |
| Port already in use | Kill the process and restart docker-compose. |
| Database error | Verify DATABASE_URL in .env. Check PostgreSQL logs. |

---

**End of Demo Script**

Total time: ~15 minutes with Q&A
