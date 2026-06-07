# Call Test Plan

Owner agents: Retell/Vapi Voice Agent and Observability Agent.

## Required Founder Fields

```text
TEST_CALLER_NAME:
TEST_CALLER_PHONE:
TEST_VERTICAL:
EXPECTED_INTENT:
EXPECTED_TRANSFER_TARGET:
EXPECTED_WHATSAPP_FOLLOWUP:
```

## Test Cases

- Happy path inbound call.
- User interrupts the agent.
- User asks for human transfer.
- Low-confidence speech.
- Silence timeout.
- Call ends before workflow completion.
- Retell webhook retry.
- Vapi webhook retry.

## Output

Each test must produce call ID, transcript status, recording status, webhook status, CRM timeline row, and next action.
