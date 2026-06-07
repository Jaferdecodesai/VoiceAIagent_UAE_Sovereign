from __future__ import annotations

from dataclasses import dataclass
import hashlib
import hmac
import json
import time
from typing import Any, Mapping


class WebhookVerificationError(ValueError):
    """Raised when a provider webhook fails authentication or schema checks."""


@dataclass(frozen=True)
class VerifiedWebhook:
    provider: str
    payload: dict[str, Any]
    idempotency_key: str
    event_type: str


PROVIDER_REQUIRED_FIELDS: dict[str, tuple[str, ...]] = {
    "retell": ("call_id", "event", "idempotency_key"),
    "vapi": ("message.call.id", "message.type", "idempotency_key"),
    "whatsapp": ("provider_message_id", "status", "idempotency_key"),
    "n8n": ("workflow_name", "event", "idempotency_key"),
}

SIGNATURE_HEADERS: dict[str, tuple[str, ...]] = {
    "retell": ("x-retell-signature", "x-aqionvox-signature"),
    "vapi": ("x-vapi-signature", "x-aqionvox-signature"),
    "whatsapp": ("x-hub-signature-256", "x-whatsapp-signature", "x-aqionvox-signature"),
    "n8n": ("x-n8n-signature", "x-aqionvox-signature"),
}

TIMESTAMP_HEADERS = (
    "x-aqionvox-timestamp",
    "x-retell-timestamp",
    "x-vapi-timestamp",
    "x-webhook-timestamp",
)

SECRET_HEADERS = ("x-aqionvox-webhook-secret", "x-webhook-secret")


def verify_webhook_request(
    provider: str,
    raw_body: bytes,
    headers: Mapping[str, str],
    secret: str,
    *,
    now: int | None = None,
    replay_window_seconds: int = 300,
) -> VerifiedWebhook:
    """Verify a provider webhook using HMAC signature or explicit shared secret.

    The function is framework-neutral. Pass the exact raw request body, lower or
    mixed case headers, and the provider-specific webhook secret from server-side
    env vars. It never logs or returns the secret.
    """

    provider_key = provider.lower().strip()
    if provider_key not in PROVIDER_REQUIRED_FIELDS:
        raise WebhookVerificationError(f"Unsupported webhook provider: {provider}")
    if not secret:
        raise WebhookVerificationError("Webhook secret is required")

    normalized_headers = {key.lower(): value for key, value in headers.items()}
    signature = _first_header(normalized_headers, SIGNATURE_HEADERS[provider_key])
    shared_secret = _first_header(normalized_headers, SECRET_HEADERS)

    if signature:
        timestamp = _first_header(normalized_headers, TIMESTAMP_HEADERS)
        _verify_replay_window(timestamp, now=now, replay_window_seconds=replay_window_seconds)
        _verify_hmac_signature(raw_body, signature, secret, timestamp=timestamp)
    elif shared_secret:
        if not hmac.compare_digest(shared_secret, secret):
            raise WebhookVerificationError("Webhook shared secret mismatch")
    else:
        raise WebhookVerificationError("Missing webhook signature or shared secret header")

    try:
        payload = json.loads(raw_body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise WebhookVerificationError("Webhook body must be valid UTF-8 JSON") from exc

    validate_webhook_payload(provider_key, payload)
    return VerifiedWebhook(
        provider=provider_key,
        payload=payload,
        idempotency_key=str(payload["idempotency_key"]),
        event_type=_event_type(provider_key, payload),
    )


def validate_webhook_payload(provider: str, payload: Mapping[str, Any]) -> None:
    provider_key = provider.lower().strip()
    required = PROVIDER_REQUIRED_FIELDS.get(provider_key)
    if required is None:
        raise WebhookVerificationError(f"Unsupported webhook provider: {provider}")
    missing = [field for field in required if _nested_value(payload, field) in (None, "")]
    if missing:
        raise WebhookVerificationError(f"Webhook payload missing required fields: {', '.join(missing)}")
    if len(str(payload["idempotency_key"])) < 8:
        raise WebhookVerificationError("Webhook idempotency_key must be at least 8 characters")


def sign_webhook_body(raw_body: bytes, secret: str, *, timestamp: str | None = None) -> str:
    message = raw_body if timestamp is None else timestamp.encode("utf-8") + b"." + raw_body
    digest = hmac.new(secret.encode("utf-8"), message, hashlib.sha256).hexdigest()
    return f"sha256={digest}"


def _first_header(headers: Mapping[str, str], names: tuple[str, ...]) -> str | None:
    for name in names:
        value = headers.get(name)
        if value:
            return value
    return None


def _verify_hmac_signature(raw_body: bytes, signature: str, secret: str, *, timestamp: str | None) -> None:
    expected = sign_webhook_body(raw_body, secret, timestamp=timestamp)
    normalized_signature = signature if signature.startswith("sha256=") else f"sha256={signature}"
    if not hmac.compare_digest(normalized_signature, expected):
        raise WebhookVerificationError("Webhook signature mismatch")


def _verify_replay_window(timestamp: str | None, *, now: int | None, replay_window_seconds: int) -> None:
    if timestamp is None:
        raise WebhookVerificationError("Timestamp header is required for signed webhooks")
    try:
        timestamp_int = int(timestamp)
    except ValueError as exc:
        raise WebhookVerificationError("Timestamp header must be a Unix timestamp") from exc
    current = int(time.time()) if now is None else now
    if abs(current - timestamp_int) > replay_window_seconds:
        raise WebhookVerificationError("Webhook timestamp is outside replay window")


def _nested_value(payload: Mapping[str, Any], path: str) -> Any:
    current: Any = payload
    for part in path.split("."):
        if not isinstance(current, Mapping):
            return None
        current = current.get(part)
    return current


def _event_type(provider: str, payload: Mapping[str, Any]) -> str:
    if provider == "vapi":
        return str(_nested_value(payload, "message.type"))
    return str(payload.get("event") or payload.get("status"))
