# Design First — New Year Wishes for Rashuu (2027)

## Feeling
Sweet, flirty and respectful. She should smile, blush a little, and feel
special — without any pressure and without the word the sender asked to avoid.
Tone: affectionate, playful wish-language (🤗☺️😘😚🥰🫠), mostly calling her
"bangaram", with Rashuu / rashuluuu / bangaraluuu / dear woven in.

## Names woven through the page
Rashuu · rashuluuu · bangaram · bangaraluuu · dear
The hero rotates these names with a soft fade so the page feels made only for her.
A scrolling marquee repeats them like a ribbon.

## Visual identity
- Midnight sky: deep navy `#070b24` → plum `#241040` → soft rose glow
- Accents: rose gold `#f7c8a0`, soft pink `#ffb7c5`, lavender `#cdb4ff`
- Type: Playfair Display for headings (elegant), Poppins for body (friendly)
- Motifs: moon, twinkling stars, fireworks, golden sparkles, shooting stars
- Glass cards: translucent, blurred, thin golden border, gentle lift on hover

## Page journey (scroll story)
1. **Hero** — fireworks canvas, rotating nickname, "Happy New Year 2027",
   EN / తెలుగు toggle, tap-anywhere fireworks, countdown to 1 Jan 2027
   (switches to a celebration message after midnight).
2. **A small letter** — short, sincere note addressed to Rashuu.
3. **Name ribbon** — infinite marquee of her nicknames.
4. **Five wishes for you** — Smile, Health, Peace, Dreams, Success cards.
5. **Wish generator** — button draws a new quote each tap (12 quotes,
   English + Telugu), with a burst of sparkles.
6. **Your 2027, season by season** — four gentle hopes for the year.
7. **Finale** — big closing wish for bangaram + sign-off.

## Motion
- Fireworks launch automatically and on tap/click anywhere in the hero
- Twinkling stars, floating sparkles, a drifting moon glow
- Nickname cross-fade every 2.2 seconds
- Cards fade-up on load, lift + glow on hover
- Marquee ribbon, shimmering gold title text
- Quote transitions: fade + rise

## Tech plan
- `app.py` — Streamlit entry point. Interactive hero + wish generator run as
  embedded HTML/CSS/JS components (canvas fireworks need JavaScript);
  letter/cards/seasons are styled Streamlit markdown for natural page scroll.
- `requirements.txt` — only `streamlit`.
- `.streamlit/config.toml` — dark theme matching the design.
- No external images, no API keys, no secrets — deploys as-is on
  Streamlit Community Cloud from a public or private GitHub repo.
- Fully responsive: designed mobile-first, since she will likely open it
  on her phone.
