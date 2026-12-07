"""Tests that run without a Twilio or Anthropic account.

They sign requests the way Twilio does and replace the outbound calls with
fakes, so they check the logic but not a real phone call.
Run:  pytest
"""

from __future__ import annotations

import csv

import pytest
from twilio.request_validator import RequestValidator

TOKEN = "test-auth-token"
BASE = "https://example.test"
TWILIO_NUMBER = "+15550001111"
CALLER = "+15552223333"


@pytest.fixture()
def ctx(tmp_path, monkeypatch):
    monkeypatch.setenv("TWILIO_ACCOUNT_SID", "ACtest")
    monkeypatch.setenv("TWILIO_AUTH_TOKEN", TOKEN)
    monkeypatch.setenv("PUBLIC_BASE_URL", BASE)
    monkeypatch.setenv("FORWARD_TO", "+15554445555")
    monkeypatch.setenv("OWNER_PHONE", "+15556667777")
    monkeypatch.setenv("TEXT_BACK_MESSAGE", "Sorry we missed you. How can we help?")
    monkeypatch.setenv("BUSINESS_DETAILS", "Test Plumbing. Open weekdays 8 to 5.")

    import app as module

    leads = tmp_path / "leads.csv"
    monkeypatch.setattr(module, "LEADS_FILE", leads)

    sent: list[dict] = []

    class FakeMessages:
        def create(self, **kwargs):
            sent.append(kwargs)

    class FakeTwilio:
        messages = FakeMessages()

    monkeypatch.setattr(module, "twilio_client", lambda: FakeTwilio())
    monkeypatch.setattr(
        module,
        "draft_note",
        lambda message: module.ReplyNote(
            summary="Wants a leak fixed", urgency="today", suggested_reply="We can help. What is the address?"
        ),
    )
    return module.app.test_client(), sent, leads, module


def post(client, path, params, signed=True):
    signature = RequestValidator(TOKEN).compute_signature(BASE + path, params) if signed else "wrong"
    return client.post(path, data=params, headers={"X-Twilio-Signature": signature})


def rows(leads):
    with leads.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_unsigned_request_is_rejected(ctx):
    client, sent, _, _ = ctx
    assert post(client, "/voice", {"From": CALLER, "To": TWILIO_NUMBER}, signed=False).status_code == 403
    assert sent == []


def test_voice_forwards_the_call(ctx):
    client, _, _, _ = ctx
    body = post(client, "/voice", {"From": CALLER, "To": TWILIO_NUMBER}).get_data(as_text=True)
    assert "<Dial" in body and "+15554445555" in body and 'action="/dial-status"' in body


def test_missed_call_sends_one_text_and_logs(ctx):
    client, sent, leads, _ = ctx
    params = {"From": CALLER, "To": TWILIO_NUMBER, "DialCallStatus": "no-answer"}
    body = post(client, "/dial-status", params).get_data(as_text=True)
    assert "<Say>" in body
    assert sent == [{"to": CALLER, "from_": TWILIO_NUMBER, "body": "Sorry we missed you. How can we help?"}]
    assert [r["event"] for r in rows(leads)] == ["missed_call", "text_back_sent"]

    # A second missed call from the same number within a day is logged but not texted again.
    post(client, "/dial-status", params)
    assert len(sent) == 1
    assert [r["event"] for r in rows(leads)].count("missed_call") == 2


def test_answered_call_sends_nothing(ctx):
    client, sent, leads, _ = ctx
    post(client, "/dial-status", {"From": CALLER, "To": TWILIO_NUMBER, "DialCallStatus": "completed"})
    assert sent == [] and not leads.exists()


def test_reply_alerts_owner_and_never_texts_the_customer(ctx):
    client, sent, leads, _ = ctx
    params = {"From": CALLER, "To": TWILIO_NUMBER, "Body": "My kitchen sink is leaking"}
    body = post(client, "/sms", params).get_data(as_text=True)
    assert "<Message" not in body
    assert len(sent) == 1 and sent[0]["to"] == "+15556667777"
    assert "[TODAY]" in sent[0]["body"] and "Suggested reply:" in sent[0]["body"]
    assert rows(leads)[0]["urgency"] == "today"


def test_owner_still_alerted_when_ai_fails(ctx):
    client, sent, leads, module = ctx

    def boom(message):
        raise RuntimeError("no API key")

    module.draft_note = boom
    post(client, "/sms", {"From": CALLER, "To": TWILIO_NUMBER, "Body": "Call me back please"})
    assert len(sent) == 1 and "Call me back please" in sent[0]["body"]
    assert rows(leads)[0]["event"] == "reply_received"
