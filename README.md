# Europa Live

Cloudflare Worker news site.

- `index.js` = what Cloudflare runs (backend + site). **Do not edit by hand.**
- `index.html` = the site. `src/worker.part` = the backend. `src/head.part` = logos + CORS.
- After editing `index.html` or `src/worker.part`, run `python3 build.py` to rebuild `index.js`.

## Deploy
1. Replace the files in your GitHub repo with these (keep the folder `ads/`). Push. Cloudflare redeploys, or run `npx wrangler deploy`.
2. Open `/debug` once. `has_db`, `has_ai`, `has_groq`, `has_sarvam` should be `true`.
3. Open `/news?lang=hi`. The reply must contain `results` (new format). If it shows `totalResults`, the OLD code is still live.

## One time setup
1. D1 database `europa-live-db`: put its ID in `wrangler.toml`. Tables are created automatically.
2. Secrets (Cloudflare > Worker > Settings > Variables and Secrets):
   `NEWSDATA_KEY`, `TAVILY_API_KEY`, `GROQ_API_KEY`, `SARVAM_API_KEY`
   Optional: `ADMIN_TOKEN` (any long random text, lets you build the Newsroom on demand), `GROQ_MODEL` (default `llama-3.3-70b-versatile`), `SARVAM_SPEAKER` (default `priya`), `SARVAM_MODEL` (default `bulbul:v3`).
   `GOLD_API_KEY` is no longer used (rates now come from Tavily).
3. Cloudflare Firebase: Authentication > Settings > Authorized domains must include your worker domain.

## How it works
- **News**: RSS every 5 min (23 feeds, bad ones are skipped). NewsData once an hour. Same story from different sources = one card ("Also covered by"). Section feeds decide the category; other feeds are checked by title words.
- **Breaking**: red badge + red ticker. Comes from words like "breaking"/"earthquake" in the title in the last 3 hours (severe words need 2+ sources).
- **Fresh news**: every visit/refresh asks the server again. Stories you have not seen yet are shown first.
- **Hindi**: Hindi sources + English stories translated with Workers AI (12 new per run). The choice is remembered. English-only stories never appear in the Hindi list.
- **Rates** (gold 24K/22K per 10 g, silver per kg): Tavily search, a number is used only when 2+ sources agree. Cached 6 hours in D1. If a refresh fails, the last confirmed rate stays.
- **Check keys**: open `/admin/test?token=ADMIN_TOKEN`. It shows `ok` or the exact error for Groq, Tavily and Sarvam.
- **Europa AI** (login needed, 60 uses per user per day, answers cached 3 days): "Explain simply" and "Europa AI Report". The report is written in 2 steps: Tavily reads the page, Groq lists the facts, then Groq writes a new short report from the facts only. Source name and link are always shown.
- **Today's Newsroom**: at 05:30 IST the top 5 stories are written as a short script (Groq, own words, source named) and turned into audio (Sarvam). It is shown on the site only from 6 AM to 12 PM IST. Test it any time with `/admin/newsroom?token=ADMIN_TOKEN&force=1` (it shows on the site only inside 6 AM-12 PM IST).
- **Ads**: from GitHub `ads/ads.json`. First ad at 5 s, then every 3 minutes (`AD_EVERY` in `index.html`). Skip after 3 s, auto close at 5 s.

## Ads (no redeploy needed)
Put the image in `ads/images/`, then edit `ads/ads.json`:
```json
{ "ads": [ { "image": "images/offer1.jpg", "link": "https://example.com/offer" } ] }
```
Repo must be public (now set for `Europa-live`, branch `main`). If its name or branch differs, change `ADS_BASE` in `index.html`, then run `build.py`.
