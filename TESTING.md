# Testing Guide

## Backend Tests

### Unit Tests for Tools

Create `backend/tests/test_tools.py`:

```python
import pytest
from app.tools.log_interaction import log_interaction_tool
from app.tools.clear_form import clear_form_tool

def test_log_interaction():
    message = "Met Dr. Smith, discussed Product X, sentiment positive"
    form_data = {}
    result = log_interaction_tool(message, form_data)
    
    assert result["success"] == True
    assert result["form_data"]["hcp_name"] == "Dr. Smith"
    assert result["form_data"]["sentiment"] == "Positive"

def test_clear_form():
    form_data = {"hcp_name": "Dr. Smith", "sentiment": "Positive"}
    result = clear_form_tool("clear", form_data)
    
    assert result["success"] == True
    assert result["form_data"]["hcp_name"] is None
    assert result["form_data"]["sentiment"] is None
```

### Run Tests

```bash
cd backend
pip install pytest
pytest tests/
```

## Frontend Tests

### Component Tests

Create `frontend/src/components/__tests__/ChatPanel.test.jsx`:

```javascript
import { render, screen } from '@testing-library/react';
import { Provider } from 'react-redux';
import { configureStore } from '@reduxjs/toolkit';
import ChatPanel from '../ChatPanel';
import interactionReducer from '../../store/interactionSlice';

const mockStore = configureStore({
  reducer: {
    interaction: interactionReducer,
  },
});

test('renders chat panel', () => {
  render(
    <Provider store={mockStore}>
      <ChatPanel />
    </Provider>
  );
  expect(screen.getByPlaceholderText(/describe your interaction/i)).toBeInTheDocument();
});
```

## Integration Tests

### API Integration Test

```bash
# Test the chat endpoint
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "I met with Dr. Smith and discussed Product X"}'
```

## Test Coverage

```bash
cd backend
pip install coverage
coverage run -m pytest tests/
coverage report
coverage html  # View at htmlcov/index.html
```

## E2E Testing

Use Cypress or Playwright for end-to-end tests:

```bash
npm install cypress --save-dev
npx cypress open
```

Test scenarios:
1. Load page
2. Send message
3. Verify form updates
4. Verify tool badge appears
5. Test all 5 tools
