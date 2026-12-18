"""Trilingual page for ARA 1430 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1430 — Mars Habitat Designer</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#4c0519,transparent),radial-gradient(820px 520px at 112% 112%,#4c0519,transparent),#07090f;color:#f1f5f9}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.15);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e2e8f0;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fb7185,#f59e0b);color:#0b0f16}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;letter-spacing:-.02em}.sub{color:#cbd5e1;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.2fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
h2{margin:2px 0 14px;font-size:19px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:12px}
.kpi{background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.11);border-radius:20px;padding:14px;min-width:0}
.kpi b{font-size:clamp(20px,3vw,29px);display:block;color:#fb7185;overflow-wrap:anywhere}
.kpi span{color:#a8b6c8;font-size:11px;text-transform:uppercase;letter-spacing:.07em}
.fld{display:block;margin:13px 0}.fld>span:first-child{display:block;color:#cbd5e1;font-size:13px;margin-bottom:6px}
.fldrow{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
input[type=range]{flex:1 1 150px;accent-color:#fb7185;min-width:120px}
input[type=number]{width:104px;border-radius:12px;border:1px solid rgba(255,255,255,.2);background:#0b101c;color:#f1f5f9;padding:9px 10px}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#fb7185,#f59e0b);color:#0b0f16;cursor:pointer;margin:10px 8px 0 0}
.btn.ghost{background:rgba(255,255,255,.09);color:#f1f5f9;border:1px solid rgba(255,255,255,.2)}
.verdict{margin-top:16px;padding:15px 18px;border-radius:18px;background:linear-gradient(90deg,#4c0519,rgba(255,255,255,.05));border:1px solid #fb7185;line-height:1.5}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.055);margin-top:8px}
.note{color:#9fb0c3;font-size:14px;line-height:1.55;margin-top:16px}

</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1430</strong></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="hero"></h2>
<svg viewBox="0 0 640 380" style="width:100%;height:auto" role="img">
<rect x="0" y="318" width="640" height="62" fill="#7f1d1d" opacity=".55"/>
<path d="M90 318 A230 230 0 0 1 550 318" fill="rgba(251,113,133,.10)" stroke="#fb7185" stroke-width="7"/>
<path d="M140 318 A180 180 0 0 1 500 318" fill="none" stroke="#fda4af" stroke-width="3" stroke-dasharray="8 7"/>
<path d="M190 318 A130 130 0 0 1 450 318" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="4 8"/>
<rect x="268" y="216" width="104" height="102" rx="12" fill="rgba(255,255,255,.07)" stroke="#f59e0b" stroke-width="4"/>
<circle cx="320" cy="256" r="17" fill="#f59e0b"/><rect x="306" y="278" width="28" height="40" rx="9" fill="#f1f5f9"/>
<rect x="150" y="252" width="66" height="66" rx="10" fill="rgba(52,211,153,.16)" stroke="#34d399" stroke-width="3"/>
<rect x="424" y="252" width="66" height="66" rx="10" fill="rgba(56,189,248,.16)" stroke="#38bdf8" stroke-width="3"/>
<circle cx="560" cy="58" r="17" fill="#e2e8f0"/><circle cx="86" cy="80" r="4" fill="#cbd5e1"/><circle cx="150" cy="46" r="3" fill="#cbd5e1"/>
<text x="320" y="352" text-anchor="middle" fill="#fecdd3" font="600 15px system-ui">regolith shield · ISRU · greenhouse</text></svg>
<p class="note" data-i18n="herohint"></p></section>
<section class="card"><h2 data-i18n="controls"></h2>
<label class="fld"><span data-i18n="f_crew"></span><span class="fldrow"><input type="range" id="r_crew" min="1" max="24" step="1" value="6"><input type="number" id="n_crew" min="1" max="24" step="1" value="6"></span></label>
<label class="fld"><span data-i18n="f_days"></span><span class="fldrow"><input type="range" id="r_days" min="30" max="1500" step="10" value="500"><input type="number" id="n_days" min="30" max="1500" step="10" value="500"></span></label>
<label class="fld"><span data-i18n="f_radius_m"></span><span class="fldrow"><input type="range" id="r_radius_m" min="3" max="30" step="0.5" value="10"><input type="number" id="n_radius_m" min="3" max="30" step="0.5" value="10"></span></label>
<label class="fld"><span data-i18n="f_shield_m"></span><span class="fldrow"><input type="range" id="r_shield_m" min="0" max="5" step="0.1" value="2"><input type="number" id="n_shield_m" min="0" max="5" step="0.1" value="2"></span></label>
<label class="fld"><span data-i18n="f_isru_water"></span><span class="fldrow"><input type="range" id="r_isru_water" min="0" max="200" step="1" value="22"><input type="number" id="n_isru_water" min="0" max="200" step="1" value="22"></span></label>
<label class="fld"><span data-i18n="f_isru_o2"></span><span class="fldrow"><input type="range" id="r_isru_o2" min="0" max="60" step="0.5" value="5"><input type="number" id="n_isru_o2" min="0" max="60" step="0.5" value="5"></span></label>
<label class="fld"><span data-i18n="f_solar_kw"></span><span class="fldrow"><input type="range" id="r_solar_kw" min="0" max="300" step="5" value="80"><input type="number" id="n_solar_kw" min="0" max="300" step="5" value="80"></span></label>

<button class="btn" id="run" data-i18n="run"></button><button class="btn ghost" id="demobtn" data-i18n="demobtn"></button>
<p id="msg" class="note"></p></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="results"></h2>
<div class="kpis">
<div class="kpi"><span data-i18n="m_floor_area"></span><b id="k_floor_area">–</b></div>
<div class="kpi"><span data-i18n="m_volume"></span><b id="k_volume">–</b></div>
<div class="kpi"><span data-i18n="m_area_pp"></span><b id="k_area_pp">–</b></div>
<div class="kpi"><span data-i18n="m_water_t"></span><b id="k_water_t">–</b></div>
<div class="kpi"><span data-i18n="m_o2_t"></span><b id="k_o2_t">–</b></div>
<div class="kpi"><span data-i18n="m_food_t"></span><b id="k_food_t">–</b></div>
<div class="kpi"><span data-i18n="m_coverage"></span><b id="k_coverage">–</b></div>
<div class="kpi"><span data-i18n="m_stored_t"></span><b id="k_stored_t">–</b></div>
<div class="kpi"><span data-i18n="m_power_kw"></span><b id="k_power_kw">–</b></div>
<div class="kpi"><span data-i18n="m_dose"></span><b id="k_dose">–</b></div>
</div>
<div class="verdict" id="verdict"></div>
<h2 style="margin-top:20px" data-i18n="rows"></h2><div id="rows"></div></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={"en": {"title": "Mars Habitat Designer", "subtitle": "Size a pressurized Mars dome: floor area, air volume, water, oxygen and food for the crew, ISRU coverage, stored mass, power and regolith shielding — private and offline.", "hero": "Habitat dome cutaway", "herohint": "The dashed arcs are regolith shielding layers; side modules are the greenhouse and the ISRU plant. Move the controls and recompute.", "controls": "Mission and dome", "run": "Design habitat", "demobtn": "Load demo", "results": "Habitat sizing", "rows": "Mass balance rows", "ok": "Habitat updated.", "err": "Invalid values — check the ranges.", "f_crew": "Crew (people)", "f_days": "Surface stay (days)", "f_radius_m": "Dome radius (m)", "f_shield_m": "Regolith shield (m)", "f_isru_water": "ISRU water (kg/day)", "f_isru_o2": "ISRU oxygen (kg/day)", "f_solar_kw": "Solar power available (kW)", "m_floor_area": "Floor area m²", "m_volume": "Volume m³", "m_area_pp": "Area per person m²", "m_water_t": "Water need t", "m_o2_t": "Oxygen need t", "m_food_t": "Food need t", "m_coverage": "ISRU coverage %", "m_stored_t": "Stored mass t", "m_power_kw": "Power need kW", "m_dose": "Dose factor %", "v_ready": "Verdict: ISRU covers most consumables and living area is generous — a credible first sketch.", "v_partial": "Verdict: workable sketch, but stored mass or living area still hurts. Grow ISRU or the dome.", "v_gap": "Verdict: big gap — consumables or area fall short. This dome would not keep the crew alive.", "limits": "Honest limits: back-of-envelope sizing with stated per-person rates (water 4.0, oxygen 0.84, food 1.8 kg/person/day net). It is not engineering design, life-support certification or a radiation safety assessment — real habitats need professional aerospace engineering."}, "pt": {"title": "Projetista de Habitat Marciano", "subtitle": "Dimensione uma cúpula pressurizada em Marte: área, volume de ar, água, oxigênio e comida da tripulação, cobertura ISRU, massa armazenada, energia e blindagem de regolito — privado e offline.", "hero": "Corte da cúpula do habitat", "herohint": "Os arcos tracejados são camadas de blindagem de regolito; os módulos laterais são a estufa e a planta ISRU. Ajuste os controles e recalcule.", "controls": "Missão e cúpula", "run": "Projetar habitat", "demobtn": "Carregar demo", "results": "Dimensionamento do habitat", "rows": "Linhas do balanço de massa", "ok": "Habitat atualizado.", "err": "Valores inválidos — confira os intervalos.", "f_crew": "Tripulação (pessoas)", "f_days": "Estadia na superfície (dias)", "f_radius_m": "Raio da cúpula (m)", "f_shield_m": "Blindagem de regolito (m)", "f_isru_water": "Água ISRU (kg/dia)", "f_isru_o2": "Oxigênio ISRU (kg/dia)", "f_solar_kw": "Energia solar disponível (kW)", "m_floor_area": "Área do piso m²", "m_volume": "Volume m³", "m_area_pp": "Área por pessoa m²", "m_water_t": "Água necessária t", "m_o2_t": "Oxigênio necessário t", "m_food_t": "Comida necessária t", "m_coverage": "Cobertura ISRU %", "m_stored_t": "Massa armazenada t", "m_power_kw": "Energia necessária kW", "m_dose": "Fator de dose %", "v_ready": "Veredito: o ISRU cobre a maior parte dos consumíveis e a área é generosa — um primeiro esboço crível.", "v_partial": "Veredito: esboço viável, mas a massa armazenada ou a área ainda pesam. Amplie o ISRU ou a cúpula.", "v_gap": "Veredito: lacuna grande — consumíveis ou área ficam aquém. Esta cúpula não manteria a tripulação viva.", "limits": "Limites honestos: dimensionamento de guardanapo com taxas por pessoa declaradas (água 4,0, oxigênio 0,84, comida 1,8 kg/pessoa/dia líquidos). Não é projeto de engenharia, certificação de suporte de vida nem avaliação de segurança radiológica — habitats reais exigem engenharia aeroespacial profissional."}, "es": {"title": "Diseñador de Hábitat Marciano", "subtitle": "Dimensiona una cúpula presurizada en Marte: superficie, volumen de aire, agua, oxígeno y comida de la tripulación, cobertura ISRU, masa almacenada, energía y blindaje de regolito — privado y sin conexión.", "hero": "Corte de la cúpula del hábitat", "herohint": "Los arcos discontinuos son capas de blindaje de regolito; los módulos laterales son el invernadero y la planta ISRU. Ajusta los controles y recalcula.", "controls": "Misión y cúpula", "run": "Diseñar hábitat", "demobtn": "Cargar demo", "results": "Dimensionamiento del hábitat", "rows": "Filas del balance de masa", "ok": "Hábitat actualizado.", "err": "Valores no válidos — revisa los rangos.", "f_crew": "Tripulación (personas)", "f_days": "Estancia en superficie (días)", "f_radius_m": "Radio de la cúpula (m)", "f_shield_m": "Blindaje de regolito (m)", "f_isru_water": "Agua ISRU (kg/día)", "f_isru_o2": "Oxígeno ISRU (kg/día)", "f_solar_kw": "Energía solar disponible (kW)", "m_floor_area": "Superficie m²", "m_volume": "Volumen m³", "m_area_pp": "Área por persona m²", "m_water_t": "Agua necesaria t", "m_o2_t": "Oxígeno necesario t", "m_food_t": "Comida necesaria t", "m_coverage": "Cobertura ISRU %", "m_stored_t": "Masa almacenada t", "m_power_kw": "Energía necesaria kW", "m_dose": "Factor de dosis %", "v_ready": "Veredicto: el ISRU cubre la mayor parte de los consumibles y el área es generosa — un primer boceto creíble.", "v_partial": "Veredicto: boceto viable, pero la masa almacenada o el área aún pesan. Amplía el ISRU o la cúpula.", "v_gap": "Veredicto: brecha grande — los consumibles o el área se quedan cortos. Esta cúpula no mantendría viva a la tripulación.", "limits": "Límites honestos: dimensionamiento aproximado con tasas por persona declaradas (agua 4,0, oxígeno 0,84, comida 1,8 kg/persona/día netos). No es diseño de ingeniería, certificación de soporte vital ni evaluación de seguridad radiológica — los hábitats reales exigen ingeniería aeroespacial profesional."}};
const FIELDS=["crew", "days", "radius_m", "shield_m", "isru_water", "isru_o2", "solar_kw"],METRICS=["floor_area", "volume", "area_pp", "water_t", "o2_t", "food_t", "coverage", "stored_t", "power_kw", "dose"];
let lang=localStorage.getItem("ara1430-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(function(e){e.textContent=I18N[lang][e.dataset.i18n];});
 document.querySelectorAll("[data-lang]").forEach(function(b){b.classList.toggle("on",b.dataset.lang===lang);});
 if(data)render();}
function render(){const t=I18N[lang];
 METRICS.forEach(function(m){const el=document.getElementById("k_"+m);if(el)el.textContent=(data.metrics[m]===undefined?"–":data.metrics[m]);});
 document.getElementById("verdict").textContent=t[data.verdict]||data.verdict;
 document.getElementById("rows").innerHTML=(data.rows||[]).map(function(r){
   return '<div class="row"><strong>'+r.label+'</strong><span>'+r.value+(r.cls?" · "+(t[r.cls]||r.cls):"")+'</span></div>';}).join("");
 if(window.onData)window.onData(data);}
FIELDS.forEach(function(id){const r=document.getElementById("r_"+id),n=document.getElementById("n_"+id);
 r.addEventListener("input",function(){n.value=r.value;});
 n.addEventListener("input",function(){r.value=n.value;});});
document.querySelectorAll("[data-lang]").forEach(function(b){b.onclick=function(){lang=b.dataset.lang;localStorage.setItem("ara1430-lang",lang);apply();};});
document.getElementById("run").onclick=async function(){try{
 const body={};FIELDS.forEach(function(id){body[id]=parseFloat(document.getElementById("n_"+id).value);});
 const r=await fetch("/api/design",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0;data=await r.json();render();document.getElementById("msg").textContent=I18N[lang].ok;
}catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("demobtn").onclick=function(){fetch("/api/demo").then(function(r){return r.json();}).then(function(d){data=d;render();});};

fetch("/api/demo").then(function(r){return r.json();}).then(function(d){data=d;apply();});
apply();
</script></body></html>
"""
