"""Consent / tracking network test for legal-gate (Playwright).

Runs against a local static build and optionally the live domain.
Records third-party ad/analytics requests, cookies, localStorage for:
  (1) first load, (2) after Reject if banner exists, (3) after withdraw,
  (4) after Accept, plus Sec-GPC: 1.
Animal-site branch target: zero nonessential tracking/ad requests.
Cloudflare Web Analytics beacon is treated as allowed cookieless measurement.
Real geo-IP cannot be simulated; locale/timezone stand in for US vs EEA-like.
"""
from __future__ import annotations

import json, os, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NONESSENTIAL = (
    "googletagmanager", "google-analytics", "google.com/analytics",
    "pagead2", "adsbygoogle", "doubleclick", "fundingchoices",
    "googlesyndication", "googleadservices", "gtag/js",
)
ALLOWED = ("cloudflareinsights.com", "static.cloudflareinsights.com")


def classify(url: str) -> str:
    u = url.lower()
    if any(a in u for a in ALLOWED):
        return "allowed_cf_beacon"
    if any(n in u for n in NONESSENTIAL):
        return "nonessential"
    return "other"


def run_context(browser, base: str, label: str, locale: str, tz: str, gpc: bool = False):
    headers = {"Sec-GPC": "1"} if gpc else {}
    ctx = browser.new_context(locale=locale, timezone_id=tz, extra_http_headers=headers)
    page = ctx.new_page()
    hits = []

    def on_req(req):
        kind = classify(req.url)
        if kind != "other":
            hits.append({"url": req.url, "kind": kind, "phase": current["phase"]})

    current = {"phase": "first_load"}
    page.on("request", on_req)
    page.goto(base, wait_until="networkidle", timeout=60000)
    time.sleep(1.0)
    cookies1 = ctx.cookies()
    ls1 = page.evaluate("() => Object.assign({}, localStorage)")

    banner = page.query_selector("#mtm-consent")
    phases = {"first_load": {"hits": [h for h in hits if h["phase"] == "first_load"],
                            "cookies": cookies1, "localStorage": ls1, "banner_present": bool(banner)}}

    if banner:
        current["phase"] = "after_reject"
        page.click("#mtm-consent .rej")
        time.sleep(1.0)
        phases["after_reject"] = {
            "hits": [h for h in hits if h["phase"] == "after_reject"],
            "cookies": ctx.cookies(),
            "localStorage": page.evaluate("() => Object.assign({}, localStorage)"),
        }
        # withdraw via cookie settings if present
        current["phase"] = "after_withdraw"
        link = page.query_selector("[data-consent-open]")
        if link:
            link.click()
            time.sleep(0.5)
            # decline again if banner returns
            b2 = page.query_selector("#mtm-consent .rej")
            if b2:
                b2.click()
                time.sleep(0.5)
        phases["after_withdraw"] = {
            "hits": [h for h in hits if h["phase"] == "after_withdraw"],
            "cookies": ctx.cookies(),
            "localStorage": page.evaluate("() => Object.assign({}, localStorage)"),
        }
        # accept path on fresh nav
        ctx.clear_cookies()
        page.evaluate("() => localStorage.clear()")
        current["phase"] = "after_accept"
        page.goto(base, wait_until="networkidle", timeout=60000)
        time.sleep(0.5)
        b3 = page.query_selector("#mtm-consent .acc")
        if b3:
            b3.click()
            time.sleep(1.5)
        phases["after_accept"] = {
            "hits": [h for h in hits if h["phase"] == "after_accept"],
            "cookies": ctx.cookies(),
            "localStorage": page.evaluate("() => Object.assign({}, localStorage)"),
        }
    else:
        phases["note"] = "No consent banner (expected under LEGAL_HOLD_GA4)."

    non = [h for h in hits if h["kind"] == "nonessential"]
    cf = [h for h in hits if h["kind"] == "allowed_cf_beacon"]
    ctx.close()
    return {
        "label": label, "base": base, "locale": locale, "timezone": tz, "gpc": gpc,
        "nonessential_count": len(non), "nonessential": non, "cf_beacon": cf,
        "phases": {k: ({"hits": v.get("hits"), "cookie_names": [c["name"] for c in v.get("cookies", [])],
                       "localStorage_keys": list(v.get("localStorage", {}).keys()),
                       **{kk: vv for kk, vv in v.items() if kk not in ("hits", "cookies", "localStorage")}}
                      if isinstance(v, dict) else v)
                   for k, v in phases.items()},
    }


def main():
    local = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
    live = "https://bigcatwise.com/"
    out = {"geo_ip_note": "Real geo-IP cannot be simulated; locale/timezone used as US vs EEA-like stand-in.",
           "target": "zero nonessential tracking/ad requests on branch; CF cookieless beacon allowed",
           "runs": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for base, name in [(local, "local_branch"), (live, "live_site")]:
            out["runs"].append(run_context(browser, base, name + "_US", "en-US", "America/New_York"))
            out["runs"].append(run_context(browser, base, name + "_EEA_like", "de-DE", "Europe/Berlin"))
            out["runs"].append(run_context(browser, base, name + "_US_GPC", "en-US", "America/New_York", gpc=True))
        browser.close()
    path = os.path.join(ROOT, "LEGAL_GATE_CONSENT_TEST.json")
    open(path, "w").write(json.dumps(out, indent=2))
    print("wrote", path)
    local_runs = [r for r in out["runs"] if r["label"].startswith("local_")]
    bad = [r for r in local_runs if r["nonessential_count"]]
    print("local nonessential failures:", len(bad))
    for r in out["runs"]:
        print(f"{r['label']}: nonessential={r['nonessential_count']} cf_beacon={len(r['cf_beacon'])}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
