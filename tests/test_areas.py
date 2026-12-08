"""Service-area pages, AI-facing files and the area data behind them."""
import json
import os
import re
import tempfile

import pytest

os.environ.setdefault("DATABASE_PATH", os.path.join(tempfile.mkdtemp(), "t.db"))
os.environ.pop("RESEND_API_KEY", None)

import app as appmod  # noqa: E402
import areas  # noqa: E402


@pytest.fixture
def client():
    appmod.app.config["TESTING"] = True
    return appmod.app.test_client()


def _ld_blocks(html):
    return [json.loads(b) for b in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]


def test_every_town_has_a_known_zip_and_unique_slug():
    slugs = [t["slug"] for t in areas.TOWNS]
    assert len(slugs) == len(set(slugs))
    for t in areas.TOWNS:
        assert areas.miles(t) is not None, t["slug"]
        assert areas.tier(t) in ("standard", "extended"), t["slug"]
        if not t.get("static"):
            assert len(t["blurb"]) > 80, t["slug"]


def test_town_blurbs_are_unique():
    blurbs = [t["blurb"] for t in areas.page_towns()]
    assert len(blurbs) == len(set(blurbs))


@pytest.mark.parametrize("town", [t["slug"] for t in areas.page_towns()])
def test_town_page_renders_with_valid_schema(client, town):
    res = client.get(f"/{town}")
    assert res.status_code == 200
    html = res.data.decode()
    name = areas.TOWN_BY_SLUG[town]["name"].split(" (")[0]
    assert f"Car Detailing in {name}, Ohio" in html
    types = {b["@type"] for b in _ld_blocks(html)}
    assert {"Service", "FAQPage", "BreadcrumbList"} <= types


def test_extended_town_states_minimum_and_fee(client):
    html = client.get("/solon").data.decode()
    assert "Full Detail minimum" in html and "$15–$25" in html


def test_standard_town_has_no_travel_fee(client):
    assert "No travel fee" in client.get("/chardon").data.decode()


def test_town_prices_follow_price_table(client):
    html = client.get("/mentor").data.decode()
    assert appmod._money(appmod.BASE_PRICES["Full Detail"]["Sedan"]) in html


@pytest.mark.parametrize("url", ["/service-area", "/lake-county", "/geauga-county",
                                 "/east-cuyahoga-county"])
def test_hub_pages_link_every_town(client, url):
    html = client.get(url).data.decode()
    county = next((k for k, c in areas.COUNTIES.items() if f"/{c['slug']}" == url), None)
    towns = areas.towns_in(county) if county else areas.TOWNS
    for t in towns:
        assert f'href="/{t["slug"]}"' in html, (url, t["slug"])
    for b in _ld_blocks(html):
        assert b["@type"]


def test_sitemap_lists_town_and_hub_pages(client):
    sm = client.get("/sitemap.xml").data.decode()
    for path in ["/service-area", "/lake-county", "/chardon", "/mentor", "/solon"]:
        assert f"{appmod.SITE_URL}{path}</loc>" in sm


def test_llms_txt_has_prices_and_every_town(client):
    res = client.get("/llms.txt")
    assert res.status_code == 200
    body = res.data.decode()
    assert body.startswith("# Tony's Detailing")
    assert appmod._money(appmod.BASE_PRICES["Interior Detail"]["Sedan"]) in body
    for t in areas.TOWNS:
        assert f"/{t['slug']}" in body


def test_robots_welcomes_ai_crawlers_on_production(client):
    body = client.get("/robots.txt", headers={"Host": appmod.CANONICAL_HOST}).data.decode()
    for bot in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended"):
        assert f"User-agent: {bot}\nAllow: /" in body


def test_homepage_schema_lists_towns_and_offers(client):
    biz = next(b for b in _ld_blocks(client.get("/").data.decode())
               if b.get("@id", "").endswith("#business"))
    names = {a["name"] for a in biz["areaServed"]}
    assert "Mentor, OH" in names and "Chardon, OH" in names
    assert biz["hasOfferCatalog"]["itemListElement"]


def test_no_page_claims_cash_only(client):
    for url in ["/faq", "/contact", "/"]:
        assert "cash only" not in client.get(url).data.decode().lower()


def test_review_short_link_opens_google_write_review(client):
    res = client.get("/review")
    assert res.status_code == 302
    assert res.headers["Location"].startswith("https://search.google.com/local/writereview?placeid=")


@pytest.mark.parametrize("url", ["/faq", "/guides"] + [f"/guides/{g['slug']}" for g in __import__("knowledge").GUIDES])
def test_faq_and_guides_render_without_unfilled_prices(client, url):
    html = client.get(url).data.decode()
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    assert not re.search(r"\{[a-z_0-9]+\}", body), url
    for b in _ld_blocks(html):
        assert b["@type"]


def test_faq_page_has_many_questions(client):
    faq = next(b for b in _ld_blocks(client.get("/faq").data.decode()) if b["@type"] == "FAQPage")
    assert len(faq["mainEntity"]) >= 30


def test_old_faq_html_redirects(client):
    res = client.get("/faq.html")
    assert res.status_code == 301 and res.headers["Location"].endswith("/faq")


def test_prices_updated_date_is_published(client):
    sm = client.get("/sitemap.xml").data.decode()
    assert f"<lastmod>{appmod.PRICES_UPDATED}</lastmod>" in sm
    assert appmod.PRICES_UPDATED_LABEL in client.get("/services").data.decode()
    assert appmod.PRICES_UPDATED in client.get("/llms.txt").data.decode()
