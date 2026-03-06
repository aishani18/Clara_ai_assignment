import json
import os

def extract_demo_data(text):

    memo = {
        "account_id": "bens_electric",
        "company_name": "Ben's Electric",
        "business_hours": {
            "days": "",
            "start": "",
            "end": "",
            "timezone": ""
        },
        "office_address": "",
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": "",
        "non_emergency_routing_rules": "",
        "call_transfer_rules": "",
        "integration_constraints": "",
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": ""
    }

    lower = text.lower()

    if "electric" in lower:
        memo["services_supported"].append("electrical repair")

    if "emergency" in lower:
        memo["emergency_definition"].append("power outage")

    if "sprinkler" in lower:
        memo["services_supported"].append("sprinkler systems")

    return memo


with open("../dataset/demo_calls/bens_electric_demo.txt") as f:
    transcript = f.read()

memo = extract_demo_data(transcript)

os.makedirs("../outputs/accounts/bens_electric/v1", exist_ok=True)

with open("../outputs/accounts/bens_electric/v1/memo.json","w") as f:
    json.dump(memo,f,indent=2)

print("Demo extraction complete")