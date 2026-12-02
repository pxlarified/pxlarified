# Profile README: PvPHQ-style language tiers

The README shows languages/tools as PvPHQ (pvphq.com) "kits": pixel icon, name, tier badge. Keep it that way.

## Workflow
- Never hand-edit `tiers/`, `icons/`, `kits/` or the README block between `<!-- kits:start -->` and `<!-- kits:end -->`.
- Change `scripts/generate.py` (the `KITS` list, `ICONS`, colors), then run `python3 scripts/generate.py` and commit everything it changed.

## Rules
- **Layout:** no tables. Each kit is two adjacent `<img>`s with no gap: `kits/<name>.svg` (icon and name) then `tiers/slot/<TIER>.svg` (badge); two kits per line, inside the centered `<p>`. Each kit shows only icon, name and tier (no stats or subtitles).
- **Sorting:** kits are always sorted best to worst: HT1, MT1, LT1, HT2, MT2, LT2, ... LT5. A retired tier ranks right after the active tier of the same level (e.g. RMT3 after MT3, before LT3). Ties keep their order in `KITS`. The script enforces this; don't bypass it.
- **Tiers:** use PvPHQ's exact colors (`C` in the script, from their site bundle). Retired tiers are prefixed `R` (RHT1 ... RLT5) and use the tier color mixed 50/50 with `#7A7A7A` (PvPHQ's fallback gray; it has no retired tiers).
- **Badge style (matches PvPHQ `.mc-tier`):** 24px high, width `12 * len(label) + 16`, 2px black border, inset 2px highlight (white 28%) top/left and shadow (black 32%) bottom/right, 16px text, weight 400, no text shadow. Text is `#1A1A1A` when contrast vs black beats contrast vs white, otherwise `#FFFFFF` (PvPHQ's rule).
- **Font:** PvPHQ's Minecraft font (`fonts/minecraft.woff`), embedded as base64 in every SVG that has text. GitHub renders SVGs as `<img>`, which can't load external fonts, so never reference it by URL and never use a different font.
- **Kit row (matches PvPHQ kit list):** 332x56 in total: kit image 256x56 plus tier slot image 76x56. Icon 32x32 at (12,12), name at x=56 in white with a `#404040` 2px/2px shadow, the badge sits in the slot right-aligned ending at x=64 (x=320 overall), y=16.
- **Icons:** own 16x16 pixel art (Minecraft item style), rendered at 32x32 with `shape-rendering="crispEdges"`. No external logos or images (e.g. skillicons) — SVG-as-image can't load them anyway.
- **SVG only, self-contained:** no inline `<svg>` in the README (GitHub strips it), no external resources inside the SVGs.
