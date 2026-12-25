"""Unlisted appointment form: privacy, package rules, delivery."""
import base64
import os
import sys
import tempfile
import types

import pytest

os.environ.setdefault("DATABASE_PATH", os.path.join(tempfile.mkdtemp(), "t.db"))
os.environ.pop("RESEND_API_KEY", None)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app as appmod  # noqa: E402
import appointment  # noqa: E402

GOOD = {
    "service": "full-detail", "name": "Jane Doe", "phone": "(440) 555-0123",
    "email": "jane@example.com", "date": "2027-01-05", "vehicle": "2021 CR-V", "size": "SUV/Crossover",
    "place": "My home or work", "address": "1 Main St", "hazards": "None of these",
    "agree": "yes", "signature": "Jane Doe",
}
JPEG = "data:image/jpeg;base64," + base64.b64encode(b"\xff\xd8\xff" + b"0" * 600_000).decode()


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(appmod, "SHEETS_WEBHOOK_URL", "")
    return appmod.app.test_client()


@pytest.fixture
def sent(monkeypatch):
    out = {}
    fake = types.SimpleNamespace(api_key=None, Emails=types.SimpleNamespace(send=out.update))
    monkeypatch.setitem(sys.modules, "resend", fake)
    monkeypatch.setattr(appmod, "RESEND_API_KEY", "re_test")
    return out


def test_page_is_unlisted_and_untracked(client):
    res = client.get("/appointment")
    html = res.data.decode()
    assert res.status_code == 200 and "noindex" in res.headers["X-Robots-Tag"]
    assert "googletagmanager" not in html
    for url in ("/sitemap.xml", "/robots.txt", "/llms.txt", "/", "/services", "/contact"):
        assert "/appointment" not in client.get(url).data.decode(), url
    assert "googletagmanager" in client.get("/").data.decode()


def test_photos_and_terms_reach_the_email(client, sent):
    data = dict(GOOD, photos=[JPEG] * 5, notes="<script>x</script>", addons=["clay", "wheel3"])
    res = client.post("/api/appointment", data=data)
    assert res.status_code == 200, res.data
    assert len(sent["attachments"]) == 5
    assert "<script>" not in sent["html"] and "reserve the right" in sent["html"]
    assert "Clay &amp; Iron Decontamination ($70)" in sent["html"]
    assert "Wheel Face" not in sent["html"]  # not offered with a Full Detail


def test_hazard_is_flagged(client, sent):
    client.post("/api/appointment", data=dict(GOOD, hazards=["Mold", "None of these"]))
    assert sent["subject"].startswith("HAZARD") and "Hazard reported: Mold<" in sent["html"]


@pytest.mark.parametrize("field", ["service", "name", "phone", "date", "vehicle", "size", "place",
                                   "address", "hazards", "agree", "signature"])
def test_required_fields(client, field):
    data = {k: v for k, v in GOOD.items() if k != field}
    res = client.post("/api/appointment", data=data)
    assert res.status_code == 400 and field in res.get_json()["errors"]


def test_shop_jobs_need_no_address(client, sent):
    data = {k: v for k, v in GOOD.items() if k not in ("place", "address")}
    assert client.post("/api/appointment", data=dict(data, service="undercoating")).status_code == 200


def test_nothing_delivered_is_an_error(client):
    assert client.post("/api/appointment", data=GOOD).status_code == 503


@pytest.mark.parametrize("reply,ok", [(b"ok:Appointments", True), (b"ok", False)])
def test_sheet_needs_the_updated_script(monkeypatch, client, reply, ok):
    import io
    monkeypatch.setattr(appmod, "SHEETS_WEBHOOK_URL", "https://example.invalid/hook")
    seen = []
    monkeypatch.setattr(appmod._urlreq, "urlopen", lambda r, timeout: seen.append(r.data) or io.BytesIO(reply))
    res = client.post("/api/appointment", data=dict(GOOD, notes="=HYPERLINK(1)"))
    assert (res.status_code == 200) is ok
    assert b"'=HYPERLINK" in seen[0]


def test_every_addon_has_a_price():
    for svc in appointment.SERVICES.values():
        for key in svc["addons"]:
            assert "$" in appmod.appointment_addon_price(key)
