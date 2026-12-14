---
name: outlier-radar
description: Find this week's Instagram Reels that are outperforming their own creator's baseline, rate each one against the user's editorial brief, write the user's own angle on it, and build a ranked idea board. Use when the user says "run outlier radar", "what should I post this week", "find outliers", "what's working in my niche", or asks for content ideas from creators they watch.
---

# Outlier Radar

Run every command from the repo root. Python scripts live in `radar/`.

## Rules

- Read only. Never post, comment, like or follow.
- Never write the Apify token into any file. If `APIFY_TOKEN` is unset, stop and tell the user to add it to their shell profile themselves.
- One pull costs a few cents to about $1, capped by `apify_cap_usd`. Say the cap in your first line.
- Inspiration, never imitation. Angles are the user's, in their voice from `brief.md`. Never reuse a creator's wording.

## First run

If `config.json`, `watchlist.md` or `brief.md` is missing, copy it from its `.example` file and help the user fill in the watch list and brief before pulling anything.

## Steps

1. **Pull.** `python3 radar/pull.py` (about 3 to 5 minutes).
2. **Score.** `python3 radar/score.py`. It prints the top Reels with their ids.
3. **Rate fit.** Read `brief.md` and write `data/fit.json`:
   ```json
   {"reels": {"<id>": {"fit": 0-5, "title": "plain-words title, no call to action", "why": "the user's angle in one line, in their voice"}}}
   ```
   Use `"merge_into": "<other id>"` when two Reels tell the same story. Fit below 2 needs no title or angle.
4. **Board.** `python3 radar/board.py` writes `board.html`. Open it for the user.

## What to tell the user

The top five ideas with their angles, the pattern you see across them (format, hook style or topic), and the Apify cost.
