# Cost Baseline

Owner agent: Vantage Cost Agent.

## Use Case

Track weekly burn for AWS, Vercel, Supabase, Deepgram, ElevenLabs, Retell, Vapi, WhatsApp provider, and Jais/Core42.

## Required Founder Fields

```text
VANTAGE_API_TOKEN:
MONTHLY_BUDGET_AED:
WEEKLY_ALERT_THRESHOLD_AED:
PILOT_CUSTOMER_COUNT:
EXPECTED_CALLS_PER_WEEK:
EXPECTED_WHATSAPP_MESSAGES_PER_WEEK:
```

## Initial Alert Rules

- Alert at 50 percent monthly budget.
- Alert at 80 percent monthly budget.
- Alert on 30 percent week-over-week increase.
- Tag pilot customer costs where vendor supports tagging.
