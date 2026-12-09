"""Draw the profile's live sections: a contribution heatmap and a repository file breakdown.

Runs inside the GitHub Action. Reads the owner's contribution calendar from the GitHub
GraphQL API using the workflow's GITHUB_TOKEN, then writes:
  dist/activity-{light,dark}.svg     contribution heatmap
  dist/repo-files-{light,dark}.svg   what's in the public repositories, as 8 tiles

Window: from START (default 2026-06-01) to today. If that grows past 12 months,
the window becomes the most recent 12 months.
Local test without the API:  python activity.py --mock
"""
import datetime as dt, json, os, random, sys, urllib.request

START = os.environ.get("ACTIVITY_START", "2026-06-01")
LOGIN = os.environ.get("GITHUB_REPOSITORY_OWNER", "Shaarif-Mohammed")
OUT = os.environ.get("ACTIVITY_OUT", "dist")

PALETTE = {
    "light": dict(empty="#EBEDF0", levels=["#B9DDE2", "#6FB3BF", "#2E8B98", "#1F6F7A"], text="#4B5563", strong="#0F141A", accent="#1F6F7A"),
    "dark":  dict(empty="#161B22", levels=["#1F3B42", "#2D5E68", "#4FA3B3", "#8CC5CF"], text="#8A929D", strong="#E6E9EE", accent="#8CC5CF"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Plus Jakarta Sans',Helvetica,Arial,sans-serif"

def window():
    today = dt.date.today()
    start = dt.date.fromisoformat(START)
    if (today - start).days > 364:
        start = today - dt.timedelta(days=364)
    return start, today

def fetch(start, end):
    token = os.environ["GITHUB_TOKEN"]
    q = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){
           contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": q, "variables": {"login": LOGIN, "from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body,
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    data = json.load(urllib.request.urlopen(req))
    if "errors" in data:
        sys.exit(f"GraphQL error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {dt.date.fromisoformat(d["date"]): d["contributionCount"] for w in weeks for d in w["contributionDays"]}

def mock(start, end):
    r = random.Random(3); days = {}
    d = start
    while d <= end:
        days[d] = r.choices([0, 1, 2, 4, 7, 11], weights=[30, 20, 18, 14, 10, 8])[0]
        d += dt.timedelta(days=1)
    return days

def levels(counts):
    nz = sorted(c for c in counts if c > 0)
    if not nz:
        return [1, 2, 3]
    q = lambda p: nz[min(len(nz) - 1, int(p * len(nz)))]
    return [q(.25), q(.5), q(.75)]

def svg(days, start, end, mode):
    p = PALETTE[mode]; cell, gap = 13, 3; step = cell + gap
    left, top = 34, 34
    first = start - dt.timedelta(days=(start.weekday() + 1) % 7)       # Sunday on or before start
    weeks = (end - first).days // 7 + 1
    cuts = levels([c for d, c in days.items() if start <= d <= end])
    total = sum(c for d, c in days.items() if start <= d <= end)
    width = left + weeks * step + 8
    height = top + 7 * step + 30
    out = []
    # month labels at the first column that contains the 1st of a month (or the start)
    shown = set()
    for w in range(weeks):
        for k in range(7):
            d = first + dt.timedelta(days=w * 7 + k)
            if start <= d <= end and (d.day == 1 or d == start) and (d.year, d.month) not in shown:
                shown.add((d.year, d.month))
                out.append(f'<text x="{left + w * step}" y="{top - 10}" font-size="12" fill="{p["text"]}">{d.strftime("%b")}</text>')
    for i, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="0" y="{top + i * step + 10}" font-size="11" fill="{p["text"]}">{lab}</text>')
    for w in range(weeks):
        for k in range(7):
            d = first + dt.timedelta(days=w * 7 + k)
            if d < start or d > end:
                continue
            c = days.get(d, 0)
            fill = p["empty"] if c == 0 else p["levels"][sum(c > t for t in cuts)]
            out.append(f'<rect x="{left + w * step}" y="{top + k * step}" width="{cell}" height="{cell}" rx="3" fill="{fill}">'
                       f'<title>{c} contribution{"s" if c != 1 else ""} on {d:%d %b %Y}</title></rect>')
    # legend + total
    ly = top + 7 * step + 18
    out.append(f'<text x="{left}" y="{ly}" font-size="13" fill="{p["text"]}"><tspan font-weight="700" fill="{p["strong"]}">{total:,}</tspan> contributions since {start:%B %Y}</text>')
    lx = width - 8 - 5 * step - 70
    out.append(f'<text x="{lx}" y="{ly}" font-size="11" fill="{p["text"]}">Less</text>')
    for i, f in enumerate([p["empty"]] + p["levels"]):
        out.append(f'<rect x="{lx + 30 + i * step}" y="{ly - 11}" width="{cell}" height="{cell}" rx="3" fill="{f}"/>')
    out.append(f'<text x="{lx + 30 + 5 * step + 4}" y="{ly}" font-size="11" fill="{p["text"]}">More</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}">{"".join(out)}</svg>')

# ---------------------------------------------------------------- repository file breakdown
SKIP_DIRS = {".git", "venv", ".venv", "env", "node_modules", "__pycache__", ".ipynb_checkpoints", "site-packages", ".pytest_cache", ".mypy_cache"}
CATS = [  # fixed order: data foundation -> analysis -> outputs -> rigour -> explanation
    ("sql", "SQL scripts", "#0EA5E9"), ("python", "Python files", "#3776AB"), ("notebooks", "Notebooks", "#F37626"),
    ("dashboards", "Dashboards", "#E0A800"), ("apps", "App files", "#FF4B4B"), ("tests", "Test files", "#22C55E"),
    ("config", "Config files", "#8B5CF6"), ("docs", "Docs", "#14B8A6"),
]

def _api(path, accept="application/vnd.github+json"):
    req = urllib.request.Request("https://api.github.com" + path,
                                 headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Accept": accept})
    return urllib.request.urlopen(req)

def classify(path, is_streamlit):
    parts = path.split("/")
    if any(p in SKIP_DIRS for p in parts[:-1]):
        return None
    name = parts[-1].lower(); ext = name.rsplit(".", 1)[-1] if "." in name else ""
    if ext == "py":
        if "tests" in parts[:-1] or "test" in parts[:-1] or name.startswith("test_") or name.endswith("_test.py") or name == "conftest.py":
            return "tests"
        return "apps" if is_streamlit(path) else "python"
    return {"sql": "sql", "ipynb": "notebooks", "pbix": "dashboards", "pbit": "dashboards", "twb": "dashboards",
            "twbx": "dashboards", "yml": "config", "yaml": "config", "md": "docs", "rst": "docs"}.get(ext)

def scan_repos():
    repos = json.load(_api(f"/users/{LOGIN}/repos?type=owner&per_page=100"))
    repos = [r for r in repos if not r["fork"] and r["name"].lower() != LOGIN.lower()]
    counts = {k: 0 for k, _, _ in CATS}
    for r in repos:
        tree = json.load(_api(f"/repos/{LOGIN}/{r['name']}/git/trees/{r['default_branch']}?recursive=1"))
        blobs = {t["path"]: t for t in tree.get("tree", []) if t["type"] == "blob"}
        def is_streamlit(path, r=r, blobs=blobs):
            b = blobs[path]
            if b.get("size", 0) > 300_000:
                return False
            raw = _api(f"/repos/{LOGIN}/{r['name']}/git/blobs/{b['sha']}", "application/vnd.github.raw").read()
            return b"import streamlit" in raw or b"from streamlit" in raw
        for path in blobs:
            c = classify(path, is_streamlit)
            if c:
                counts[c] += 1
    return counts, len(repos)

def mock_counts():
    return {"sql": 41, "python": 58, "notebooks": 9, "dashboards": 3, "apps": 6, "tests": 27, "config": 11, "docs": 23}, 3

def _font_css():
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "pjs-font.css")
    return open(p).read() if os.path.exists(p) else ""

def tiles_svg(counts, n_repos, mode):
    p = PALETTE[mode]; W, gap, th = 1200, 20, 128
    tw_ = (W - 3 * gap) / 4
    out = []
    for i, (key, label, col) in enumerate(CATS):
        x = (i % 4) * (tw_ + gap); y = (i // 4) * (th + gap)
        out.append(f'<rect x="{x+1:.1f}" y="{y+1}" width="{tw_-2:.1f}" height="{th-2}" rx="18" fill="{p["accent"]}" fill-opacity=".05" stroke="{p["accent"]}" stroke-opacity=".35" stroke-width="1.5"/>')
        out.append(f'<rect x="{x+22:.1f}" y="{y+22}" width="40" height="5" rx="2.5" fill="{col}"/>')
        out.append(f'<text x="{x+22:.1f}" y="{y+82}" font-size="46" font-weight="800" fill="{p["strong"]}">{counts.get(key, 0):,}</text>')
        out.append(f'<text x="{x+22:.1f}" y="{y+110}" font-size="18" font-weight="600" fill="{p["text"]}">{label}</text>')
    cy = 2 * th + gap + 34
    out.append(f'<text x="0" y="{cy}" font-size="16" fill="{p["text"]}">Across {n_repos} public repositor{"y" if n_repos == 1 else "ies"} · updated daily</text>')
    H = cy + 10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><style>{_font_css()} text{{font-family:\'PJS\',{FONT}}}</style></defs>{"".join(out)}</svg>')

if __name__ == "__main__":
    start, end = window()
    is_mock = "--mock" in sys.argv
    days = mock(start, end) if is_mock else fetch(start, end)
    counts, n = mock_counts() if is_mock else scan_repos()
    os.makedirs(OUT, exist_ok=True)
    for mode in ("light", "dark"):
        open(f"{OUT}/activity-{mode}.svg", "w").write(svg(days, start, end, mode))
        open(f"{OUT}/repo-files-{mode}.svg", "w").write(tiles_svg(counts, n, mode))
    print(f"drew {len(days)} days from {start} to {end}; files {counts} across {n} repos")
