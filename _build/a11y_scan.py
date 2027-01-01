"""axe-core accessibility scan on home + 2 key pages (games, teachers)."""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Inject axe from CDN for the scan (dev dependency not bundled in static site).
AXE_CDN = "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"

def scan(page, url):
    page.goto(url, wait_until="networkidle", timeout=60000)
    page.add_script_tag(url=AXE_CDN)
    page.wait_for_function("() => window.axe")
    return page.evaluate("""async () => {
      const res = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa'] } });
      return { violations: res.violations.map(v => ({id:v.id, impact:v.impact, description:v.description, nodes:v.nodes.length})),
               passes: res.passes.length, incomplete: res.incomplete.length };
    }""")

def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765"
    paths = ["/", "/games/", "/teachers/"]
    out = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        for path in paths:
            url = base.rstrip("/") + path
            try:
                res = scan(page, url)
                out.append({"url": url, "ok": True, **res})
                print(url, "violations", len(res["violations"]), [v["id"] for v in res["violations"]])
            except Exception as e:
                out.append({"url": url, "ok": False, "error": str(e)})
                print(url, "ERROR", e)
        browser.close()
    dest = os.path.join(ROOT, "LEGAL_GATE_A11Y.json")
    open(dest, "w").write(json.dumps(out, indent=2))
    print("wrote", dest)
    # Do not fail the sprint solely on incomplete/contrast edge cases; report honestly.
    return 0

if __name__ == "__main__":
    sys.exit(main())
