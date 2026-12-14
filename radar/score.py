"""Step 2: score this week's Reels against each creator's own baseline.

Every Reel gets up to 70 points:
  Outlier (30)       views vs. the creator's median Reel
  Velocity (20)      views per hour vs. the creator's typical pace
  Conversation (20)  comments per view. Halved for "comment KEYWORD" bait captions,
                     because those comments are manufactured, not earned.

Writes data/candidates.json and prints the top results.
"""
import math, re, statistics, datetime as dt
from common import config, load, save

CFG = config()
raw, run = load("raw_reels.json"), load("run.json")
if not raw:
    raise SystemExit("No Reels yet. Run pull.py first.")

seen = {u for urls in load("ledger.json", {}).values() for u in urls}
now = dt.datetime.now(dt.timezone.utc)
bait = re.compile(r"comment\s*[“\"']?\w+", re.I)


def views(p):
    return p.get("videoPlayCount") or p.get("videoViewCount") or 0


def posted(p):
    try:
        return dt.datetime.fromisoformat(str(p.get("timestamp")).replace("Z", "+00:00"))
    except Exception:
        return None


by_creator = {}
for p in raw:
    by_creator.setdefault(p.get("ownerUsername") or "unknown", []).append(p)

out = []
for handle, posts in by_creator.items():
    vals = [views(p) for p in posts if views(p) > 0]
    if len(vals) < 3:
        continue  # not enough history for a fair baseline
    med = statistics.median(vals)
    for p in posts:
        t, v = posted(p), views(p)
        if not t or (now - t).days >= CFG["window_days"] or v <= 0:
            continue
        url = p.get("url") or f"https://www.instagram.com/reel/{p.get('shortCode')}/"
        if url in seen:
            continue
        hours = max((now - t).total_seconds() / 3600, 2)
        caption = p.get("caption") or ""
        is_bait = bool(bait.search(caption))
        O = 30 * math.log(1 + min(v / med, 10)) / math.log(11)
        V = 20 * math.log(1 + min((v / hours) / (med / 72), 5)) / math.log(6)
        C = 20 * min(((p.get("commentsCount") or 0) / v) / 0.02, 1) * (0.5 if is_bait else 1)
        out.append({
            "id": p.get("shortCode"), "handle": handle, "url": url,
            "posted": t.date().isoformat(), "views": v, "median": round(med),
            "ratio": round(v / med, 2), "O": round(O, 1), "V": round(V, 1), "C": round(C, 1),
            "score": round(O + V + C, 1), "bait": is_bait,
            "caption": caption[:400].replace("\n", " "),
        })

out.sort(key=lambda r: r["score"], reverse=True)
save("candidates.json", out)
run["fresh"] = len(out)
save("run.json", run)

print(f"{len(out)} new Reels in the last {CFG['window_days']} days. Top {CFG['top']}:")
for r in out[: CFG["top"]]:
    print(f'{r["score"]:>5} | {r["ratio"]:>5}x | @{r["handle"]:<20} | {r["caption"][:90]}')
