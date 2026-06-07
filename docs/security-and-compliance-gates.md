# Security and Compliance Gates

The MVP handles call recordings, transcripts, phone numbers, WhatsApp messages, lead state, and workflow actions. Security review is mandatory before a pilot launch.

## Required Checks

- Webhooks verify signatures or shared secrets.
- Supabase service role key is never exposed to clients.
- Supabase RLS is enabled before production traffic.
- AWS S3 recordings are encrypted and private.
- Signed recording URLs expire.
- n8n webhook secrets are required.
- WhatsApp opt-in and template approval are documented.
- Vendor callbacks are allowlisted where supported.
- Critical/high findings are fixed before go-live.

## Launch Blocking Findings

- Public recording bucket.
- Client-side service role key.
- Missing webhook auth on provider callbacks.
- Long-lived public recording URLs.
- WhatsApp messages without opt-in or approved templates.
- No incident path for failed call/webhook/message flows.
