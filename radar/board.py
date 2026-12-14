"""Step 3: build board.html, a ranked board of this week's outliers.

If data/fit.json exists (written by Claude from your brief, see SKILL.md), each idea
also gets fit points, a clean title and your angle. Without it, the board ranks on
performance alone.
"""
import json, html, datetime as dt
from common import ROOT, config, load, save

CFG = config()
cands, run = load("candidates.json"), load("run.json")
if cands is None:
    raise SystemExit("Nothing scored yet. Run score.py first.")
fit = (load("fit.json") or {}).get("reels", {})

items = []
for r in cands[: CFG["top"]]:
    f = fit.get(r["id"], {})
    if fit and (f.get("merge_into") or f.get("fit", 0) < 2):
        continue
    fit_pts = round(f.get("fit", 0) * 6, 1)
    items.append({
        "handle": "@" + r["handle"], "url": r["url"], "posted": r["posted"],
        "title": f.get("title") or r["caption"][:90] or "(no caption)",
        "angle": f.get("why", ""), "views": r["views"], "ratio": r["ratio"],
        "parts": [r["O"], r["V"], r["C"], fit_pts], "bait": r["bait"],
        "score": round(r["score"] + fit_pts),
    })

items.sort(key=lambda x: x["score"], reverse=True)
per, board = {}, []
for it in items:
    per[it["handle"]] = per.get(it["handle"], 0) + 1
    if per[it["handle"]] <= CFG["max_per_creator"]:
        board.append(it)
board = board[: CFG["board_size"]]

ledger = load("ledger.json", {})
ledger[run["date"]] = sorted(set(ledger.get(run["date"], [])) | {b["url"] for b in board})
save("ledger.json", ledger)
save("board.json", board)

e = html.escape
day = dt.date.fromisoformat(run["date"]).strftime("%d %B %Y").lstrip("0")
cards = []
for i, b in enumerate(board, 1):
    O, V, C, F = b["parts"]
    bait = '<span class="tag">keyword bait</span>' if b["bait"] else ""
    angle = f'<p class="angle">{e(b["angle"])}</p>' if b["angle"] else ""
    cards.append(f"""
<a class="card" href="{e(b['url'])}" target="_blank" rel="noopener">
  <div class="rank">{i:02d}</div>
  <div class="body">
    <div class="meta">{e(b['handle'])} · {e(b['posted'])} {bait}</div>
    <h2>{e(b['title'])}</h2>{angle}
    <div class="stats"><b>{b['views']:,}</b> views · <b>{b['ratio']}x</b> their median</div>
    <div class="bar"><i style="width:{O/1.0:.0f}%;background:#ff5a36" title="Outlier {O}"></i><i style="width:{V/1.0:.0f}%;background:#ffb020" title="Velocity {V}"></i><i style="width:{C/1.0:.0f}%;background:#2bb673" title="Conversation {C}"></i><i style="width:{F/1.0:.0f}%;background:#5b6cff" title="Fit {F}"></i></div>
  </div>
  <div class="score">{b['score']}</div>
</a>""")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Outlier Radar · {e(day)}</title>
<style>
:root{{--ink:#141414;--mute:#6b6b6b;--line:#e8e4dc;--bg:#faf8f4}}
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.5 -apple-system,BlinkMacSystemFont,"Inter",sans-serif;color:var(--ink);background:var(--bg)}}
main{{max-width:820px;margin:0 auto;padding:48px 20px 80px}}
h1{{font-size:44px;line-height:1.05;margin:0 0 8px;letter-spacing:-.02em}}
.lede{{color:var(--mute);margin:0 0 28px}}
.spec{{display:flex;gap:28px;flex-wrap:wrap;margin:0 0 32px;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
.spec b{{display:block;font-size:26px}}.spec span{{color:var(--mute);font-size:13px}}
.card{{display:grid;grid-template-columns:44px 1fr 56px;gap:16px;align-items:start;padding:18px 0;border-bottom:1px solid var(--line);color:inherit;text-decoration:none}}
.card:hover h2{{text-decoration:underline}}
.rank{{font-weight:700;color:var(--mute);font-variant-numeric:tabular-nums}}
.meta{{font-size:13px;color:var(--mute)}}h2{{font-size:19px;margin:2px 0 4px;line-height:1.3}}
.angle{{margin:0 0 6px;font-style:italic}}.stats{{font-size:14px;color:var(--mute)}}
.bar{{display:flex;height:6px;width:100%;max-width:280px;margin-top:8px;border-radius:3px;overflow:hidden;background:#eee}}
.bar i{{display:block;max-width:none}}
.score{{font-size:28px;font-weight:800;text-align:right}}
.tag{{background:#fff1d6;color:#8a5a00;border-radius:4px;padding:1px 6px;font-size:11px;margin-left:6px}}
.key{{font-size:13px;color:var(--mute);margin-top:28px}}.key i{{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 4px 0 12px}}
</style></head><body><main>
<h1>This week's outliers</h1>
<p class="lede">Reels outperforming their own creator's baseline, run of {e(day)}.</p>
<div class="spec"><div><b>{run['reels']}</b><span>Reels scanned, {run['creators']} creators</span></div><div><b>{run.get('fresh', 0)}</b><span>new this week</span></div><div><b>{len(board)}</b><span>on the board</span></div><div><b>${run['cost']:.2f}</b><span>Apify cost</span></div></div>
{''.join(cards) or '<p>No outliers this week. Try a longer window or more creators.</p>'}
<p class="key">Score bar:<i style="background:#ff5a36"></i>Outlier<i style="background:#ffb020"></i>Velocity<i style="background:#2bb673"></i>Conversation<i style="background:#5b6cff"></i>Fit</p>
</main></body></html>"""
(ROOT / "board.html").write_text(page)
print(f"board.html written: {len(board)} ideas, run of {day}")
