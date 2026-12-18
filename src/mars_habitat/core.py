"""ARA 1430 Mars Habitat Designer — sizing core (stdlib only)."""
import math

RATES = {"water": 4.0, "o2": 0.84, "food": 1.8}  # net kg per person per day
DEMO_INPUT = {"crew": 6, "days": 500, "radius_m": 10, "shield_m": 2,
              "isru_water": 22, "isru_o2": 5, "solar_kw": 80}

def _check(name, value, lo, hi):
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not (lo <= value <= hi):
        raise ValueError(f"{name} must be between {lo} and {hi}")

def design(inp):
    crew, days = inp.get("crew"), inp.get("days")
    radius, shield = inp.get("radius_m"), inp.get("shield_m")
    isru_w, isru_o, solar = inp.get("isru_water"), inp.get("isru_o2"), inp.get("solar_kw")
    _check("crew", crew, 1, 24); _check("days", days, 30, 1500)
    _check("radius_m", radius, 3, 30); _check("shield_m", shield, 0, 5)
    _check("isru_water", isru_w, 0, 200); _check("isru_o2", isru_o, 0, 60)
    _check("solar_kw", solar, 0, 300)
    floor = math.pi * radius ** 2
    volume = 2.0 / 3.0 * math.pi * radius ** 3
    need = {k: crew * days * r / 1000.0 for k, r in RATES.items()}  # tonnes
    made_w, made_o = isru_w * days / 1000.0, isru_o * days / 1000.0
    cov_w = min(100.0, 100.0 * made_w / need["water"]) if need["water"] else 100.0
    cov_o = min(100.0, 100.0 * made_o / need["o2"]) if need["o2"] else 100.0
    coverage = min(cov_w, cov_o)
    stored = max(0.0, need["water"] - made_w) + max(0.0, need["o2"] - made_o) + need["food"]
    power = 2.5 * crew + 0.35 * isru_w + 1.2 * isru_o + 0.04 * floor
    dose = 100.0 * math.exp(-shield / 1.5)
    area_pp = floor / crew
    if coverage >= 90 and area_pp >= 25 and solar >= power:
        verdict = "v_ready"
    elif coverage >= 55 and area_pp >= 12:
        verdict = "v_partial"
    else:
        verdict = "v_gap"
    metrics = {"floor_area": round(floor), "volume": round(volume),
               "area_pp": round(area_pp, 1), "water_t": round(need["water"], 1),
               "o2_t": round(need["o2"], 1), "food_t": round(need["food"], 1),
               "coverage": round(coverage), "stored_t": round(stored, 1),
               "power_kw": round(power), "dose": round(dose)}
    rows = [
        {"label": "Water: need / ISRU", "value": f"{need['water']:.1f} t / {made_w:.1f} t"},
        {"label": "Oxygen: need / ISRU", "value": f"{need['o2']:.1f} t / {made_o:.1f} t"},
        {"label": "Food (all stored)", "value": f"{need['food']:.1f} t"},
        {"label": "Solar available / needed", "value": f"{solar:g} kW / {power:.0f} kW"},
    ]
    return {"metrics": metrics, "verdict": verdict, "rows": rows,
            "need": need, "made": {"water": made_w, "o2": made_o}}

def demo():
    return design(dict(DEMO_INPUT))

def grafico_svg(result=None):
    r = result or demo()
    pairs = [("Water need", r["need"]["water"], "#fb7185"),
             ("Water ISRU", r["made"]["water"], "#f59e0b"),
             ("Oxygen need", r["need"]["o2"], "#38bdf8"),
             ("Oxygen ISRU", r["made"]["o2"], "#34d399"),
             ("Food stored", r["need"]["food"], "#a78bfa")]
    top = max(v for _, v, _ in pairs) or 1
    bars = ""
    for i, (label, v, color) in enumerate(pairs):
        y = 60 + i * 62; w = 520 * v / top
        bars += (f'<text x="24" y="{y + 22}" fill="#e2e8f0" font="600 15px system-ui">{label}</text>'
                 f'<rect x="170" y="{y}" width="{w:.1f}" height="30" rx="9" fill="{color}"/>'
                 f'<text x="{178 + w:.1f}" y="{y + 22}" fill="#f1f5f9" font="700 15px system-ui">{v:.1f} t</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 400">'
            '<rect width="860" height="400" rx="24" fill="#0b0f16"/>'
            '<text x="24" y="38" fill="#f1f5f9" font="700 21px system-ui">ARA 1430 — consumables vs ISRU (demo, tonnes)</text>'
            + bars + "</svg>\n")
