# stvndigital.com

The website for **STVN Digital**, my web design and AI automation studio. Live at **[stvndigital.com](https://stvndigital.com)**.

![Desktop preview](preview-desktop.jpg)

## How it works
- **Content in one file.** `build.py` holds every line of copy, the project list and the site settings. Running `python3 build.py` regenerates the HTML in `site/`. There's no framework, just plain HTML, CSS and JavaScript.
- **Forms go to Airtable.** `site/api/submit.js` is a Vercel serverless function. It receives every form on the site (contact, start a project) and saves it as a record in Airtable, which acts as a lightweight CRM. It checks a hidden spam-trap field, caps file uploads at 4 MB, and keeps all credentials in Vercel environment variables, not in code. `site/api/_schema.js` defines the tables and fields.
- **Airtable setup scripts.** `scripts/setup-airtable.mjs` creates the Airtable tables through the API. `scripts/connect-airtable.sh` checks a token, runs that setup, and stores the token in Vercel without ever writing it to disk.
- **Hosting.** Deployed on Vercel. `site/vercel.json` redirects `www` to the bare domain.

## Run it locally
```bash
python3 build.py              # regenerate site/*.html
cd site && npx vercel dev     # serve the site and the form API locally
```
Forms need `AIRTABLE_TOKEN` and `AIRTABLE_BASE_ID` set as environment variables. Without them, the API answers with "not configured" rather than failing.

## Built with
Python, JavaScript, HTML/CSS, Vercel serverless functions, the Airtable API. Built with Claude Code as an AI pair programmer.
