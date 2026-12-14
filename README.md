# Outlier Radar

**Find the Reels that are blowing up in your niche this week, before everyone else copies them.**

Views lie. A creator with 2M followers getting 300k views is having a bad day. A creator with 15k followers getting 300k views just found something. Outlier Radar measures every Reel against **its own creator's baseline**, so you see what is actually breaking out, not just who is already big.

![Outlier Radar board](assets/board-demo.png)
<sub>Demo board built from sample data.</sub>

## What it does

1. **Pulls** the last 4 weeks of Reels from the creators you watch (5 to 15 is plenty).
2. **Scores** every Reel from the last 7 days out of 70:

   | Signal | Points | What it measures |
   |---|---|---|
   | Outlier | 30 | Views vs. that creator's median Reel |
   | Velocity | 20 | Views per hour vs. their usual pace |
   | Conversation | 20 | Comments per view, **halved for "comment KEYWORD" bait** |

3. **Rates fit** (optional, with Claude): reads your editorial brief, scores each idea 0 to 5 for fit with your pillars, and writes **your** angle on it, in your voice.
4. **Builds a board**: one clean page, ranked, max 3 ideas per creator, and it never shows you the same Reel twice.

## Why the bait penalty matters

"Comment PLAN and I'll DM you" posts rack up comments that say nothing about whether the idea is good. Outlier Radar spots the pattern and halves their conversation score, so real conversation wins.

## Quick start

```bash
git clone https://github.com/danielleroberts/outlier-radar.git
cd outlier-radar
pip install -r requirements.txt
cp config.example.json config.json
cp watchlist.example.md watchlist.md     # add the creators you watch
cp brief.example.md brief.md             # optional: your pillars and voice
export APIFY_TOKEN=your_token            # free account at apify.com
```

Then run the three steps:

```bash
python3 radar/pull.py
python3 radar/score.py
python3 radar/board.py
```

Open `board.html`. A run usually costs $0.20 to $0.70 in Apify credit, with a hard cap you set in `config.json`.

## Use it with Claude

The repo includes a [Claude skill](SKILL.md). Drop the folder into `~/.claude/skills/outlier-radar` and just say:

> run outlier radar

Claude pulls, scores, reads your brief, writes an angle for each idea in your voice, and opens the board.

## Settings

| Key | Default | Meaning |
|---|---|---|
| `baseline_days` | 28 | History used to work out each creator's normal |
| `window_days` | 7 | How recent a Reel must be to make the board |
| `reels_per_creator` | 30 | How many Reels to pull per creator |
| `apify_cap_usd` | 1.0 | Hard spending cap per pull |
| `max_per_creator` | 3 | Stops one creator taking over the board |
| `board_size` | 20 | Ideas on the board |

## Ground rules

- **Read only.** It never posts, likes, comments or follows.
- **Inspiration, not imitation.** Use the board to see what topics and formats are landing, then make it yours.
- Respect each platform's terms and the creators you watch.

## License

MIT. Use it, fork it, make it better.

---

<div align="center">

**Made by [Danielle Roberts](https://linktr.ee/daniellerobertsai)**, AI strategist and author of [*BECOME*](https://www.amazon.com/dp/B0GX2VZNJB)

[The Clarity Lab](https://www.skool.com/the-clarity-lab-4099) · [Shop](https://stan.store/daniellerobertsai) · [Strategy Before Tools newsletter](https://www.linkedin.com/newsletters/strategy-before-tools-7496366458847936512/) · [All links](https://linktr.ee/daniellerobertsai)

[Instagram](https://www.instagram.com/daniellerobertsai/) · [TikTok](https://www.tiktok.com/@danielletrinaroberts) · [LinkedIn](https://www.linkedin.com/in/danielletrinaroberts/) · [Facebook](https://www.facebook.com/DanielleTrinaRoberts) · [Pinterest](https://www.pinterest.com/DanielleRobertsAI/)

</div>
