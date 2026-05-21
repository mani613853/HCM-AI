import requests
import json
import time

time.sleep(3)

test_cases = [
    ("Log new interaction with Dr. Smith, discussed medications, very positive", "log_interaction"),
    ("Actually, sentiment was negative not positive", "edit_interaction"),
    ("Clear everything and start fresh", "clear_form"),
    ("Please save this interaction", "save_interaction"),
    ("Summarize what we talked about", "summarize_interaction"),
]

print("=== Testing LLM Intent Classification ===\n")

passed = 0
failed = 0

for message, expected_intent in test_cases:
    try:
        response = requests.post(
            'http://localhost:8000/api/chat',
            json={"message": message},
            timeout=30
        )
        data = response.json()
        actual_intent = data.get('tool_used', 'unknown')
        status = "✓" if actual_intent == expected_intent else "✗"
        
        if actual_intent == expected_intent:
            passed += 1
        else:
            failed += 1
            
        print(f"{status} Message: {message[:50]}...")
        print(f"  Expected: {expected_intent}, Got: {actual_intent}\n")
    except Exception as e:
        print(f"✗ Error: {e}\n")
        failed += 1

print(f"\n=== Results: {passed} passed, {failed} failed ===")
