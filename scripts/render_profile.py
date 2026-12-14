#!/usr/bin/env python3
"""Render the profile SVGs (hero overview + unit faceplates) from live GitHub data.

Stdlib only. Usage: python3 scripts/render_profile.py [--offline]
GITHUB_TOKEN is optional (raises the API rate limit). On API failure the last
known values in assets/data.json are reused, so a bad run never blanks the page.
"""
import base64
import datetime as dt
import json
import os
import sys
import textwrap
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA = ASSETS / "data.json"
USER = "fgjcarlos"

UNITS = [
    ("lgb", "GW-101", "LGB", "Bidirectional gateway from Rockwell ControlLogix / CompactLogix PLCs to OPC UA and MQTT Sparkplug B."),
    ("mcm", "BRK-201", "MCM", "Control plane for Eclipse Mosquitto: web UI, REST API, live traffic, users and ACLs, edge-friendly deploys."),
    ("nrcc", "CC-301", "NRCC", "Control center for Node-RED: safe settings changes with automatic rollback, live health, backups and MFA."),
    ("tessera", "HMI-401", "Tessera", "Drag-and-drop dashboards and HMIs for Node-RED: gauges, charts, tables and forms, with phone layouts."),
    ("nodered-mcp", "MCP-501", "nodered-mcp", "MCP server that gives AI assistants (Claude, Cursor, VS Code) access to Node-RED flows, nodes and runtime state."),
]

# ISA-101 style: grey process world, colour reserved for state.
C = dict(
    panel="#d9dcde", frame="#9aa1a6", bar="#2b3237", bar_ink="#eef0f1",
    ink="#1d2327", ink2="#465057", equip="#eceeef", equip_stroke="#5c656b",
    pipe="#7b848a", run="#1f7a3a", idle="#8a9297",
)

ACTIVE_DAYS = 30
RUN_LABEL, IDLE_LABEL = "RUNNING", "IDLE"


# ---------------------------------------------------------------- data

def fetch(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-renderer"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def load_data(offline):
    old = json.loads(DATA.read_text()) if DATA.exists() else {"repos": {}}
    if offline:
        return old
    repos, ok = {}, True
    for slug, *_ in UNITS:
        try:
            r = fetch(f"https://api.github.com/repos/{USER}/{slug}")
            try:
                release = fetch(f"https://api.github.com/repos/{USER}/{slug}/releases/latest")["tag_name"]
            except urllib.error.HTTPError:
                release = None
            repos[slug] = dict(stars=r["stargazers_count"], pushed=r["pushed_at"][:10], language=r["language"] or "-", release=release)
        except (urllib.error.URLError, KeyError, TimeoutError) as e:
            print(f"warn: {slug}: {e}; keeping last known values", file=sys.stderr)
            ok = False
            if slug in old["repos"]:
                repos[slug] = old["repos"][slug]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d") if ok else old.get("updated", "n/a")
    data = {"updated": updated, "repos": repos}
    DATA.write_text(json.dumps(data, indent=2) + "\n")
    return data


def state(repo, today):
    if not repo:
        return False
    pushed = dt.date.fromisoformat(repo["pushed"])
    return (today - pushed).days <= ACTIVE_DAYS


# ---------------------------------------------------------------- svg primitives

def font_css():
    faces = []
    for w in (500, 700):
        b64 = base64.b64encode((ASSETS / "fonts" / f"barlow-semi-condensed-{w}-latin.woff2").read_bytes()).decode()
        faces.append(f"@font-face{{font-family:B;font-weight:{w};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    return "".join(faces)


def doc(w, h, label, body, motion=False):
    anim = ""
    if motion:
        anim = (".flow,.back{stroke-dasharray:4 14;animation:f 1.2s linear infinite}.back{animation-direction:reverse}"
                "@keyframes f{to{stroke-dashoffset:-18}}"
                "@media (prefers-reduced-motion:reduce){.flow,.back{animation:none}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<style>{font_css()}text{{font-family:B,"Barlow Semi Condensed","Arial Narrow",sans-serif;font-weight:500;fill:{C["ink"]};font-variant-numeric:tabular-nums}}'
            f'.b{{font-weight:700}}.m{{fill:{C["ink2"]}}}.w{{fill:{C["bar_ink"]}}}{anim}</style>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="{C["panel"]}" stroke="{C["frame"]}"/>'
            f'{body}</svg>\n')


def t(x, y, s, size, cls="", anchor="start", spacing=0):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" text-anchor="{anchor}"{ls}>{escape(s)}</text>'


def lines(x, y, s, size, width_chars, lead, cls=""):
    return "".join(t(x, y + i * lead, ln, size, cls) for i, ln in enumerate(textwrap.wrap(s, width_chars)))


def title_bar(w, left, right, size):
    h = size * 2.4
    return (f'<path d="M6 .5H{w - 6}a5.5 5.5 0 0 1 5.5 5.5V{h}H.5V6A5.5 5.5 0 0 1 6 .5z" fill="{C["bar"]}"/>'
            + t(18, h * 0.64, left, size, "b w", spacing=1.2)
            + (t(w - 18, h * 0.64, right, size, "w", "end", spacing=0.6) if right else ""))


def lamp(x, y, r, on):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["run"] if on else "none"}" stroke="{C["run"] if on else C["idle"]}" stroke-width="2"/>'


def pipe(x1, y1, x2, y2, cls="flow"):
    d = f"M{x1} {y1}L{x2} {y2}"
    return (f'<path d="{d}" stroke="{C["pipe"]}" stroke-width="3" fill="none"/>'
            f'<path d="{d}" stroke="{C["ink"]}" stroke-width="3" fill="none" stroke-linecap="round" class="{cls}"/>')


def equip(x, y, w, h, tag, name, repo, on, size):
    body = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{C["equip"]}" stroke="{C["equip_stroke"]}" stroke-width="1.5"/>'
    body += t(x + 12, y + size * 1.3, tag, size * 0.8, "m", spacing=0.8)
    body += t(x + 12, y + size * 2.65, name, size * 1.25, "b")
    if repo is None:
        body += t(x + 12, y + size * 3.85, "ControlLogix", size * 0.8, "m")
    else:
        body += lamp(x + 18, y + size * 3.55, size * 0.32, on)
        body += t(x + 28, y + size * 3.85, RUN_LABEL if on else IDLE_LABEL, size * 0.8, "m", spacing=0.6)
    return body


# ---------------------------------------------------------------- hero

def hero(data, today, mobile):
    repos = data["repos"]
    ind = {slug: (repos.get(slug), state(repos.get(slug), today)) for slug, *_ in UNITS}
    upd = f"DATA {data['updated']}"
    label = "Carlos Fontán, industrial software developer. Live overview of his open-source tools: PLC gateway, MQTT broker control plane, Node-RED control center, HMI builder and AI connector."
    if not mobile:
        W, H = 880, 420
        b = title_bar(W, "FGJCARLOS / PLANT OVERVIEW", upd, 14)
        b += t(32, 102, "Carlos Fontán", 54, "b")
        b += t(34, 138, "Industrial software developer · open source for industry", 22, "m")
        b += lines(34, 180, "I connect PLCs, brokers and HMIs to modern software, and build open-source tools for the industry.", 20, 46, 27)
        chain = [("FIELD", "PLC", None), ("GW-101 · GATEWAY", "LGB", "lgb"), ("BRK-201 · MQTT", "MCM", "mcm"),
                 ("CC-301 · NODE-RED", "NRCC", "nrcc"), ("HMI-401 · HMI", "Tessera", "tessera")]
        bw, bh, gap, y = 146, 84, 30, 300
        x0 = (W - (len(chain) * bw + (len(chain) - 1) * gap)) // 2
        for i in range(len(chain) - 1):
            b += pipe(x0 + i * (bw + gap) + bw, y + bh / 2, x0 + (i + 1) * (bw + gap), y + bh / 2)
        # branch: Node-RED -> nodered-mcp -> AI client, routed up into the empty right column
        nx = x0 + 3 * (bw + gap) + bw / 2
        b += pipe(nx, y, nx, 150) + pipe(nx, 150, 660, 150)
        b += equip(660, 108, 190, bh, "MCP-501 · AI", "nodered-mcp", *ind["nodered-mcp"], 16)
        b += f'<path d="M755 192V214" stroke="{C["pipe"]}" stroke-width="3"/>'
        b += f'<rect x="680" y="214" width="150" height="34" rx="3" fill="none" stroke="{C["equip_stroke"]}" stroke-width="1.5" stroke-dasharray="5 4"/>'
        b += t(755, 236, "AI ASSISTANTS", 14, "m", "middle", spacing=1)
        for i, (tag, name, slug) in enumerate(chain):
            repo, on = ind.get(slug, (None, False))
            b += equip(x0 + i * (bw + gap), y, bw, bh, tag, name, repo, on, 16)
        b += t(W / 2, 404, "RUNNING = commits in the last 30 days · regenerated daily from the GitHub API", 13, "m", "middle")
        return doc(W, H, label, b, motion=True)
    chain = [("FIELD", "PLC", None), ("GW-101", "LGB", "lgb"), ("BRK-201", "MCM", "mcm"),
             ("CC-301", "NRCC", "nrcc"), ("HMI-401", "Tessera", "tessera"), ("MCP-501", "nodered-mcp", "nodered-mcp")]
    W, bh, gap, y0 = 440, 54, 16, 262
    H = y0 + len(chain) * (bh + gap) + 30
    b = title_bar(W, "PLANT OVERVIEW", "", 15)
    b += t(24, 92, "Carlos Fontán", 44, "b")
    b += t(25, 124, "Industrial software · open source", 21, "m")
    b += lines(25, 162, "I connect PLCs, brokers and HMIs to modern software, and build open-source tools for the industry.", 21, 36, 28)
    for i in range(len(chain) - 1):
        b += pipe(W / 2, y0 + i * (bh + gap) + bh, W / 2, y0 + (i + 1) * (bh + gap))
    for i, (tag, name, slug) in enumerate(chain):
        repo, on = ind.get(slug, (None, False))
        y = y0 + i * (bh + gap)
        b += f'<rect x="24" y="{y}" width="392" height="{bh}" rx="3" fill="{C["equip"]}" stroke="{C["equip_stroke"]}" stroke-width="1.5"/>'
        b += t(40, y + 34, tag, 16, "m", spacing=0.8) + t(140, y + 35, name, 23, "b")
        if repo:
            b += lamp(392, y + bh / 2, 8, on)
    b += t(24, H - 16, upd, 15, "m", spacing=0.6)
    return doc(W, H, label, b, motion=True)


# ---------------------------------------------------------------- faceplates

def faceplate(slug, tag, name, desc, repo, on, mobile):
    rows = [("STATE", RUN_LABEL if on else IDLE_LABEL), ("LAST PUSH", repo["pushed"] if repo else "-"),
            ("RELEASE", (repo.get("release") or "none yet") if repo else "-"), ("LANGUAGE", repo["language"] if repo else "-")]
    label = f"{name} ({tag}): {desc} State {rows[0][1]}, last push {rows[1][1]}, release {rows[2][1]}."
    if not mobile:
        W, H = 880, 168
        b = t(28, 40, tag, 15, "m", spacing=1.2) + t(28, 78, name, 34, "b")
        b += lines(28, 112, desc, 19, 62, 25)
        b += f'<line x1="600" y1="20" x2="600" y2="{H - 20}" stroke="{C["frame"]}"/>'
        for i, (k, v) in enumerate(rows):
            y = 46 + i * 30
            b += t(624, y, k, 14, "m", spacing=1)
            vx = 852
            b += t(vx, y, v, 18, "b", "end")
            if k == "STATE":
                b += lamp(vx - len(v) * 9.6 - 14, y - 6, 6, on)
        return doc(W, H, label, b)
    W, H = 440, 300
    b = t(24, 38, tag, 16, "m", spacing=1.2) + t(24, 76, name, 36, "b")
    b += lines(24, 112, desc, 20, 40, 26)
    y = 210
    b += f'<line x1="24" y1="{y - 22}" x2="{W - 24}" y2="{y - 22}" stroke="{C["frame"]}"/>'
    for i, (k, v) in enumerate(rows):
        x, yy = 24 + (i % 2) * 204, y + (i // 2) * 52
        b += t(x, yy, k, 15, "m", spacing=1)
        b += t(x + (22 if k == "STATE" else 0), yy + 26, v, 21, "b")
        if k == "STATE":
            b += lamp(x + 8, yy + 19, 7, on)
    return doc(W, H, label, b)


PLATFORM = [("M-100", "Machines", "Custom HMIs, control and Sparkplug B sensors"),
            ("E-200", "Edge", "Control and data at the process"),
            ("P-300", "Platform", "Data, business logic and analytics"),
            ("U-400", "People", "Biology and production teams")]
AI_UNIT = ("A-500 · AI", "Agents · MCP", "Read-only MCP data access, chatbots and agents 24/7")


def platform(mobile):
    """Day-job architecture: machines -> edge -> platform -> people, data up and control back down, AI on the platform."""
    label = ("Current work in aquaculture: an end-to-end platform. Custom machine HMIs, control and sensors over Sparkplug B, "
             "edge devices, a data, business-logic and analytics platform used by biology and production teams, "
             "and AI agents with read-only data access over MCP. Data flows up and feeds the operating cycle; control flows back.")
    def box(x, y, w, h, tag, name, sub, wrap, size):
        b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{C["equip"]}" stroke="{C["equip_stroke"]}" stroke-width="1.5"/>'
        b += t(x + 14, y + size * 1.4, tag, size * 0.85, "m", spacing=1)
        b += t(x + 14, y + size * 2.9, name, size * 1.45, "b")
        return b + lines(x + 14, y + size * 4.3, sub, size, wrap, size * 1.3, "m")
    if not mobile:
        W, H, bw, bh, gap, y = 880, 340, 176, 128, 40, 66
        x0 = (W - (4 * bw + 3 * gap)) // 2
        b = title_bar(W, "CURRENT WORK / AQUACULTURE", "ANY INDUSTRY, SAME ARCHITECTURE", 14)
        for i in range(3):
            xa, xb = x0 + i * (bw + gap) + bw, x0 + (i + 1) * (bw + gap)
            b += pipe(xa, y + 44, xb, y + 44) + pipe(xa, y + 88, xb, y + 88, "back")
        for i, (tag, name, sub) in enumerate(PLATFORM):
            b += box(x0 + i * (bw + gap), y, bw, bh, tag, name, sub, 19, 15)
        cx, aw = x0 + 2 * (bw + gap) + bw / 2, 400
        b += pipe(cx, y + bh, cx, y + bh + 34)
        b += box(cx - aw / 2, y + bh + 34, aw, 76, *AI_UNIT, 60, 15)
        b += t(W / 2, H - 20, "DATA flows up and feeds the operating cycle · CONTROL flows back to the machines", 13, "m", "middle", spacing=0.4)
        return doc(W, H, label, b, motion=True)
    rows = PLATFORM[:3] + [AI_UNIT] + PLATFORM[3:]
    W, bw, bh, gap, y0 = 440, 392, 88, 30, 62
    H = y0 + len(rows) * (bh + gap) + 14
    b = title_bar(W, "CURRENT WORK / AQUACULTURE", "", 15)
    for i in range(len(rows) - 1):
        ya, yb = y0 + i * (bh + gap) + bh, y0 + (i + 1) * (bh + gap)
        b += pipe(W / 2 - 22, ya, W / 2 - 22, yb) + pipe(W / 2 + 22, ya, W / 2 + 22, yb, "back")
    for i, (tag, name, sub) in enumerate(rows):
        b += box(24, y0 + i * (bh + gap), bw, bh, tag, name, sub, 52, 16)
    b += t(24, H - 18, "DATA up and into the cycle · CONTROL back down", 15, "m", spacing=0.6)
    return doc(W, H, label, b, motion=True)


def cta():
    """HMI push-button linking to LinkedIn (the link itself lives in the README)."""
    W, H = 440, 72
    b = f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="4" fill="{C["bar"]}"/>'
    b += lamp(36, H / 2, 8, True)
    b += t(56, H / 2 + 8, "LET'S CONNECT", 23, "b w", spacing=1.5)
    b += t(W - 26, H / 2 + 7, "on LinkedIn", 18, "w", "end")
    return doc(W, H, "Connect with Carlos on LinkedIn", b)


def main():
    data = load_data("--offline" in sys.argv)
    today = dt.date.today()
    out = ASSETS / "svg"
    out.mkdir(exist_ok=True)
    (out / "hero.svg").write_text(hero(data, today, False))
    (out / "hero-mobile.svg").write_text(hero(data, today, True))
    for slug, tag, name, desc in UNITS:
        repo = data["repos"].get(slug)
        on = state(repo, today)
        (out / f"{slug}.svg").write_text(faceplate(slug, tag, name, desc, repo, on, False))
        (out / f"{slug}-mobile.svg").write_text(faceplate(slug, tag, name, desc, repo, on, True))
    (out / "cta.svg").write_text(cta())
    (out / "platform.svg").write_text(platform(False))
    (out / "platform-mobile.svg").write_text(platform(True))
    print(f"rendered {5 + 2 * len(UNITS)} svgs, data {data['updated']}")


if __name__ == "__main__":
    main()
