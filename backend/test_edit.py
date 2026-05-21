import requests
import json
import time

# Step 1: Log initial interaction
print("=== STEP 1: LOG INTERACTION ===")
try:
    response1 = requests.post('http://localhost:8000/api/chat', json={"message": "Log interaction: Met with Dr. Smith. Discussed blood pressure meds. Sentiment was positive."})
    data1 = response1.json()
    print(f"Status Code: {response1.status_code}")
    print(f"Tool used: {data1.get('tool_used')}")
    print(f"Form data after logging:\n{json.dumps(data1.get('form_data'), indent=2)}")
    form_data_after_log = data1.get('form_data')

    # Step 2: Edit the interaction
    print("\n=== STEP 2: EDIT INTERACTION ===")
    response2 = requests.post('http://localhost:8000/api/chat', 
        json={"message": "Sorry, the name was Dr. John, not Dr. Smith. And sentiment was actually negative.", "form_data": form_data_after_log})
    data2 = response2.json()
    print(f"Status Code: {response2.status_code}")
    print(f"Tool used: {data2.get('tool_used')}")
    print(f"Assistant: {data2.get('assistant_message')}")
    print(f"Form data after edit:\n{json.dumps(data2.get('form_data'), indent=2)}")

    # Verify edits worked
    final_form = data2.get('form_data', {})
    print("\n=== VERIFICATION ===")
    print(f"HCP Name: {final_form.get('hcp_name')} (should be 'Dr. John')")
    print(f"Sentiment: {final_form.get('sentiment')} (should be 'Negative')")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
