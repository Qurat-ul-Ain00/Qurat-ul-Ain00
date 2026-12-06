#!/usr/bin/env python3
"""Generate assets/stats.svg, assets/languages.svg and assets/activity.svg from the GitHub GraphQL API.

Runs inside the GitHub Action (uses the built-in GITHUB_TOKEN). No third-party service is involved,
so the images cannot break because someone else's server is down.

Local use:   GITHUB_TOKEN=<token> python scripts/generate_stats.py
Test layout: python scripts/generate_stats.py --mock
"""
import json, os, sys, urllib.request
from xml.sax.saxutils import escape as esc

USER = "Qurat-ul-Ain00"
INK, PUR, LAV, PERI, ROSE, WHT = "#17172B", "#22223B", "#B9A7E8", "#9EB7E8", "#D9A6C2", "#F5F3FA"
MUTE = "#B9B7D0"
SERIF = "font-family=\"Georgia,'Times New Roman',serif\""
SANS = "font-family=\"'Segoe UI',Helvetica,Arial,sans-serif\""
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")

QUERY = """
query($login:String!){ user(login:$login){
  followers{totalCount}
  repositories(ownerAffiliations:OWNER,isFork:false,first:100,privacy:PUBLIC){
    totalCount
    nodes{ stargazerCount languages(first:6,orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name } } } } }
  contributionsCollection{
    totalCommitContributions totalPullRequestContributions totalIssueContributions
    contributionCalendar{ totalContributions weeks{ contributionDays{ contributionCount date } } } } } }"""


def fetch(token):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def mock():
    import random
    random.seed(1)
    weeks = [{"contributionDays": [{"contributionCount": random.choice([0, 0, 0, 1, 2, 4, 7]), "date": "2026-01-01"} for _ in range(7)]} for _ in range(53)]
    tot = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    return {"followers": {"totalCount": 6},
            "repositories": {"totalCount": 5, "nodes": [
                {"stargazerCount": 1, "languages": {"edges": [{"size": 60000, "node": {"name": "Python"}}, {"size": 20000, "node": {"name": "Jupyter Notebook"}}, {"size": 9000, "node": {"name": "C++"}}]}},
                {"stargazerCount": 0, "languages": {"edges": [{"size": 5000, "node": {"name": "Assembly"}}]}}]},
            "contributionsCollection": {"totalCommitContributions": 120, "totalPullRequestContributions": 4, "totalIssueContributions": 1,
                                        "contributionCalendar": {"totalContributions": tot, "weeks": weeks}}}


def wrap_svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title><rect width="{w}" height="{h}" rx="14" fill="{PUR}"/>{body}</svg>')


def stats_svg(u):
    c = u["contributionsCollection"]
    stars = sum(n["stargazerCount"] for n in u["repositories"]["nodes"])
    rows = [("Public repositories", u["repositories"]["totalCount"]), ("Stars received", stars),
            ("Commits, past year", c["totalCommitContributions"]), ("Pull requests, past year", c["totalPullRequestContributions"]),
            ("Issues, past year", c["totalIssueContributions"]), ("Followers", u["followers"]["totalCount"])]
    b = f'<text x="28" y="44" {SERIF} font-size="21" fill="{WHT}">By the numbers</text>'
    for i, (k, v) in enumerate(rows):
        y = 82 + i * 27
        b += f'<text x="28" y="{y}" {SANS} font-size="14" fill="{MUTE}">{k}</text><text x="412" y="{y}" {SANS} font-size="15" fill="{[LAV, PERI, ROSE][i % 3]}" text-anchor="end">{v}</text>'
    return wrap_svg(440, 250, b, "GitHub statistics")


def languages_svg(u):
    tot = {}
    for n in u["repositories"]["nodes"]:
        for e in n["languages"]["edges"]:
            tot[e["node"]["name"]] = tot.get(e["node"]["name"], 0) + e["size"]
    items = sorted(tot.items(), key=lambda kv: -kv[1])[:5]
    s = sum(v for _, v in tot.items()) or 1
    b = f'<text x="28" y="44" {SERIF} font-size="21" fill="{WHT}">Languages in my repositories</text>'
    for i, (k, v) in enumerate(items):
        y = 84 + i * 31; pct = v / s * 100; c = [LAV, PERI, ROSE][i % 3]
        b += (f'<text x="28" y="{y}" {SANS} font-size="13.5" fill="{WHT}">{esc(k)}</text><text x="412" y="{y}" {SANS} font-size="13" fill="{MUTE}" text-anchor="end">{pct:.0f}%</text>'
              f'<rect x="28" y="{y+7}" width="384" height="6" rx="3" fill="{INK}"/><rect x="28" y="{y+7}" width="{max(4, 384*pct/100):.0f}" height="6" rx="3" fill="{c}"/>')
    return wrap_svg(440, 250, b, "Top languages")


def activity_svg(u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    total = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    mx = max([d["contributionCount"] for w in weeks for d in w["contributionDays"]] + [1])
    cell, gap, x0, y0 = 13, 3, 32, 70
    b = f'<text x="32" y="42" {SERIF} font-size="21" fill="{WHT}">Footprints, past year</text><text x="868" y="42" {SANS} font-size="14" fill="{MUTE}" text-anchor="end">{total} contributions</text>'
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w["contributionDays"]):
            n = d["contributionCount"]
            if n == 0: fill, op = INK, 1
            else: fill, op = LAV, 0.3 + 0.7 * min(1, n / mx)
            b += f'<rect x="{x0 + wi * (cell + gap)}" y="{y0 + di * (cell + gap)}" width="{cell}" height="{cell}" rx="3" fill="{fill}" fill-opacity="{op:.2f}"/>'
    return wrap_svg(900, 190, b, "Contribution activity over the past year")


def placeholder(w, h, title):
    b = (f'<text x="28" y="44" {SERIF} font-size="21" fill="{WHT}">{esc(title)}</text>'
         f'<text x="28" y="{h/2+14:.0f}" {SANS} font-size="14" fill="{MUTE}">This fills in automatically after the first workflow run.</text>')
    return wrap_svg(w, h, b, title)


def write(name, s):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(s)


if __name__ == "__main__":
    if "--placeholder" in sys.argv:
        write("stats.svg", placeholder(440, 250, "By the numbers")); write("languages.svg", placeholder(440, 250, "Languages in my repositories")); write("activity.svg", placeholder(900, 190, "Footprints, past year")); sys.exit()
    user = mock() if "--mock" in sys.argv else fetch(os.environ["GITHUB_TOKEN"])
    write("stats.svg", stats_svg(user)); write("languages.svg", languages_svg(user)); write("activity.svg", activity_svg(user))
    print("updated")
