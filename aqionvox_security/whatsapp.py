from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class WhatsAppGateResult:
    allowed: bool
    reason: str


def can_send_whatsapp(contact: Mapping[str, Any], template: Mapping[str, Any]) -> WhatsAppGateResult:
    """Return whether an outbound WhatsApp automation is allowed to send.

    This gate should run before n8n, YepCode, or provider-specific send calls.
    It intentionally checks explicit CRM state, not provider assumptions.
    """

    if not contact.get("whatsapp_opt_in"):
        return WhatsAppGateResult(False, "contact_missing_whatsapp_opt_in")
    if not contact.get("phone_e164"):
        return WhatsAppGateResult(False, "contact_missing_phone_e164")
    if not contact.get("whatsapp_opt_in_source"):
        return WhatsAppGateResult(False, "contact_missing_opt_in_source")
    if template.get("status") != "approved":
        return WhatsAppGateResult(False, "template_not_approved")
    if not template.get("template_name"):
        return WhatsAppGateResult(False, "template_missing_name")
    if template.get("provider") not in {"unifonic", "360dialog", "meta", "twilio"}:
        return WhatsAppGateResult(False, "unsupported_whatsapp_provider")
    return WhatsAppGateResult(True, "allowed")
