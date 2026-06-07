# BYOC PBX Onboarding

Owner agents: Retell/Vapi Voice Agent and Pilot Launch Agent.

## Use Case

Let UAE customers keep their existing DID, PBX, SIP trunk, and telecom relationship while AqionVox provides the AI routing endpoint.

## Required Founder / Customer Fields

```text
CUSTOMER_NAME:
CUSTOMER_TELEPHONY_OWNER:
PBX_SYSTEM:
DID_NUMBERS:
SIP_TRUNK_PROVIDER:
CURRENT_IVR_FLOW:
FORWARDING_WINDOW:
ESCALATION_NUMBER:
TEST_CALLER_NUMBERS:
CUTOVER_APPROVAL_CONTACT:
```

## Supported Systems

- 3CX
- Cisco CUCM
- Avaya
- FreeSWITCH
- Asterisk
- Genesys
- Microsoft Teams

## Routing Flow

Customer PBX -> SIP forward or IVR route -> Retell SIP endpoint -> AI agent -> transfer or workflow action.

## Validation

- Inbound call reaches AI agent.
- Caller ID is preserved where supported.
- Transfer to human works.
- Webhook is delivered.
- Recording reference is created.
