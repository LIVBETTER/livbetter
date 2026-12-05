# LIVBETTER email studio

Everything needed to rebuild or reuse past emails.

- `../<date>-<name>/` — each sent email: final `email.html` (paste into HighLevel), section images, and the builder script.
- `../footer/` — the standard footer ("Meet you at LB" sign-off in paper, moss and espresso) and `fullwidth.py` (email kit: bands, buttons, tears, footer()).
- `mw/` — the HTML source for every section image (open in a browser; render with `node shot.js <file>.html out.png`).
  - `gf_*` Give the gift of feeling better (1 Dec 2026); `m_*` its members version
  - `ty_01` Members thank-you (draft) · `jan_01` January "Ready to restart?" (draft) · `rs_01` Research email (draft)
- `fonts/` — Bodoni Moda and Instrument Sans used by the sections.
- `tear2/make.py` — seamless torn-edge tiles.
- `drafts/` — previews of emails still in progress.

Workflow: finish emails in chat first, then paste the final `email.html` into HighLevel, send a test to olivia@livbetter.uk, and only send to the list on Patrick's OK.
