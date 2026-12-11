# Changelog

## v4.3
- Newsroom voice made human: warm anchor-style script with per-story mood (serious/neutral/upbeat) driving Sarvam pace, pitch and expressiveness.
- New spoken intro and a closing outro in Hindi and English ("see you tomorrow, 6 AM to 12 noon").

## v4.2
- Groq: the worker now asks your key which models it may use and picks one automatically (your key returned "model does not exist or no access" for the default ones). Works with gpt-oss models too. `/admin/test` also lists the models.

## v4.1
- FIXED: header "हिं" button did nothing (its function name clashed with the browser's own `lang`). Now renamed; real click tested.
- Europa AI: "Summary" now uses the full article (4-5 bullets). "Report" is longer (about 220-300 words); if the page is short or blocked it also uses what other outlets reported and lists them as sources.
- AI errors now show the real reason (for example `groq 401`). Groq falls back to a second model if the first fails.
- New `/admin/test?token=ADMIN_TOKEN` checks Groq, Tavily and Sarvam keys with one tiny call each.

## v4
- New look: clean header (logo + actions, categories below), professional loading screen, new LIVE / BREAKING ticker, refined cards.
- Breaking news badge. Strict categories (each tab shows only its own news). Smarter duplicate removal (works for Hindi too).
- RSS every 5 min, NewsData once an hour. 23 feeds. Junk (stock-ticker spam, horoscopes) removed.
- Hindi: choice is remembered; untranslated English never leaks into the Hindi list.
- Every visit shows unseen stories first. Quiet refresh every 3 minutes.
- Account is now a full page: profile, stats, language/theme/text size, favourite categories, reading goal, history, saved, clear data, delete account, Sign out at the bottom.
- Gold/silver from Tavily (2-source check, 6 h cache). Shown per 10 g and per kg, no source/time.
- Europa AI: Explain simply + Europa AI Report (Groq, login, daily limit, cached). One-source warning on stories.
- Today's Newsroom: top 5 audio (Groq script + Sarvam voice), 6 AM-12 PM IST.
- Ads every 3 minutes.
- Build: `build.py` keeps index.html and index.js in sync.

- New premium UI: logo, ice-blue accent, serif headlines, dark/light, glass header + mobile bottom bar, scroll-reveal and reader transitions. Responsive phone/tablet/desktop.
- Guest mode: only headlines and images. Reader, search, saved, rates, summary need login.
- News loads instantly (cache first); Firebase loads in background, no longer blocks the page.
- Reader: cleaned text (no symbols), reading time, progress bar, text size, listen, share, original link.
- Summary with Europa AI + tags + quick facts (in-browser, no AI API). Search with Europa AI (login only).
- Gold/silver cards with count-up. Saved stories. Hindi category labels.
- Ads from GitHub `ads/` folder: first at 5s, then every 20s, close after 3s, auto-close at 5s.
- Footer: Powered by Europa Crest (links to app.europacrest.workers.dev). Europa AI sidebar/floating button removed.
- Backend: added `/logo.jpg` route (logo embedded, no extra rules), GoldAPI key moved to secret `GOLD_API_KEY`, `/debug` shows `has_gold`. All other routes untouched.
- Secrets: NEWSDATA_API_KEY_1-3, TAVILY_API_KEY, GOLD_API_KEY must be set as Cloudflare secrets (removed from wrangler.toml).

## v2
- Worker: RSS (14 feeds, failures skipped) + NewsData (hourly) → merged, deduped, stored in D1 `news_cache` (en, hi). Cron every 10 min. `/news?category&lang&page&limit` reads D1, `max-age=120`. `/img?url=` image proxy.
- Hindi row: Hindi sources + English translated with Workers AI (max 15 new per run, reused by URL).
- UI: infinite scroll, "Also covered by", Quick Read badge, Pulse chips, Top 5, logo placeholder for missing images, related news, fixed LIVE ticker, EN/HI labels, daily news time tracker.
- Reader shows title + description + source link only (no full article copy).
- Secrets: NEWSDATA_KEY (new). NEWSDATA_API_KEY_1-3 no longer used.

## v3 (logo)
- Dark theme uses your white-text logo, light theme your black-text logo (transparent PNG, no black box). Favicon and share image use your planet-only file.
- Web copies are the same artwork scaled down to 856px wide for speed; your untouched originals are in `brand/`.
- Old `logo.jpg` removed.

## v3.1
- Copy menu, long-press, text selection, right-click and image dragging/saving blocked (inputs still work).
- Disclaimer in footer and on every article: news is taken from other websites, no guarantee it is real or accurate.
