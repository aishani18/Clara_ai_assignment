
import json

memo = json.load(open("../outputs/accounts/bens_electric/v2/memo.json"))

agent = {
 "agent_name": memo["company_name"] + " Voice Assistant",
 "voice_style": "professional",
 "version": "v2",
 "system_prompt": f"""
You answer calls for {memo['company_name']}.

Business hours:
{memo['business_hours']}

Emergency routing:
{memo['emergency_routing_rules']}

During business hours:
- greet caller
- ask purpose
- collect name and phone
- transfer call

After hours:
- confirm if emergency
- collect name, phone, address
- transfer to dispatch
- if transfer fails promise follow up

Always ask if they need anything else before closing.
"""
}

with open("../outputs/accounts/bens_electric/v2/agent_spec.json","w") as f:
 json.dump(agent,f,indent=2)

print("v2 agent spec created")