"""CLI for ARA 1430."""
import json, sys
from .core import design, demo, grafico_svg, DEMO_INPUT
from .server import serve

VERSION = "ara1430 1.0.0"

def _print(r, inp):
    m = r["metrics"]
    print("ARA 1430 — Mars Habitat Designer (demo, 2026-12-18)" if inp is DEMO_INPUT
          else "ARA 1430 — Mars Habitat Designer")
    print(f"crew {inp['crew']:g} · {inp['days']:g} days · dome r={inp['radius_m']:g} m · shield {inp['shield_m']:g} m")
    for row in r["rows"]:
        print(f"- {row['label']:<28} {row['value']}")
    print(f"floor {m['floor_area']} m2 · volume {m['volume']} m3 · {m['area_pp']} m2/person · "
          f"ISRU coverage {m['coverage']}% · stored {m['stored_t']} t · power {m['power_kw']} kW · dose factor {m['dose']}%")
    print("verdict:", r["verdict"].replace("v_", ""))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: ara1430 demo | design <file.json> | grafico [out.svg] | serve | --version")
        return 0
    cmd = argv[0]
    try:
        if cmd == "--version":
            print(VERSION)
        elif cmd == "demo":
            _print(demo(), DEMO_INPUT)
        elif cmd == "design":
            with open(argv[1], encoding="utf-8") as f:
                inp = json.load(f)
            _print(design(inp), inp)
        elif cmd == "grafico":
            out = argv[1] if len(argv) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(grafico_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("unknown command:", cmd); return 2
    except (ValueError, KeyError, IndexError, OSError) as e:
        print("error:", e); return 1
    return 0
