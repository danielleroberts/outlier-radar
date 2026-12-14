import json, os, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)


def config():
    f = ROOT / "config.json"
    if not f.exists():
        raise SystemExit("No config.json yet. Run: cp config.example.json config.json")
    return json.loads(f.read_text())


def path(p):
    p = Path(os.path.expanduser(p))
    return p if p.is_absolute() else ROOT / p


def load(name, default=None):
    f = DATA / name
    return json.loads(f.read_text()) if f.exists() else default


def save(name, obj):
    (DATA / name).write_text(json.dumps(obj, indent=1, ensure_ascii=False, default=str))


def today():
    return dt.date.today().isoformat()
