# Legal hold snapshots (reversible)

Copied here during the 2027-01 legal-gate sprint so held features can be restored without digging through git history alone.

| Snapshot | Why held | Restore |
| --- | --- | --- |
| `consent.js` | Nonessential GA4 / consent banner off on animal site until COPPA classification and compliant implementation are reviewed | Set `LEGAL_HOLD_GA4=False` in `_build/build.py`, copy this file to `/consent.js`, rebuild |
| `contact-form.html` | Contact form collected name/email via FormSubmit; disabled while child-directed audience signals are under review | Set `LEGAL_HOLD_CONTACT_FORM=False` in `_build/build.py`, restore the form block in `_build/content2.py` from this snapshot, rebuild |

Do not deploy from this folder. Holds are config flags, not permanent deletions.
