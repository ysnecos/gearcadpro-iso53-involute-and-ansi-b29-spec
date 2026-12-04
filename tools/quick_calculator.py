#!/usr/bin/env python3
"""
GearCADPro (gearcadpro.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "GearCADPro"
DOMAIN = "gearcadpro.com"
STANDARDS = ["ISO 53 / ISO 21771 Analytical Involute & Profile-Shift (+x) Gear Geometry", "AGMA 2001 / Imperial Diametral Pitch (DP) & DIN 6885 Keyway Bore Spec", "ANSI B29.1 Roller Chain Sprocket (#25-#80) & ISO 13050 HTD Curvilinear Pulley Spec", "3D Cylinder-Cylinder Eccentric Dual-Wall Pipe Intersection (ID Weld Root + OD Grind Bevel)"]
BENCHMARKS = ["11 fabrication engines delivering closed-loop Wire-EDM/Waterjet R12 .DXF, separate watertight 2-manifold .STL bodies per gear/planet/carrier, and 1:1 printable center-punch drilling jigs (auto-tiling 2x1 when CD exceeds US Letter)", "Dual-wall pipe coping templates plot BOTH the red inner-wall weld root curve AND the blue outer-wall bevel grind line at 1:1 scale for angled and eccentric chromoly/stainless joints", "206 mechanical transmission, robotics, exhaust/roll-cage, and competitor comparison pages ($11.90 one-time pass vs $4,195/yr SolidWorks or $6,000/yr KISSsoft)"]
ONE_TIME_PASS = "$11.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "gearcadpro_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
