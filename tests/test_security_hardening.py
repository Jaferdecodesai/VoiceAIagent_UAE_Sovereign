import json
from pathlib import Path

from aqionvox_security.webhooks import (
    WebhookVerificationError,
    sign_webhook_body,
    validate_webhook_payload,
    verify_webhook_request,
)
from aqionvox_security.whatsapp import can_send_whatsapp


ROOT = Path(__file__).resolve().parents[1]


def assert_raises_message(exc_type, message, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type as exc:
        assert message in str(exc)
        return
    raise AssertionError(f"Expected {exc_type.__name__} containing {message!r}")


def test_hmac_webhook_verification_accepts_valid_retell_payload():
    payload = {"call_id": "call_123", "event": "call_completed", "idempotency_key": "retell-call-123"}
    raw_body = json.dumps(payload, separators=(",", ":")).encode()
    timestamp = "1800000000"
    secret = "test-secret"
    signature = sign_webhook_body(raw_body, secret, timestamp=timestamp)

    verified = verify_webhook_request(
        "retell",
        raw_body,
        {"x-retell-signature": signature, "x-retell-timestamp": timestamp},
        secret,
        now=1800000000,
    )

    assert verified.provider == "retell"
    assert verified.idempotency_key == "retell-call-123"
    assert verified.event_type == "call_completed"


def test_hmac_webhook_verification_rejects_bad_signature():
    raw_body = b'{"call_id":"call_123","event":"call_completed","idempotency_key":"retell-call-123"}'

    assert_raises_message(
        WebhookVerificationError,
        "signature mismatch",
        verify_webhook_request,
        "retell",
        raw_body,
        {"x-retell-signature": "sha256=bad", "x-retell-timestamp": "1800000000"},
        "test-secret",
        now=1800000000,
    )


def test_hmac_webhook_verification_rejects_replay_window():
    raw_body = b'{"call_id":"call_123","event":"call_completed","idempotency_key":"retell-call-123"}'
    signature = sign_webhook_body(raw_body, "test-secret", timestamp="1800000000")

    assert_raises_message(
        WebhookVerificationError,
        "replay window",
        verify_webhook_request,
        "retell",
        raw_body,
        {"x-retell-signature": signature, "x-retell-timestamp": "1800000000"},
        "test-secret",
        now=1800001000,
    )


def test_shared_secret_webhook_verification_accepts_n8n_payload():
    raw_body = b'{"workflow_name":"missed_call","event":"started","idempotency_key":"n8n-event-123"}'

    verified = verify_webhook_request(
        "n8n",
        raw_body,
        {"x-aqionvox-webhook-secret": "n8n-secret"},
        "n8n-secret",
    )

    assert verified.provider == "n8n"
    assert verified.idempotency_key == "n8n-event-123"


def test_existing_vapi_sample_matches_schema():
    payload = json.loads((ROOT / "api" / "webhooks" / "vapi-call-complete.sample.json").read_text())
    validate_webhook_payload("vapi", payload)


def test_existing_whatsapp_sample_matches_schema():
    payload = json.loads((ROOT / "api" / "webhooks" / "whatsapp-delivery.sample.json").read_text())
    validate_webhook_payload("whatsapp", payload)


def test_schema_validation_rejects_missing_idempotency_key():
    assert_raises_message(
        WebhookVerificationError,
        "idempotency_key",
        validate_webhook_payload,
        "whatsapp",
        {"message_id": "wamid.1", "status": "delivered"},
    )


def test_whatsapp_gate_requires_opt_in_and_approved_template():
    contact = {
        "phone_e164": "+971500000000",
        "whatsapp_opt_in": True,
        "whatsapp_opt_in_source": "call_consent",
    }
    template = {"provider": "unifonic", "template_name": "missed_call_followup", "status": "approved"}

    assert can_send_whatsapp(contact, template).allowed is True


def test_whatsapp_gate_blocks_missing_opt_in():
    contact = {"phone_e164": "+971500000000", "whatsapp_opt_in": False}
    template = {"provider": "unifonic", "template_name": "missed_call_followup", "status": "approved"}

    result = can_send_whatsapp(contact, template)

    assert result.allowed is False
    assert result.reason == "contact_missing_whatsapp_opt_in"


def test_supabase_hardening_migration_adds_rls_policies_and_whatsapp_gate():
    sql = (ROOT / "supabase" / "migrations" / "002_security_hardening.sql").read_text()

    assert "create policy contacts_tenant_select" in sql
    assert "current_tenant_id()" in sql
    assert "whatsapp_template_registry" in sql
    assert "can_send_whatsapp_message" in sql
    assert "for update" not in sql.lower()


def test_s3_policy_enforces_kms_and_removes_runtime_delete():
    policy = json.loads((ROOT / "infrastructure" / "aws" / "recordings-bucket-policy.json").read_text())
    policy_text = json.dumps(policy)

    assert "s3:DeleteObject" not in policy_text
    assert "s3:x-amz-server-side-encryption" in policy_text
    assert "${AWS_KMS_KEY_ARN}" in policy_text
    assert "recordings/${TENANT_ID}/*" in policy_text

    deny_statements = {
        statement["Sid"]: statement
        for statement in policy["Statement"]
        if statement["Effect"] == "Deny"
    }
    assert "DenyInsecureTransport" in deny_statements
    assert "DenyUploadsWithoutKmsEncryption" in deny_statements
    assert "DenyUploadsUsingWrongEncryption" in deny_statements
    assert "DenyUploadsWithoutApprovedKmsKey" in deny_statements


def test_s3_runtime_role_policy_is_tenant_and_region_scoped():
    policy = json.loads(
        (ROOT / "infrastructure" / "aws" / "recordings-runtime-role-policy.json").read_text()
    )
    policy_text = json.dumps(policy)

    assert "s3:DeleteObject" not in policy_text
    assert "s3:ListBucket" in policy_text
    assert "recordings/${TENANT_ID}/*" in policy_text
    assert "transcripts/${TENANT_ID}/*" in policy_text
    assert policy_text.count("${AWS_KMS_KEY_ARN}") == 1
    assert "s3.${AWS_REGION}.amazonaws.com" in policy_text
    assert "kms:ViaService" in policy_text
    assert "kms:EncryptionContext:aws:s3:arn" in policy_text
