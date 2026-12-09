from cost_guard.evaluator import redact_pii

def test_redact_email_and_ssn():
    out = redact_pii("Contact alice@example.com or 123-45-6789")
    assert "[EMAIL_REDACTED]" in out
    assert "[SSN_REDACTED]" in out
