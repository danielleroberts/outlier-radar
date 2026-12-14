"""Step 1: pull recent Reels for every creator on your watch list (via Apify).

Writes data/raw_reels.json and data/run.json. Needs APIFY_TOKEN in your environment.
Cost is capped by `apify_cap_usd` in config.json.
"""
import os, sys, datetime as dt
from decimal import Decimal
from common import config, path, save, today

try:
    from apify_client import ApifyClient
except ImportError:
    sys.exit("Install the Apify client first: pip install -r requirements.txt")

CFG = config()
if not os.environ.get("APIFY_TOKEN"):
    sys.exit("APIFY_TOKEN is not set. Get one at https://console.apify.com/settings/integrations")

handles = [
    line[2:].strip().lstrip("@")
    for line in path(CFG["watch_list"]).read_text().splitlines()
    if line.startswith("- ")
]
if not handles:
    sys.exit("Your watch list is empty. Add creators as '- handle' lines.")

since = (dt.date.today() - dt.timedelta(days=CFG["baseline_days"])).isoformat()
client = ApifyClient(os.environ["APIFY_TOKEN"])
print(f"Pulling up to {CFG['reels_per_creator']} Reels from {len(handles)} creators since {since} (cap ${CFG['apify_cap_usd']})...")
run = client.actor("apify/instagram-reel-scraper").call(
    run_input={
        "username": handles,
        "resultsLimit": CFG["reels_per_creator"],
        "onlyPostsNewerThan": since,
        "skipPinnedPosts": True,
    },
    max_total_charge_usd=Decimal(str(CFG["apify_cap_usd"])),
)
if not isinstance(run, dict):
    run = run.model_dump(by_alias=True, mode="json")
if str(run.get("status")).split(".")[-1].upper() != "SUCCEEDED":
    sys.exit(f"Apify run did not succeed: {run.get('status')}")

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
cost = round(run.get("usageTotalUsd") or 0, 2)
save("raw_reels.json", items)
save("run.json", {"date": today(), "creators": len(handles), "reels": len(items), "cost": cost})
print(f"{len(items)} Reels from {len(handles)} creators. Cost ${cost:.2f}")
