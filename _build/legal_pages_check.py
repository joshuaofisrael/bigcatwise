"""Inventory / consistency check for legal pages on the local branch build."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = [
    "terms.html", "privacy.html", "disclaimer.html", "copyright.html",
    "corrections.html", "contact.html", "about.html",
]

def main():
    bad = 0
    for rel in PAGES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            print("MISSING", rel); bad += 1; continue
        s = open(path, encoding="utf-8").read()
        if 'rel="canonical"' not in s and rel != "404.html":
            print("NO CANON", rel); bad += 1
        if "Joshua Israel Ventures LLC" not in s and rel in ("terms.html", "privacy.html", "disclaimer.html", "copyright.html"):
            print("NO LLC", rel); bad += 1
        print("OK", rel, "bytes", len(s))
    # privacy hold consistency
    priv = open(os.path.join(ROOT, "privacy.html"), encoding="utf-8").read()
    for needle in ["Google Analytics 4 is <b>disabled</b>", "Advertising", "Children and audience signals",
                   "Cloudflare Web Analytics", "contact form is currently disabled"]:
        if needle not in priv:
            print("PRIVACY MISSING TEXT:", needle); bad += 1
    contact = open(os.path.join(ROOT, "contact.html"), encoding="utf-8").read()
    if "<form" in contact.lower():
        print("CONTACT STILL HAS FORM"); bad += 1
    else:
        print("OK contact form held")
    # no GA head on index
    idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    if "googletagmanager" in idx or "function gtag" in idx:
        print("INDEX STILL HAS GA"); bad += 1
    else:
        print("OK index has no GA head")
    if "cloudflareinsights.com" not in idx:
        print("INDEX MISSING CF BEACON"); bad += 1
    else:
        print("OK index keeps CF beacon")
    print("legal_pages_check problems:", bad)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
