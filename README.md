# Dam Secrets / Whisker Secrets support website

Public product, privacy, and support pages for the iPhone, iPad, and native macOS card game by Sipke Lautenbach / CpoApps.

Localized app names: Bevergeheim / Pootjesgeheim (Dutch), Bibergeheimnis / Pfotengeheimnis (German). Website text is English.

- Site: https://cpoapps.github.io/dam-secrets-site/
- Privacy policy: https://cpoapps.github.io/dam-secrets-site/privacy.html
- Support: https://cpoapps.github.io/dam-secrets-site/support.html
- Public support: https://github.com/CpoApps/dam-secrets-site/issues

GitHub Pages publishes `main` at `/`. Plain HTML/CSS, no external scripts, analytics, advertising, or forms that send data to CpoApps. Issue forms live in `.github/ISSUE_TEMPLATE/`. The icon is original app artwork.

To update the page content, edit `generate_pages.py` then run `python3 generate_pages.py`; commit both the source and generated HTML. Styles are in `styles.css`. Review the privacy policy whenever app data practices change.
