# Cal.com Integration

Owner agent: Workflow Automation Agent.

## Use Case

Enable optional booking workflows for clinics, real estate, wellness, and consulting only.

## Required Founder Fields

```text
CALCOM_API_KEY:
CALCOM_EVENT_TYPE_ID:
CALENDAR_OWNER_EMAIL:
BOOKING_TIMEZONE:
BOOKING_BUFFER_MINUTES:
RESCHEDULE_POLICY:
```

## Flow

AI detects booking intent -> checks availability -> books slot -> creates CRM event -> sends WhatsApp confirmation.

## Exclusions

Do not prioritize Cal.com for support desks, banking, e-commerce, or logistics in the MVP.
