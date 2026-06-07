# Pilot Launch Checklist

## Technical Trace

- Inbound call reaches Retell production agent.
- Deepgram transcript is captured.
- Jais response follows the vertical prompt.
- ElevenLabs voice output is natural enough for founder approval.
- Recording reference lands in AWS UAE S3.
- CRM timeline shows call, transcript, summary, recording ref, lead state, and next action.
- n8n workflow triggers from CRM event.
- WhatsApp follow-up is sent and delivery status syncs back.
- Optional Cal.com booking updates CRM and WhatsApp.

## Readiness Gates

- Security pass.
- Observability pass.
- Cost alert pass.
- Arabic tone approval.
- Founder go-live approval.

## Demo Fallback

- Keep one pre-seeded demo tenant.
- Keep one known-good recording/transcript pair.
- Keep WhatsApp sandbox fallback if sender approval is delayed.
