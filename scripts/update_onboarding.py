import json
import os

memo = json.load(open("../outputs/accounts/bens_electric/v1/memo.json"))

with open("../dataset/onboarding_calls/bens_electric_onboarding.txt") as f:
    transcript = f.read()

lower = transcript.lower()

if "8am" in lower:
    memo["business_hours"]["start"] = "08:00"

if "6pm" in lower:
    memo["business_hours"]["end"] = "18:00"

if "dispatch" in lower:
    memo["emergency_routing_rules"] = "transfer directly to dispatch"

os.makedirs("../outputs/accounts/bens_electric/v2", exist_ok=True)

with open("../outputs/accounts/bens_electric/v2/memo.json","w") as f:
    json.dump(memo,f,indent=2)

print("Onboarding update complete")