# Sample API Prompts for Testing

This file contains example prompts you can use to test the AI CRM agent.

## Basic Interaction Logging

### Prompt 1: Simple Meeting
```
I met with Dr. Smith today and discussed Product X.
```

**Expected Output:**
- hcp_name: Dr. Smith
- interaction_date: Today's date
- products_discussed: Product X

---

### Prompt 2: Detailed Interaction
```
Today I met with Dr. Sarah Johnson and discussed our Product X efficacy. 
The sentiment was positive and I shared brochures and samples.
```

**Expected Output:**
- hcp_name: Dr. Sarah Johnson
- products_discussed: Product X
- sentiment: Positive
- brochures_shared: true
- samples_shared: true

---

### Prompt 3: Multiple Products
```
Met Dr. Michael Chen. Discussed Product X, Product Y, and Product Z. 
Sentiment was neutral. Only shared brochures.
```

**Expected Output:**
- hcp_name: Dr. Michael Chen
- products_discussed: Product X, Product Y, and Product Z
- sentiment: Neutral
- brochures_shared: true
- samples_shared: false

---

## Editing/Correction Prompts

### Prompt 4: Name Correction
```
Sorry, I made a mistake. The doctor's name was Dr. John Smith, not just Smith.
```

**Expected Output:**
- hcp_name: Dr. John Smith

---

### Prompt 5: Sentiment Correction
```
Actually, looking back, the sentiment was negative, not positive.
```

**Expected Output:**
- sentiment: Negative

---

### Prompt 6: Multiple Field Corrections
```
Let me correct a few things:
1. The date was January 15, not today
2. We also discussed Product Z
3. Sentiment should be very positive
```

**Expected Output:**
- interaction_date: 2024-01-15
- products_discussed: (should include Product Z)
- sentiment: Positive

---

## Follow-up Prompts

### Prompt 7: Schedule Follow-up
```
We need to follow up on January 25th.
```

**Expected Output:**
- follow_up_required: true
- follow_up_date: 2024-01-25

---

### Prompt 8: Complex Follow-up
```
The HCP requested a follow-up meeting next Tuesday at 2 PM to discuss 
new product features and get feedback on samples.
```

**Expected Output:**
- follow_up_required: true
- follow_up_date: (next Tuesday)

---

## Summary Prompts

### Prompt 9: Generate Summary
```
Can you create a summary of this interaction?
```

**Expected Output:**
- summary: (2-3 sentence professional summary)

---

### Prompt 10: Summary Request (Alternative)
```
Summarize what we discussed.
```

**Expected Output:**
- summary: (generated summary)

---

## Save Prompts

### Prompt 11: Save Interaction
```
Save this interaction to the database.
```

**Expected Output:**
- Success message with interaction ID
- Data persisted to PostgreSQL

---

### Prompt 12: Save with Confirmation
```
Everything looks good. Please save this now.
```

**Expected Output:**
- Success message

---

## Clear Prompts

### Prompt 13: Clear Form
```
Clear the form and start fresh.
```

**Expected Output:**
- All fields reset to default/empty

---

### Prompt 14: Reset (Alternative)
```
Reset the form.
```

**Expected Output:**
- All fields cleared

---

## Conversation Flow Examples

### Example Flow 1: Full Interaction

```
Step 1: Log
User: "I met with Dr. Emily Rodriguez today and discussed our new Product X line."
Expected: Form populated with HCP name and product

Step 2: Add Details
User: "The sentiment was positive and we scheduled a follow-up for next Thursday."
Expected: Sentiment and follow-up date added

Step 3: Correct
User: "Actually, the name was Dr. Emily Garcia, not Rodriguez."
Expected: HCP name corrected

Step 4: Add Materials
User: "I also shared brochures and some product samples."
Expected: Checkboxes for brochures and samples checked

Step 5: Summarize
User: "Summarize this meeting."
Expected: AI-generated summary appears

Step 6: Save
User: "Save this."
Expected: Saved to database, interaction ID returned
```

---

### Example Flow 2: Quick Correction

```
Step 1: Log
User: "Met with Dr. Johnson, discussed Product X, positive sentiment."
Expected: Form populated

Step 2: Edit Multiple
User: "It was Dr. Sarah Johnson, the sentiment was actually neutral, and we discussed Products X and Y."
Expected: All three fields updated

Step 3: Save
User: "Save."
Expected: Saved successfully
```

---

### Example Flow 3: Complex Interaction

```
User: "Had a 2-hour meeting with Dr. Christopher Lee from Metro Hospital. 
We discussed our entire Q1 product portfolio including Product X, Product Y, 
and the new Product Z. The conversation was very positive. 
He expressed significant interest and requested samples of Products X and Y. 
I also left him with our latest brochures. 
We agreed to reconnect on February 15th at 10 AM to discuss implementation details 
and bulk purchasing options."

Expected Results:
- hcp_name: Dr. Christopher Lee
- interaction_date: Today
- products_discussed: Product X, Product Y, Product Z
- sentiment: Positive
- samples_shared: true
- brochures_shared: true
- follow_up_required: true
- follow_up_date: 2024-02-15
```

---

## Edge Cases / Advanced Tests

### Test 1: Missing Required Field
```
User: "Just discussed the new product line."
Expected: Form partially fills, but note about missing HCP name
```

---

### Test 2: Invalid Sentiment
```
User: "The sentiment was okay."
Expected: LLM should map to "Neutral" or ask for clarification
```

---

### Test 3: Date Variations
```
User: "Met them last Tuesday about Product X."
Expected: System should calculate the date correctly
```

---

### Test 4: Ambiguous Information
```
User: "We talked about stuff."
Expected: Form might not populate much, but no error
```

---

## Testing Against API Directly (cURL)

### Test with cURL

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "I met with Dr. Smith and discussed Product X. Sentiment was positive."}'
```

**Expected Response:**
```json
{
  "assistant_message": "✓ Interaction logged! Extracted information for Dr. Smith.",
  "form_data": {
    "hcp_name": "Dr. Smith",
    "products_discussed": "Product X",
    "sentiment": "Positive",
    ...
  },
  "tool_used": "log_interaction",
  "tool_result": {
    "success": true,
    "message": "✓ Interaction logged! Extracted information for Dr. Smith."
  }
}
```

---

## Performance Testing

### Load Test Prompt
```
Run this multiple times rapidly to test rate limiting:
"Quick meeting with Dr. Smith about Product X."
```

**Expected Behavior:**
- First 30 requests succeed
- 31st request hits Groq rate limit (30/min free tier)
- Error message displayed

---

## Notes for Testers

1. **Groq Rate Limit:** Free tier is 30 requests per minute
2. **Timestamps:** Use relative dates ("today", "tomorrow") or ISO format
3. **Product Names:** Be specific (Product X, Product Y, etc.)
4. **Sentiment:** Use "Positive", "Neutral", or "Negative" for best results
5. **Corrections:** Use words like "actually", "correction", "change" for edit tool
6. **Save:** Always validate form before saving

---

**Last Updated:** January 2024
