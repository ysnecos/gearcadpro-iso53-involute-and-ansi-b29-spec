#!/usr/bin/env python3
"""
GearCADPro Studio (gearcadpro.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.gearcadpro"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "calculate_involute_undercut_and_profile_shift",
        "description": "Calculate DIN 867 / ISO 53 minimum undercut-free tooth count and required positive profile-shift coefficient (x) for compact pinions.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "module_mm": {"type": "number", "default": 2.0},
                "teeth_z": {"type": "integer"},
                "pressure_angle_deg": {"type": "number", "default": 20.0},
                "helix_angle_deg": {"type": "number", "default": 0.0}
            },
            "required": ["teeth_z"]
        }
    },
    {
        "name": "validate_epicyclic_planetary_gearset",
        "description": "Validate coaxial center-distance condition, integer symmetric assembly rule ((Zs + Zr) / N_planets), and fixed-ring transmission ratio for a planetary gear stage.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "sun_teeth_zs": {"type": "integer"},
                "planet_teeth_zp": {"type": "integer"},
                "num_planets": {"type": "integer", "default": 3},
                "module_mm": {"type": "number", "default": 1.5}
            },
            "required": ["sun_teeth_zs", "planet_teeth_zp"]
        }
    },
    {
        "name": "get_gearcadpro_pricing_and_endpoints",
        "description": "Return verified December 2026 GearCADPro Studio pricing tiers, 11 mechanical CAD engines, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

def handle_tool(name, args):
    if name == "calculate_involute_undercut_and_profile_shift":
        m = float(args.get("module_mm", 2.0))
        z = int(args["teeth_z"])
        alpha = math.radians(float(args.get("pressure_angle_deg", 20.0)))
        beta = math.radians(float(args.get("helix_angle_deg", 0.0)))
        z_eq = z / (math.cos(beta) ** 3)
        z_min = 2.0 / (math.sin(alpha) ** 2)
        x_min = round(max(0.0, 1.0 - (z_eq * (math.sin(alpha) ** 2)) / 2.0), 4)
        pitch_d = round((m * z) / math.cos(beta), 3)
        return {
            "teeth_z": z,
            "minimum_undercut_free_teeth_at_pa": round(z_min, 2),
            "undercut_risk_without_shift": z_eq < z_min,
            "recommended_profile_shift_x": x_min,
            "pitch_diameter_mm": pitch_d,
            "outside_diameter_with_shift_mm": round(pitch_d + 2.0 * m * (1.0 + x_min), 3),
            "studio_url": "https://gearcadpro.com/?utm_source=mcp_server"
        }
    if name == "validate_epicyclic_planetary_gearset":
        zs = int(args["sun_teeth_zs"])
        zp = int(args["planet_teeth_zp"])
        np = int(args.get("num_planets", 3))
        m = float(args.get("module_mm", 1.5))
        zr = zs + 2 * zp
        sym_ok = ((zs + zr) % np == 0)
        return {
            "sun_zs": zs,
            "planet_zp": zp,
            "computed_ring_zr": zr,
            "num_planets": np,
            "symmetric_assembly_valid": sym_ok,
            "carrier_pin_orbit_diameter_mm": round(m * (zs + zp), 3),
            "fixed_ring_reduction_ratio": f"{round(1.0 + zr / zs, 4)}:1",
            "studio_url": "https://gearcadpro.com/"
        }
    if name == "get_gearcadpro_pricing_and_endpoints":
        return {
            "studio": "https://gearcadpro.com/",
            "mechanical_engines_count": 11,
            "pricing_manifest": "https://gearcadpro.com/pricing.md",
            "decision_matrix": "https://gearcadpro.com/alternatives/geargenerator-freecad-and-onshape-vs-gearcadpro-watertight-stl-dxf.md",
            "tiers_usd": {"free_kinematics_check": 0.0, "single_24h_fabrication_pass_one_time": 11.90, "pro_monthly": 19.00, "fab_shop_annual": 159.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
