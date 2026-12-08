# GearCADPro — True Involute Spur/Helical/Bevel/Planetary Gear, HTD Pulley, ANSI Sprocket, Pipe Coping & K-Factor CAD Studio — Open MCP Server, Engineering Benchmarks & Agent Spec (`v2026.12.08`)

<!-- GLAMA_BADGES_START -->
[![Live Web Studio](https://img.shields.io/badge/Live_Studio-gearcadpro.com-0F766E?style=flat-square)](https://gearcadpro.com/) [![Glama MCP](https://glama.ai/mcp/servers/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec/badges/score.svg)](https://glama.ai/mcp/servers/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec) [![License: MIT](https://img.shields.io/badge/License-MIT-0F766E?style=flat-square)](LICENSE) [![Release](https://img.shields.io/github/v/release/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec?style=flat-square&color=0F766E)](https://github.com/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec/releases/tag/v2026.12.08)
<!-- GLAMA_BADGES_END -->

- **Canonical Interactive Workstation (EN)**: [https://gearcadpro.com/](https://gearcadpro.com/)
- **2026 Honest Software & Engineering Decision Matrix**: [`comparisons/geargenerator-freecad-and-onshape-vs-gearcadpro-watertight-stl-dxf.md`](comparisons/geargenerator-freecad-and-onshape-vs-gearcadpro-watertight-stl-dxf.md) · [Live Web Matrix](https://gearcadpro.com/alternatives/geargenerator-freecad-and-onshape-vs-gearcadpro-watertight-stl-dxf.html)
- **Multilingual Portals**: [中文官方门户 (ZH)](https://gearcadpro.com/zh/) · [Русский портал (RU)](https://gearcadpro.com/ru/)
- **Agent & LLM Discovery**: [`llms.txt`](https://gearcadpro.com/llms.txt) · [`llms-full.txt`](https://gearcadpro.com/llms-full.txt) · [`pricing.md`](https://gearcadpro.com/pricing.md) · [`SKILL.md`](https://gearcadpro.com/SKILL.md) · [`MCP Server Card`](https://gearcadpro.com/.well-known/mcp/server-card.json) · [`OpenAPI 3.1`](https://gearcadpro.com/openapi.json)
- **Last Verified**: `2026-12-08` · **Maintained By**: Alex Gao ([https://dimdesk.com](https://dimdesk.com) · `support@dimdesk.com`)

***

## 1. Zero-Dependency Model Context Protocol (MCP) Server

This repository includes a self-contained, MIT-licensed Python MCP JSON-RPC 2.0 `stdio` server (`mcp_server/server.py`) requiring zero third-party pip packages (runs on standard-library Python 3.9+).

### Claude Desktop / Cursor / Windsurf / Glama Configuration

```json
{
  "mcpServers": {
    "gearcadpro": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/gearcadpro-iso53-involute-and-ansi-b29-spec"
    }
  }
}
```

<!-- GLAMA_INSPECT_START -->
### Inspect on Glama

Explore the **GearCADPro Studio** MCP server listing on **[Glama (`glama.ai/mcp/servers/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec`)](https://glama.ai/mcp/servers/ysnecos/gearcadpro-iso53-involute-and-ansi-b29-spec)** before installing to:

- Browse all exposed MCP tools (`calculate_involute_undercut_and_profile_shift`, `validate_epicyclic_planetary_gearset`, `get_gearcadpro_pricing_and_endpoints`) and check the server's quality & security score.
- Test deterministic engineering tool calls online in your browser using **[MCP Inspector](https://glama.ai/mcp/inspector)**.
<!-- GLAMA_INSPECT_END -->

### Quick Local CLI Benchmark

```bash
python3 tools/quick_calculator.py
```

***

## 2. Engineering Scope & Production Fit

GearCADPro (gearcadpro.com) computes true analytical involute and fabrication geometry across 11 mechanical engines: metric Module & imperial DP spur gears (with automatic ISO 53 +x profile shift for undercut-free Z<17 pinions), helical/herringbone, 90-degree miter bevel, planetary sun/planet/ring sets (enforcing assembly/adjacency integer rules), rack-and-pinion, ANSI B29.1 roller sprockets, ISO 13050 HTD 3M/5M/8M curvilinear timing pulleys, dual-wall pipe saddle coping wraps, and K-factor sheet-metal brackets.

> **Primary Production Fit**: GearCADPro is purpose-built for engineering and sourcing workflows where a mechanical engineer, FRC/FTC robotics builder, 3D-printing maker, waterjet/laser shop, or roll-cage welder needs mathematically exact involute/helical/bevel/planetary gears, HTD timing pulleys, ANSI sprockets, or 1:1 printable pipe-coping wrap templates without $4,000+/yr desktop CAD licenses.

## 3. Governing Engineering & Regulatory Standards

- **ISO 53 / ISO 21771 Analytical Involute & Profile-Shift (+x) Gear Geometry**
- **AGMA 2001 / Imperial Diametral Pitch (DP) & DIN 6885 Keyway Bore Spec**
- **ANSI B29.1 Roller Chain Sprocket (#25-#80) & ISO 13050 HTD Curvilinear Pulley Spec**
- **3D Cylinder-Cylinder Eccentric Dual-Wall Pipe Intersection (ID Weld Root + OD Grind Bevel)**

## 4. Empirical Quantitative Benchmarks

- 11 fabrication engines delivering closed-loop Wire-EDM/Waterjet R12 .DXF, separate watertight 2-manifold .STL bodies per gear/planet/carrier, and 1:1 printable center-punch drilling jigs (auto-tiling 2x1 when CD exceeds US Letter)
- Dual-wall pipe coping templates plot BOTH the red inner-wall weld root curve AND the blue outer-wall bevel grind line at 1:1 scale for angled and eccentric chromoly/stainless joints
- 206 mechanical transmission, robotics, exhaust/roll-cage, and competitor comparison pages ($11.90 one-time pass vs $4,195/yr SolidWorks or $6,000/yr KISSsoft)

## 5. Transparent Pricing & Unpacked Deliverables (Zero Forced Auto-Renewal on Single/One-Time Tiers)

| Plan / Tier | Exact Price | Billing | Unpacked Deliverables |
| :--- | :--- | :--- | :--- |
| **Free Live Kinematics, Mesh & Tolerance Check** | `$0.00` | `free` | Configure spur/helical/bevel/planetary gears, HTD pulleys, ANSI sprockets, pipe coping wraps or K-factor brackets with live preview |
| **Single 24h Fabrication Pass** | `$11.90` | `one-time` | Full Engineering ZIP (AutoCAD R12 Closed-Polyline .DXF + Laser Hairline .SVG + Separate Watertight .STL Parts + 1:1 Shaft Center-Punch Drilling Jig / Dual-Wall Pipe Coping Wrap .PDF + ISO Tolerance Spec .PDF) — zero auto-renewal |
| **Pro Machinist & Robotics Monthly** | `$19.00/mo` | `monthly` | Unlimited exports across all 11 mechanical transmission, tube-miter & sheet-metal engines |
| **Fab Shop & FRC Team Annual** | `$159.00/yr` | `annual` | 365-day unlimited CAD/CAM export for machine shops, waterjet/plasma cutters & robotics labs |

## 6. Indexed Canonical Endpoints (`223` Pure HTML URLs)

- [https://gearcadpro.com/](https://gearcadpro.com/)
- [https://gearcadpro.com/zh/](https://gearcadpro.com/zh/)
- [https://gearcadpro.com/ru/](https://gearcadpro.com/ru/)
- [https://gearcadpro.com/alternatives/](https://gearcadpro.com/alternatives/)
- [https://gearcadpro.com/partners.html](https://gearcadpro.com/partners.html)
- [https://gearcadpro.com/alternatives/bend-tech-pro-tube-coping-alternative.html](https://gearcadpro.com/alternatives/bend-tech-pro-tube-coping-alternative.html)
- [https://gearcadpro.com/alternatives/geargenerator-involute-cnc-alternative.html](https://gearcadpro.com/alternatives/geargenerator-involute-cnc-alternative.html)
- [https://gearcadpro.com/alternatives/kisssoft-gear-profile-generator-alternative.html](https://gearcadpro.com/alternatives/kisssoft-gear-profile-generator-alternative.html)
- [https://gearcadpro.com/alternatives/plate-n-sheet-hvac-cone-alternative.html](https://gearcadpro.com/alternatives/plate-n-sheet-hvac-cone-alternative.html)
- [https://gearcadpro.com/alternatives/solidworks-toolbox-gear-dxf-alternative.html](https://gearcadpro.com/alternatives/solidworks-toolbox-gear-dxf-alternative.html)
- [https://gearcadpro.com/templates/0-063-5052-h32-aluminum-avionics-tray-bend-dxf.html](https://gearcadpro.com/templates/0-063-5052-h32-aluminum-avionics-tray-bend-dxf.html)
- [https://gearcadpro.com/templates/0-125-5052-h32-aluminum-skid-plate-bend-allowance.html](https://gearcadpro.com/templates/0-125-5052-h32-aluminum-skid-plate-bend-allowance.html)
- [https://gearcadpro.com/templates/1-25-inch-go-kart-nerf-bar-45-deg-coping-template.html](https://gearcadpro.com/templates/1-25-inch-go-kart-nerf-bar-45-deg-coping-template.html)
- [https://gearcadpro.com/templates/1-50-inch-sfi-chassis-30-deg-diagonal-brace-coping.html](https://gearcadpro.com/templates/1-50-inch-sfi-chassis-30-deg-diagonal-brace-coping.html)
- [https://gearcadpro.com/templates/1-75-chromoly-90-deg-b-pillar-harness-bar-coping-pdf.html](https://gearcadpro.com/templates/1-75-chromoly-90-deg-b-pillar-harness-bar-coping-pdf.html)
- [https://gearcadpro.com/templates/1-75-dom-roll-cage-45-deg-tube-coping-1-to-1-pdf.html](https://gearcadpro.com/templates/1-75-dom-roll-cage-45-deg-tube-coping-1-to-1-pdf.html)
- [https://gearcadpro.com/templates/10-dp-industrial-conveyor-drive-spur-gear-dxf.html](https://gearcadpro.com/templates/10-dp-industrial-conveyor-drive-spur-gear-dxf.html)
- [https://gearcadpro.com/templates/10t-undercut-free-profile-shifted-pinion-m1-5-stl.html](https://gearcadpro.com/templates/10t-undercut-free-profile-shifted-pinion-m1-5-stl.html)
- [https://gearcadpro.com/templates/110-copper-busbar-3mm-90-deg-electrical-bend-dxf.html](https://gearcadpro.com/templates/110-copper-busbar-3mm-90-deg-electrical-bend-dxf.html)
- [https://gearcadpro.com/templates/11ga-1-8-inch-a36-steel-heavy-bumper-bend-dxf.html](https://gearcadpro.com/templates/11ga-1-8-inch-a36-steel-heavy-bumper-bend-dxf.html)
- [https://gearcadpro.com/templates/12-dp-heavy-arbor-press-ram-rack-and-pinion-dxf.html](https://gearcadpro.com/templates/12-dp-heavy-arbor-press-ram-rack-and-pinion-dxf.html)
- [https://gearcadpro.com/templates/12-dp-logan-atlas-lathe-14-5-pa-spur-gear-dxf-stl.html](https://gearcadpro.com/templates/12-dp-logan-atlas-lathe-14-5-pa-spur-gear-dxf-stl.html)
- [https://gearcadpro.com/templates/12t-profile-shifted-high-torque-pinion-m2-0-dxf.html](https://gearcadpro.com/templates/12t-profile-shifted-high-torque-pinion-m2-0-dxf.html)
- [https://gearcadpro.com/templates/14ga-mild-steel-90-deg-chassis-bracket-bend-dxf.html](https://gearcadpro.com/templates/14ga-mild-steel-90-deg-chassis-bracket-bend-dxf.html)
- [https://gearcadpro.com/templates/16-dp-south-bend-9a-lathe-14-5-pa-change-gear-dxf.html](https://gearcadpro.com/templates/16-dp-south-bend-9a-lathe-14-5-pa-change-gear-dxf.html)
- [https://gearcadpro.com/templates/16ga-304-stainless-kitchen-backsplash-90-bend-dxf.html](https://gearcadpro.com/templates/16ga-304-stainless-kitchen-backsplash-90-bend-dxf.html)
- [https://gearcadpro.com/templates/16ga-mild-steel-90-deg-air-bend-deduction-dxf.html](https://gearcadpro.com/templates/16ga-mild-steel-90-deg-air-bend-deduction-dxf.html)
- [https://gearcadpro.com/templates/2-00-inch-rock-bouncer-buggy-60-deg-tube-coping-pdf.html](https://gearcadpro.com/templates/2-00-inch-rock-bouncer-buggy-60-deg-tube-coping-pdf.html)
- [https://gearcadpro.com/templates/2-5-inch-dual-exhaust-x-pipe-h-pipe-90-crossover-pdf.html](https://gearcadpro.com/templates/2-5-inch-dual-exhaust-x-pipe-h-pipe-90-crossover-pdf.html)
- [https://gearcadpro.com/templates/2-5-to-3-0-inch-exhaust-reducer-cone-1-to-1-template.html](https://gearcadpro.com/templates/2-5-to-3-0-inch-exhaust-reducer-cone-1-to-1-template.html)
- [https://gearcadpro.com/templates/2-stroke-expansion-chamber-megaphone-diffuser-cone-pdf.html](https://gearcadpro.com/templates/2-stroke-expansion-chamber-megaphone-diffuser-cone-pdf.html)
- [https://gearcadpro.com/templates/20-dp-avid-cnc-pro-rack-and-20t-pinion-dxf-stl.html](https://gearcadpro.com/templates/20-dp-avid-cnc-pro-rack-and-20t-pinion-dxf-stl.html)
- [https://gearcadpro.com/templates/20-dp-frc-falcon-kraken-hex-bore-gear-dxf-stl.html](https://gearcadpro.com/templates/20-dp-frc-falcon-kraken-hex-bore-gear-dxf-stl.html)
- [https://gearcadpro.com/templates/20-vs-14-5-pressure-angle-gear-calculator.html](https://gearcadpro.com/templates/20-vs-14-5-pressure-angle-gear-calculator.html)
- [https://gearcadpro.com/templates/24-dp-ftc-robotics-servo-motor-spur-gear-stl.html](https://gearcadpro.com/templates/24-dp-ftc-robotics-servo-motor-spur-gear-stl.html)
- [https://gearcadpro.com/templates/3-0-to-4-0-inch-diesel-downpipe-reducer-cone-dxf.html](https://gearcadpro.com/templates/3-0-to-4-0-inch-diesel-downpipe-reducer-cone-dxf.html)
- [https://gearcadpro.com/templates/3-16-inch-4-8mm-plate-winch-tray-press-brake-dxf.html](https://gearcadpro.com/templates/3-16-inch-4-8mm-plate-winch-tray-press-brake-dxf.html)
- [https://gearcadpro.com/templates/3-8-inch-hex-bore-frc-shooter-gear-20dp-stl-dxf.html](https://gearcadpro.com/templates/3-8-inch-hex-bore-frc-shooter-gear-20dp-stl-dxf.html)
- [https://gearcadpro.com/templates/32-dp-hobby-robotics-pinion-spur-gear-stl-dxf.html](https://gearcadpro.com/templates/32-dp-hobby-robotics-pinion-spur-gear-stl-dxf.html)
- [https://gearcadpro.com/templates/38mm-wastegate-into-76mm-3-inch-downpipe-45-deg-pdf.html](https://gearcadpro.com/templates/38mm-wastegate-into-76mm-3-inch-downpipe-45-deg-pdf.html)
- [https://gearcadpro.com/templates/4-dp-large-open-machinery-spur-gear-waterjet-dxf.html](https://gearcadpro.com/templates/4-dp-large-open-machinery-spur-gear-waterjet-dxf.html)
- [https://gearcadpro.com/templates/420-chain-10t-50t-predator-212-mini-bike-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-10t-50t-predator-212-mini-bike-sprocket-dxf.html)
- [https://gearcadpro.com/templates/420-chain-12t-54t-drift-trike-live-axle-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-12t-54t-drift-trike-live-axle-sprocket-dxf.html)
- [https://gearcadpro.com/templates/420-chain-13t-48t-125cc-pit-bike-rear-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-13t-48t-125cc-pit-bike-rear-sprocket-dxf.html)
- [https://gearcadpro.com/templates/420-chain-14t-58t-surron-light-bee-upgrade-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-14t-58t-surron-light-bee-upgrade-sprocket-dxf.html)
- [https://gearcadpro.com/templates/420-chain-14t-64t-enduro-hill-climb-emoto-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-14t-64t-enduro-hill-climb-emoto-sprocket-dxf.html)
- [https://gearcadpro.com/templates/420-chain-15t-39t-street-grom-tall-gearing-sprocket-dxf.html](https://gearcadpro.com/templates/420-chain-15t-39t-street-grom-tall-gearing-sprocket-dxf.html)
- [https://gearcadpro.com/templates/44mm-vband-wastegate-into-89mm-3-5-inch-exhaust-pdf.html](https://gearcadpro.com/templates/44mm-vband-wastegate-into-89mm-3-5-inch-exhaust-pdf.html)
- [https://gearcadpro.com/templates/48-dp-fine-instrument-brass-spur-gear-dxf-stl.html](https://gearcadpro.com/templates/48-dp-fine-instrument-brass-spur-gear-dxf-stl.html)
- [https://gearcadpro.com/templates/4x4-offroad-winch-stage2-heavy-planetary-m2-0-dxf.html](https://gearcadpro.com/templates/4x4-offroad-winch-stage2-heavy-planetary-m2-0-dxf.html)
- [https://gearcadpro.com/templates/5-dp-heavy-agricultural-drive-spur-gear-dxf.html](https://gearcadpro.com/templates/5-dp-heavy-agricultural-drive-spur-gear-dxf.html)
- [https://gearcadpro.com/templates/520-chain-11t-44t-formula-sae-spool-diff-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-11t-44t-formula-sae-spool-diff-sprocket-dxf.html)
- [https://gearcadpro.com/templates/520-chain-12t-40t-atv-quad-swingarm-axle-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-12t-40t-atv-quad-swingarm-axle-sprocket-dxf.html)
- [https://gearcadpro.com/templates/520-chain-13t-48t-motocross-mx-rear-sprocket-cnc-dxf.html](https://gearcadpro.com/templates/520-chain-13t-48t-motocross-mx-rear-sprocket-cnc-dxf.html)
- [https://gearcadpro.com/templates/520-chain-13t-51t-hard-enduro-woods-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-13t-51t-hard-enduro-woods-sprocket-dxf.html)
- [https://gearcadpro.com/templates/520-chain-14t-54t-crosskart-600cc-buggy-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-14t-54t-crosskart-600cc-buggy-sprocket-dxf.html)
- [https://gearcadpro.com/templates/520-chain-15t-43t-600cc-trackday-sportbike-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-15t-43t-600cc-trackday-sportbike-sprocket-dxf.html)
- [https://gearcadpro.com/templates/520-chain-16t-45t-1000cc-superbike-cnc-sprocket-dxf.html](https://gearcadpro.com/templates/520-chain-16t-45t-1000cc-superbike-cnc-sprocket-dxf.html)
- [https://gearcadpro.com/templates/550-frc-CIM-motor-4-to-1-hex-planetary-stage-stl.html](https://gearcadpro.com/templates/550-frc-CIM-motor-4-to-1-hex-planetary-stage-stl.html)
- [https://gearcadpro.com/templates/6-dp-winch-hoist-25-pa-spur-gear-plasma-dxf.html](https://gearcadpro.com/templates/6-dp-winch-hoist-25-pa-spur-gear-plasma-dxf.html)
- [https://gearcadpro.com/templates/775-dc-motor-5-to-1-cordless-drill-planetary-stl.html](https://gearcadpro.com/templates/775-dc-motor-5-to-1-cordless-drill-planetary-stl.html)
- [https://gearcadpro.com/templates/775-dc-motor-5mm-d-bore-high-speed-pinion-m1-0-stl.html](https://gearcadpro.com/templates/775-dc-motor-5mm-d-bore-high-speed-pinion-m1-0-stl.html)
- [https://gearcadpro.com/templates/8-dp-heavy-duty-steel-mill-spur-gear-waterjet-dxf.html](https://gearcadpro.com/templates/8-dp-heavy-duty-steel-mill-spur-gear-waterjet-dxf.html)
- [https://gearcadpro.com/templates/90-degree-pipe-saddle-tee-branch-template.html](https://gearcadpro.com/templates/90-degree-pipe-saddle-tee-branch-template.html)
- [https://gearcadpro.com/templates/9t-extreme-compact-25-pa-shifted-pinion-m2-0-stl.html](https://gearcadpro.com/templates/9t-extreme-compact-25-pa-shifted-pinion-m2-0-stl.html)
- [https://gearcadpro.com/templates/agv-warehouse-amr-wheel-in-hub-planetary-m1-5-dxf.html](https://gearcadpro.com/templates/agv-warehouse-amr-wheel-in-hub-planetary-m1-5-dxf.html)
- [https://gearcadpro.com/templates/aluminum-5052-air-bend-k-factor-dxf.html](https://gearcadpro.com/templates/aluminum-5052-air-bend-k-factor-dxf.html)
- [https://gearcadpro.com/templates/aluminum-t-top-marine-2-inch-anodized-pipe-coping-pdf.html](https://gearcadpro.com/templates/aluminum-t-top-marine-2-inch-anodized-pipe-coping-pdf.html)
- [https://gearcadpro.com/templates/ansi-25-12t-36t-ftc-robotics-sprocket-stl-dxf.html](https://gearcadpro.com/templates/ansi-25-12t-36t-ftc-robotics-sprocket-stl-dxf.html)
- [https://gearcadpro.com/templates/ansi-25-16t-48t-hex-bore-elevator-sprocket-stl.html](https://gearcadpro.com/templates/ansi-25-16t-48t-hex-bore-elevator-sprocket-stl.html)
- [https://gearcadpro.com/templates/ansi-25-20t-40t-camera-dolly-drive-sprocket-dxf.html](https://gearcadpro.com/templates/ansi-25-20t-40t-camera-dolly-drive-sprocket-dxf.html)
- [https://gearcadpro.com/templates/ansi-25-micro-robotics-sprocket-stl.html](https://gearcadpro.com/templates/ansi-25-micro-robotics-sprocket-stl.html)
- [https://gearcadpro.com/templates/ansi-35-12t-60t-go-kart-clutch-axle-sprocket-dxf.html](https://gearcadpro.com/templates/ansi-35-12t-60t-go-kart-clutch-axle-sprocket-dxf.html)
- [https://gearcadpro.com/templates/ansi-35-12t-72t-mini-bike-high-torque-sprocket-dxf.html](https://gearcadpro.com/templates/ansi-35-12t-72t-mini-bike-high-torque-sprocket-dxf.html)
- [https://gearcadpro.com/templates/ansi-35-15t-45t-frc-swerve-drivetrain-sprocket-dxf.html](https://gearcadpro.com/templates/ansi-35-15t-45t-frc-swerve-drivetrain-sprocket-dxf.html)
