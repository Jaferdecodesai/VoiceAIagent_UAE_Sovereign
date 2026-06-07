# WhatsApp Template Pack

Default provider order: Unifonic, 360dialog, Meta Direct later.

## Templates

| Template | Trigger | Draft copy |
|---|---|---|
| `missed_call_followup` | Missed or abandoned call | Hello {{1}}, we noticed your call did not complete. Would you like us to help you here on WhatsApp? |
| `booking_confirmation` | Booking created | Hello {{1}}, your appointment is confirmed for {{2}}. Reply RESCHEDULE if you need another time. |
| `booking_reminder` | Reminder window | Reminder: your appointment is scheduled for {{1}}. Reply 1 to confirm or 2 to reschedule. |
| `reschedule_prompt` | Reschedule requested | No problem. Please choose one of these available slots: {{1}}. |
| `escalation_received` | Human escalation | Thanks {{1}}. A team member has been notified and will follow up shortly. |
| `lead_nurture` | Qualified lead follow-up | Hello {{1}}, based on your call, here is the next step: {{2}}. |

## Approval Notes

- Keep template language transactional and specific.
- Track provider approval status in CRM or the task handoff.
- Confirm opt-in before every outbound message, not only nurture messages.
- Store template approval in `whatsapp_template_registry`.
- Store contact consent in `contacts.whatsapp_opt_in`, `contacts.whatsapp_opt_in_source`, and `contacts.whatsapp_opt_in_at`.
- Call `aqionvox_security.can_send_whatsapp(contact, template)` before n8n/YepCode/provider send steps.
