import json

memo = json.load(open("../outputs/accounts/bens_electric/v1/memo.json"))

agent = {
 "agent_name": memo["company_name"] + " Voice Assistant",
 "voice_style": "professional",
 "version": "v1",
 "system_prompt": f"""
You answer phone calls for {memo['company_name']}.

During business hours:
- greet caller
- ask purpose
- collect name and phone number
- transfer call if needed
- if transfer fails apologize and collect message

After hours:
- greet caller
- ask if emergency
- if emergency collect name, phone, address
- attempt transfer
- if transfer fails promise follow up

Always ask if caller needs anything else before ending.
"""
}

with open("../outputs/accounts/bens_electric/v1/agent_spec.json","w") as f:
 json.dump(agent,f,indent=2)

print("Agent spec generated")