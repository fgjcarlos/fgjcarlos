# Design

World: **ISA-101 plant overview.** The profile reads like a high-performance HMI screen: a grey process panel where colour only ever means state.

## Rules

- **Panel, not theme.** Every visual is a light-grey panel (`#d9dcde`, frame `#9aa1a6`), so the same asset sits well on GitHub light and dark. No dark/light variants.
- **Colour means state.** Green `#1f7a3a` = RUNNING (repo pushed in the last 30 days). Hollow grey `#8a9297` = IDLE. Nothing else is coloured.
- **Ink.** Text `#1d2327`, secondary `#465057` (5.6:1 on the panel). Title bar `#2b3237` with `#eef0f1` text.
- **Type.** Barlow Semi Condensed 500/700, embedded as base64 WOFF2 in each SVG. Tabular numerals. Small uppercase tags are tracked +1.
- **Equipment.** Rect `#eceeef`, 1.5px `#5c656b` stroke, 3px radius. Each tool carries an ISA-style tag (GW-101, BRK-201, CC-301, HMI-401, MCP-501).
- **Motion.** One motion only: product flow along the pipes, which stops under `prefers-reduced-motion`.
- **Phone.** Every SVG has a `-mobile` twin (440 units wide) served through `<picture media="(max-width: 600px)">`. The minimum text is 15 units, about 11px on a 390px phone.

## Source of truth

`scripts/render_profile.py` generates everything under `assets/svg/` from `assets/data.json`. Edit the script, not the SVGs.
