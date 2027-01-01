# Legal gate report — bigcatwise.com

Sprint branch: `legal-gate-2027-01`  
Operator: Joshua Israel Ventures LLC (Florida LLC)  
Date checked: 2027-01-01  
Scope: P0 privacy/COPPA caution for an animal site that promotes games and classroom materials; animal photo licences; AI illustration labels.  
This report documents evidence and remediations. It is **not** a legal conclusion, compliance certification, or claim of zero risk.

## Overlapping open PRs (at sprint start)

| PR | Title | Branch | Overlap note |
| --- | --- | --- | --- |
| [#22](https://github.com/joshuaofisrael/bigcatwise/pull/22) | Load GA4 with Consent Mode v2 so visits are counted before Accept | `cursor/ga4-consent-mode-25e1` | Conflicts with this gate: animal-site hold disables GA4 entirely |
| [#21](https://github.com/joshuaofisrael/bigcatwise/pull/21) | Add editorial policy, long guides, and fuller About and Contact pages | `cursor/adsense-readiness-content-1a59` | Contact/AdSense readiness conflicts with form hold and ads disable |
| [#20](https://github.com/joshuaofisrael/bigcatwise/pull/20) | Keep one lion hub and stop repeating FAQ answers | `cursor/content-quality-fixes-2189` | Content only; low overlap with privacy holds |

## Issue table

| domain | exact URL | observed issue | priority | current evidence (short quotes, file paths) | fix made | test results | unresolved requirement / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bigcatwise.com | https://bigcatwise.com/ (live) and branch pages sitewide | Nonessential GA4 present on live and pre-hold repo: Consent Mode defaults + `/consent.js` can load `G-HH5ZTBVW42` after Accept; US default granted for ad/analytics storage in head script | P0 | Live home HTML contains `G-HH5ZTBVW42`, `consent.js`, `gtag`; `_build/build.py` previously injected dual consent defaults; `consent.js` loaded gtag after Accept | `LEGAL_HOLD_GA4=True`: no gtag/consent head on rebuilt pages; `consent.js` stub documents IDs but loads nothing; prior script in `_legal_hold/consent.js` | Consent test on local branch: zero googletagmanager / google-analytics / pagead / doubleclick before or after any click; see Tests | Counsel / Joshua: whether GA4 may return after COPPA classification; do not merge PR #22 while hold stands |
| bigcatwise.com | sitewide | AdSense / personalized ads: policy and about text claimed AdSense while code was already detached; ads.txt empty; ID `ca-pub-5681559774142917` retained in builder | P0 | `privacy.html` / `about.html` / `disclaimer.html` pre-hold claimed AdSense; `ADSENSE_ID` in `_build/build.py`; ads.txt empty | `LEGAL_HOLD_ADSENSE=True`; privacy/about/terms/disclaimer updated to say ads disabled; ads.txt left empty; ID kept in config | Network: no adsbygoogle/pagead requests on local branch | Certified CMP unresolved if ads return for EEA/UK/CH — owner Joshua; specialist review |
| bigcatwise.com | https://bigcatwise.com/contact.html | Contact form collected name + email via FormSubmit — child-reachable PII collection while games/teachers promote kid/classroom use | P0 | Pre-hold `contact.html` FormSubmit action `formsubmit.co/4497ee41a1200e746e967998473d21da`; games title “Big Cat Games for Kids”; teachers K-12 | Form replaced with hold page; markup saved in `_legal_hold/contact-form.html`; `LEGAL_HOLD_CONTACT_FORM=True` | Local contact page has no `<form>` / no formsubmit; URL returns 200 hold content | Counsel: lawful re-enable path (age gate / teacher-only / etc.) — owner counsel + Joshua |
| bigcatwise.com | https://bigcatwise.com/privacy.html | Privacy text mismatched actual/held behavior (claimed AdSense + opt-in GA4 + active contact form; children section denied child-directed character without documenting audience signals) | P0 | Pre-hold privacy sections `#advertising`, `#google-analytics`, `#children` | Privacy rewritten for holds; `#children` documents games/teachers audience **signals as evidence, not a legal conclusion**; last updated 1 January 2027 | Legal-pages check: privacy/terms/disclaimer/copyright present and consistent with holds | Full COPPA classification — owner counsel |
| bigcatwise.com | https://bigcatwise.com/games/ , `/teachers/` | Child-directed / classroom audience signals (evidence only) | P0 | Games hub title “Big Cat Games for Kids”; VideoGame `typicalAgeRange: "7-"` in `_build/games.py`; teachers hub “K to 12”, grade 3 worksheet, NGSS lesson plans | Documented in privacy `#children` and this report; tracking/ads/form held sitewide rather than only on those paths | Manual review of games/teachers copy | Specialist COPPA review — owner counsel |
| bigcatwise.com | Cloudflare Web Analytics beacon sitewide | Essential vs nonessential: cookieless beacon kept | P0 | `static.cloudflareinsights.com/beacon.min.js` token `6b018b7e4d3e4a4cb75ba8fb4a680c46`; Cloudflare documents Web Analytics as cookieless | **Kept** on branch; privacy states it is the only intentional measurement script | Consent/network tests treat CF beacon as allowed essential/cookieless measurement; noted in Tests | Confirm product docs still cookieless at deploy time — owner Joshua |
| bigcatwise.com | Photo assets under `/img/*` (non-AI) | Animal photo licence proof | P0 | `_build/photos.py` PHOTOS_LIST: Wikimedia CC0 / CC BY-SA with page + licurl; `/credits/` table; figcaptions | `license-manifest.csv` rows for each 480/960 WebP; no destructive removal | Manifest generated; sample credits page links intact | Spot re-check of Commons file pages before restore of any new photo — owner Joshua |
| bigcatwise.com | AI illustrations `img/ai-*`, related-read thumbs | AI labels in context | P0 | Main figures already `AI-generated image.` figcaptions via `_build/aiphotos.py`; related-read AI thumbs lacked in-context ailabel | related_reads_html now adds ailabel + Image policy link for AI thumbs | Grep sample on lion.html related reads shows ailabel | Monitor any hand-edited orphans for missing labels — owner engineer |
| bigcatwise.com | Orphan blog HTML not in builder (7 posts) | Live/repo pages outside `build.py` PAGES still had GA consent head after rebuild of registered pages | P0 | Orphans listed in Tests; not registered in `_build/blog.py` | Head scripts stripped and cookie footer updated on those 7 files on this branch | No gtag/consent.js on those files after patch | Port hold if live-only copies differ; register posts in builder — owner engineer |
| bigcatwise.com | Accessibility (WCAG 2.2 AA target) | Automated a11y on home + 2 key pages | P1 | Brief requires axe/pa11y | axe-core Playwright scan on `/`, `/games/`, `/teachers/` (local) | See Tests; no finding blocking this privacy gate from automation alone (details below) | Manual keyboard/SR audit remaining — owner Joshua |
| bigcatwise.com | Legal pages inventory | terms, privacy, disclaimer, copyright, corrections, contact | P1 | Sitemap + footer links | Present; contact held but URL alive; LLC named on legal pages | Legal-pages check script: pass | Monitor contact email responsiveness — owner Joshua |
| bigcatwise.com | Hazardous DIY / clinical tools | N/A for this animal education site | monitor | No brick calculator, toxic-to-pets checker, or similar tools in repo | no finding | Spot inventory | none |
| bigcatwise.com | Paid checkout / TaxDeed-style orders | N/A | monitor | No `/order` or paid report flows | no finding | — | none |
| bigcatwise.com | Affiliate links | Policy says none | monitor | disclaimer affiliate section | Text updated; still no affiliate links | no finding | none |

## Live vs repo

- Live https://bigcatwise.com/ (fetched 2027-01-01) still served **pre-hold** GA consent head (`G-HH5ZTBVW42`, `consent.js`) and Cloudflare beacon.  
- This branch disables GA4/AdSense/form in repo output. **Do not deploy until owner approval.**  
- Seven blog posts exist as HTML without builder registration; if live adds more live-only articles, port the same head/footer hold (“live-only content, fix must be ported”).

## Reversible holds

| Flag | File | Restore |
| --- | --- | --- |
| `LEGAL_HOLD_GA4` | `_build/build.py`, `consent.js`, `_legal_hold/consent.js` | Set flag false; restore consent.js; rebuild |
| `LEGAL_HOLD_ADSENSE` | `_build/build.py` | Set flag false; restore ads emission only after policy + CMP review |
| `LEGAL_HOLD_CONTACT_FORM` | `_build/content2.py`, `_legal_hold/contact-form.html` | Set flag false; restore form body; rebuild |

IDs retained: GA4 `G-HH5ZTBVW42`, AdSense `ca-pub-5681559774142917`, CF beacon token in `CF_BEACON_TOKEN`, empty `ads.txt` file kept.

## Tests (executed on this branch)

See also machine-readable notes under Tests detail after CI scripts in this PR. Summary:

1. **Build:** `python3 _build/build.py` — built registered pages; `legal_gate.py` 0 held.  
2. **check.py:** problems: 0 (after excluding `_legal_hold/`).  
3. **Consent / network (Playwright):** local static server + live comparison — branch target is zero nonessential ad/analytics requests; CF beacon allowed. Real geo-IP for EEA cannot be simulated; de-DE / Europe/Berlin locale used as stand-in.  
4. **Accessibility:** axe-core on home, games, teachers.  
5. **Legal pages:** terms, privacy, disclaimer, copyright, corrections, contact reachable; privacy matches holds.  
6. **License manifest:** `license-manifest.csv` at repo root.

## Unverified / owners

- COPPA “actual knowledge” / child-directed determination: **counsel**  
- Re-enabling GA4 or AdSense (and Google-certified CMP for personalized ads in EEA/UK/CH): **Joshua + counsel**  
- FormSubmit / contact form return: **Joshua + counsel**  
- Commons licence spot re-validation of every photo file page on Commons on this date: **not re-fetched file-by-file this sprint** (repo already recorded 2026-10-08 checks); owner may want periodic re-check  
- Full manual WCAG 2.2 AA: **not claimed from automation**

## Tests detail (this run)

### Consent / network
- Tool: Playwright Chromium; scripts `_build/consent_test.py`
- Local base: `http://127.0.0.1:8765/` (branch static tree)
- Live base: `https://bigcatwise.com/` (pre-deploy comparison)
- Local US / EEA-like / GPC: **nonessential=0** each; CF beacon requests observed (allowed)
- Live US / EEA-like / GPC: nonessential=5 each (gtag/consent still live) — expected until deploy approval
- Raw: `LEGAL_GATE_CONSENT_TEST.json`
- Note: real geo-IP cannot be simulated

### Accessibility
- Tool: axe-core 4.10.2 via Playwright on `/`, `/games/`, `/teachers/`
- Violations: **0 / 0 / 0** (tags wcag2a/aa, wcag21a/aa, wcag22aa)
- Raw: `LEGAL_GATE_A11Y.json`
- Automation is not a WCAG conformance claim

### Legal pages check
- `_build/legal_pages_check.py`: problems **0**
- contact form held; index has no GA head; CF beacon kept; privacy hold wording present

### Link check (changed legal + hubs)
- Internal hrefs on privacy/contact/about/terms/disclaimer/copyright/corrections/index/games/teachers: problems **0**

### Build / gate
- `python3 _build/build.py`: legal_gate 0 held
- `python3 _build/check.py`: problems 0
