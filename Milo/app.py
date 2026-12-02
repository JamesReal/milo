"""
Concept to Cooler: a working model of a beverage commercialization launch.
Built by James G. Real for the Commercialization Project Manager role at Milo's Tea Company.

Run:  pip install -r requirements.txt && streamlit run app.py
"""
from datetime import date, timedelta

import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ----------------------------------------------------------------------------
# Personal details shown to the hiring team
# ----------------------------------------------------------------------------
NAME = "James G. Real"
LOCATION = "Folsom, CA (remote)"

INK, TEAL, AMBER, RUST, MIST, PAPER = "#1B2A22", "#2E6B3E", "#D98E2B", "#B8432F", "#E4E8D8", "#F7F4EA"

import os
os.environ.setdefault("STREAMLIT_THEME_BASE", "light")
st.set_page_config(page_title="Concept to Cooler | James G. Real for Milo's", page_icon="🍃", layout="wide")

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=DM+Sans:wght@400;500;600;700&display=swap');
html, body, [class*="css"], .stApp {{ font-family: 'DM Sans', sans-serif; color: {INK}; }}
.stApp {{ background: {PAPER}; }}
#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{ max-width: 1180px; padding-top: 2.2rem; padding-bottom: 5rem; }}
h1, h2, h3 {{ font-family: 'Fraunces', serif !important; font-weight: 400 !important; letter-spacing: -0.01em; color: {INK}; }}
h2 {{ font-size: 2.3rem !important; margin-top: 3.2rem !important; }}
h3 {{ font-size: 1.5rem !important; }}
.hero h1 {{ font-size: clamp(2.8rem, 6vw, 5rem) !important; line-height: 1.02; margin: 0 0 1rem 0; max-width: 15ch; }}
.hero p.lead {{ font-size: 1.2rem; max-width: 60ch; line-height: 1.55; color: #3A4A3F; }}
.hero .who {{ margin-top: 1.4rem; font-weight: 600; }}
.hero .who span {{ font-weight: 400; color: #5E6A58; }}
.pipe {{ display: flex; align-items: stretch; margin: 2.4rem 0 0.5rem 0; overflow-x: auto; padding-bottom: 6px; }}
.stage {{ flex: 1; min-width: 118px; padding: 14px 14px 16px; background: #fff; border-top: 5px solid {TEAL}; }}
.stage b {{ display: block; font-size: 1rem; }}
.stage small {{ color: #6A7566; line-height: 1.3; display: block; margin-top: 4px; }}
.stage.s2 {{ border-top-color: #2B9AA3; }} .stage.s3 {{ border-top-color: #7FAF6B; }}
.stage.s4 {{ border-top-color: #A9C27A; }} .stage.s5 {{ border-top-color: {AMBER}; }}
.gate {{ flex: 0 0 34px; display: flex; align-items: center; justify-content: center; }}
.gate i {{ width: 20px; height: 20px; background: {INK}; transform: rotate(45deg); display: block; }}
.gate-row {{ display:flex; font-size:.85rem; color:#6A7566; margin-bottom: 1.2rem; }}
.card {{ background: #fff; padding: 20px 22px; height: 100%; border-left: 4px solid {TEAL}; }}
.card h4 {{ margin: 0 0 .4rem 0; font-size: 1.05rem; }}
.card p {{ margin: 0; line-height: 1.5; color: #3A4A3F; font-size: .96rem; }}
.card.amber {{ border-left-color: {AMBER}; }}
.verdict {{ padding: 18px 22px; color: #fff; font-size: 1.15rem; font-weight: 600; }}
.verdict small {{ display:block; font-weight:400; opacity:.92; margin-top:4px; font-size:.95rem; }}
.fit {{ display: grid; grid-template-columns: 1fr 1.6fr; gap: 0; background:#fff; margin-bottom: 8px; }}
.fit div {{ padding: 14px 18px; line-height: 1.45; font-size: .96rem; }}
.fit .req {{ background: {MIST}; font-weight: 600; }}
.callout {{ background:#fff; border-left:5px solid {TEAL}; padding:14px 18px; margin:10px 0 4px; line-height:1.5; color:{INK}; }}
.callout.warn {{ border-left-color:{RUST}; }}
.note {{ color:#5E6A58; font-size:.9rem; }}

:root, .stApp {{ color-scheme: light; }}
[data-testid="stWidgetLabel"] p, label, [data-testid="stMetricLabel"] *, [data-testid="stMetricValue"] *,
[data-testid="stCaptionContainer"] *, .stMarkdown, .stMarkdown p, .stCheckbox p, .stTabs button p {{ color: {INK} !important; }}
.stTabs button[aria-selected="true"] p {{ color: {TEAL} !important; font-weight: 600; }}
.stTabs [data-baseweb="tab-highlight"] {{ background-color: {TEAL} !important; }}
[data-baseweb="select"] > div {{ background: #fff !important; border: 1px solid {MIST} !important; }}
[data-baseweb="select"] * {{ color: {INK} !important; }}
[data-baseweb="popover"] li, [data-baseweb="popover"] ul {{ background: #fff !important; color: {INK} !important; }}
[data-testid="stSlider"] [role="slider"] {{ background-color: {TEAL} !important; }}
[data-testid="stSlider"] [data-testid="stThumbValue"] {{ color: {TEAL} !important; }}
[data-testid="stAlert"] * {{ color: {INK} !important; }}
.verdict, .verdict * {{ color: #fff !important; }}
a {{ color: {TEAL} !important; }}

.stApp [data-baseweb="tab-list"] button, .stApp [data-baseweb="tab-list"] button *, .stApp [data-testid="stTab"], .stApp [data-testid="stTab"] * {{ color: {INK} !important; opacity: 1 !important; }}
.stApp [data-baseweb="tab-list"] button[aria-selected="true"], .stApp [data-baseweb="tab-list"] button[aria-selected="true"] *,
.stApp [data-testid="stTab"][aria-selected="true"], .stApp [data-testid="stTab"][aria-selected="true"] * {{ color: {TEAL} !important; font-weight: 600; }}
.stApp [data-baseweb="tab-border"] {{ background-color: {MIST} !important; }}
.stApp [data-testid="stWidgetLabel"], .stApp [data-testid="stWidgetLabel"] *, .stApp [data-testid="stMetric"] *, .stApp [data-testid="stMetricDelta"] {{ opacity: 1 !important; }}
.stApp [data-testid="stWidgetLabel"] *, .stApp [data-testid="stMetricLabel"] *, .stApp [data-testid="stMetricValue"] * {{ color: {INK} !important; }}
.stApp [data-testid="stCheckbox"] *, .stApp [data-testid="stSelectbox"] label * {{ color: {INK} !important; }}
@media (max-width: 760px) {{ .fit {{ grid-template-columns: 1fr; }} }}
</style>
""",
    unsafe_allow_html=True,
)


def style_fig(fig, height=380):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color=INK, size=13),
        margin=dict(l=10, r=20, t=30, b=40),
    )
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    return fig


# ----------------------------------------------------------------------------
# HERO
# ----------------------------------------------------------------------------
st.markdown(
    f"""
<div class="hero">
  <h1>Concept to cooler, on time and on spec.</h1>
  <p class="who">{NAME}<br><span>Applying for Commercialization Project Manager at Milo's Tea Company &nbsp;|&nbsp; {LOCATION}</span></p>
</div>
""",
    unsafe_allow_html=True,
)

PIPELINE_HTML = r'''
<!doctype html><html><head><meta charset="utf-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=DM+Sans:wght@400;500;600;700&display=swap');
:root{color-scheme:light}
*{box-sizing:border-box}
body{margin:0;font-family:'DM Sans',sans-serif;color:#1B2A22;background:transparent}
.track{position:relative;padding-top:8px;margin-top:6px}
.line,.fill{position:absolute;top:17px;height:4px;left:55px}
.line{right:55px;background:#E4E8D8}
.fill{width:0;background:linear-gradient(90deg,#2E6B3E,#7FAF6B,#D98E2B);box-shadow:0 0 14px rgba(46,107,62,.5)}
.ready .fill{transition:width .85s cubic-bezier(.65,0,.25,1)}
.row{position:relative;display:flex;align-items:flex-start}
.node{width:110px;flex:none;background:none;border:0;padding:0;cursor:pointer;text-align:center;font:inherit;color:inherit}
.dot{display:block;width:22px;height:22px;border-radius:50%;margin:0 auto;background:#fff;border:3px solid #CFD6BF;transition:background .4s,border-color .4s,transform .3s}
.node:hover .dot{transform:scale(1.2)}
.node.on .dot{background:#2E6B3E;border-color:#2E6B3E}
.node b{display:block;margin-top:10px;font-size:.95rem;transition:color .3s}
.node:not(.on) b{color:#7B8574}
.node small{display:block;color:#5E6A58;font-size:.78rem;line-height:1.3;margin-top:3px;padding:0 4px}
.gate{flex:1;height:22px;position:relative;display:flex;align-items:center;justify-content:center;background:none;border:0;padding:0;cursor:pointer}
.gate i{display:block;width:20px;height:20px;background:#1B2A22;--r:45deg;--s:1;transform:rotate(var(--r)) scale(var(--s));transition:transform .6s cubic-bezier(.3,1.4,.5,1),background .4s,box-shadow .5s}
.gate:hover i{--s:1.3}
.gate:focus-visible{outline:2px solid #2E6B3E;outline-offset:4px}
.gate.passed i{--r:225deg;background:#D98E2B;box-shadow:0 0 16px rgba(217,142,43,.85)}
.gate.next i{animation:pulse 1.7s ease-out infinite}
.gate .ring{position:absolute;left:50%;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;border:2px solid #D98E2B;border-radius:50%;opacity:0;pointer-events:none}
.gate.burst .ring{animation:burst .9s ease-out}
.orb{position:absolute;top:4px;left:40px;width:30px;height:30px;border-radius:50%;z-index:3;pointer-events:none;
 background:radial-gradient(circle at 35% 30%,#fff,#D98E2B 45%,#9A5E10);box-shadow:0 0 0 6px rgba(217,142,43,.2),0 0 24px rgba(217,142,43,.85)}
.ready .orb{transition:left .85s cubic-bezier(.65,0,.25,1)}
.orb::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid rgba(217,142,43,.55);animation:halo 2s ease-out infinite}
.stagebox{display:flex;gap:22px;align-items:stretch;margin-top:24px}
.bottle{flex:none;width:104px;height:auto;align-self:center}
#liquid{transform:translateY(222px)}
.ready #liquid{transition:transform 1.1s cubic-bezier(.4,0,.2,1)}
.wave{animation:slide 3s linear infinite}
.w2{animation-duration:4.6s;animation-direction:reverse}
.panel{flex:1;background:#fff;border-left:5px solid #2E6B3E;padding:18px 24px 20px;min-height:170px}
.panel .in{animation:rise .5s ease both}
.panel h3{font-family:'Fraunces',serif;font-weight:400;font-size:1.7rem;margin:0 0 6px;letter-spacing:-.01em}
.panel p{margin:0;line-height:1.55;color:#3A4A3F;font-size:.98rem;max-width:70ch}
.q{margin-top:12px;font-size:.95rem;line-height:1.5}
.q b{color:#2E6B3E}
.chips{margin-top:12px;display:flex;flex-wrap:wrap;gap:6px}
.chips span{background:#E9EDDD;padding:3px 10px;font-size:.8rem;border-radius:99px}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(46,107,62,.55)}100%{box-shadow:0 0 0 16px rgba(46,107,62,0)}}
@keyframes burst{0%{transform:scale(1);opacity:.9}100%{transform:scale(3.4);opacity:0}}
@keyframes halo{0%{transform:scale(.9);opacity:.9}100%{transform:scale(1.7);opacity:0}}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes slide{to{transform:translateX(-50px)}}
@media (max-width:640px){.node{width:64px}.line,.fill{left:32px}.line{right:32px}.node small{display:none}.node b{font-size:.78rem}.bottle{width:64px}.stagebox{gap:12px}}
@media (prefers-reduced-motion:reduce){*,*::after{animation:none!important;transition:none!important}}
</style></head><body>
<div class="track" id="track">
  <div class="line"></div><div class="fill" id="fill"></div>
  <div class="row" id="row"></div>
  <div class="orb" id="orb"></div>
</div>
<div class="stagebox">
  <svg class="bottle" viewBox="0 0 100 230" aria-hidden="true">
    <defs>
      <clipPath id="bc"><path d="M40 22 H60 V54 C60 68 84 76 84 104 V204 C84 215 77 222 66 222 H34 C23 222 16 215 16 204 V104 C16 76 40 68 40 54 Z"/></clipPath>
      <linearGradient id="tea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0B04A"/><stop offset="1" stop-color="#A9591B"/></linearGradient>
    </defs>
    <g clip-path="url(#bc)">
      <rect width="100" height="230" fill="#fff" opacity=".7"/>
      <g id="liquid">
        <path class="wave w2" d="M0 7 Q12.5 1 25 7 T50 7 T75 7 T100 7 T125 7 T150 7 T175 7 T200 7 V260 H0 Z" fill="#F0B04A" opacity=".45"/>
        <path class="wave" d="M0 5 Q12.5 -1 25 5 T50 5 T75 5 T100 5 T125 5 T150 5 T175 5 T200 5 V260 H0 Z" fill="url(#tea)"/>
      </g>
    </g>
    <path d="M40 22 H60 V54 C60 68 84 76 84 104 V204 C84 215 77 222 66 222 H34 C23 222 16 215 16 204 V104 C16 76 40 68 40 54 Z" fill="none" stroke="#1B2A22" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="37" y="8" width="26" height="14" rx="3" fill="#2E6B3E"/>
    <path d="M27 114 V192" stroke="#fff" stroke-width="3.5" opacity=".55" stroke-linecap="round"/>
  </svg>
  <div class="panel" id="panel"></div>
</div>
<script>
const S=[
 {t:"Late-stage development",s:"Formula, specs, plan",d:"The formula is nearly final. The project gets one owner, one plan, and one list of everything that has to be true before anyone touches a production line.",who:["R&D","Quality","Commercial"]},
 {t:"Line trials",s:"Scale-up on real equipment",d:"Trials on real equipment, with materials on site, operators briefed and capacity booked. The goal is to find the problems while they are still cheap.",who:["Operations","R&D","Supply Chain"]},
 {t:"First production",s:"First commercial run",d:"The first real run, with SOPs, quality plan, labels and barcodes verified. Every deviation gets an owner and a root cause.",who:["Operations","Quality","Regulatory"]},
 {t:"Launch",s:"Readiness review and ship",d:"Documentation is complete, samples have landed well with customers, and the readiness review ends in a clear go or no-go.",who:["Commercial","Supply Chain","Finance"]},
 {t:"Stabilized",s:"Performance on target",d:"Post-launch monitoring closes out issues until yield, quality and service hold steady. What the launch taught us goes back into the playbook.",who:["Everyone"]}
];
const G=[
 "Are formulas, specs and item data locked, with ingredient supply confirmed?",
 "Did the trial hit spec, and are instructions and training approved?",
 "Is it clear to ship: labels, UPC and GS1 data, approvals and samples all clean?",
 "Is the line stable: yield, quality and service on target?"
];
const Y=[196,164,132,100,64];
let cur=0;
const row=document.getElementById('row'),orb=document.getElementById('orb'),fill=document.getElementById('fill'),panel=document.getElementById('panel'),track=document.getElementById('track'),liquid=document.getElementById('liquid');
const nodes=[],dots=[],gates=[];
S.forEach((st,i)=>{
  const n=document.createElement('button');n.className='node';
  n.innerHTML='<span class="dot"></span><b>'+st.t+'</b><small>'+st.s+'</small>';
  n.onclick=()=>go(i);row.appendChild(n);nodes.push(n);dots.push(n.querySelector('.dot'));
  if(i<G.length){
    const g=document.createElement('button');g.className='gate';
    g.title='Gate '+(i+1)+': '+G[i];g.setAttribute('aria-label','Gate '+(i+1)+': '+G[i]);
    g.innerHTML='<i></i><span class="ring"></span>';
    g.onclick=()=>go(i<cur?i:i+1);row.appendChild(g);gates.push(g);
  }
});
function cx(i){const d=dots[i].getBoundingClientRect(),t=track.getBoundingClientRect();return d.left-t.left+d.width/2}
function place(){const x=cx(cur);orb.style.left=(x-15)+'px';fill.style.width=(x-cx(0))+'px';fill.style.left=cx(0)+'px'}
function show(){
  const st=S[cur];
  const q=cur<G.length?'<div class="q"><b>Next gate:</b> '+G[cur]+'</div>':'<div class="q"><b>Launched and stable.</b> Every gate passed on evidence, not optimism.</div>';
  panel.innerHTML='<div class="in"><h3>'+st.t+'</h3><p>'+st.d+'</p>'+q+'<div class="chips">'+st.who.map(w=>'<span>'+w+'</span>').join('')+'</div></div>';
}
function go(to,first){
  const prev=cur;cur=to;
  nodes.forEach((n,i)=>n.classList.toggle('on',i<=cur));
  liquid.style.transform='translateY('+Y[cur]+'px)';
  gates.forEach((g,i)=>{
    const was=i<prev,now=i<cur;
    g.classList.toggle('next',i===cur);
    const el=g.querySelector('i');
    el.style.transitionDelay=(now&&!was)?((i-prev)*0.2)+'s':'0s';
    g.classList.toggle('passed',now);
    if(now&&!was&&!first){
      setTimeout(()=>{g.classList.remove('burst');void g.offsetWidth;g.classList.add('burst')},(i-prev)*200+250);
    }
  });
  place();show();
}
go(0,true);
window.addEventListener('resize',place);
window.addEventListener('load',()=>{place();setTimeout(()=>document.body.classList.add('ready'),60)});
document.body.classList.add('ready');
</script></body></html>
'''
if hasattr(st, "iframe"):
    st.iframe(PIPELINE_HTML, height=470)
else:
    components.html(PIPELINE_HTML, height=470)

# ----------------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------------
FUNCS = ["R&D", "Operations", "Quality", "Supply Chain", "Regulatory", "Commercial"]

# (criterion, owner, must-have, starts checked)
GATES = {
    "Gate 1: Development to line trial": [
        ("Formula, specs and item data locked in master data", "R&D", True, True),
        ("Line time and capacity booked for the trial", "Operations", True, True),
        ("Quality plan and validation needs drafted", "Quality", True, False),
        ("Ingredients and packaging ordered against real lead times", "Supply Chain", True, True),
        ("Label and claims review started", "Regulatory", False, True),
        ("Volume forecast and customer commitments confirmed", "Commercial", False, True),
    ],
    "Gate 2: Line trial to first production": [
        ("Trial hit target speed and yield", "Operations", True, True),
        ("Trial samples passed quality checks", "Quality", True, True),
        ("Materials staged for the first production run", "Supply Chain", True, True),
        ("Label artwork approved", "Regulatory", True, False),
        ("Trial learnings written back into formulas and specs", "R&D", False, False),
        ("Samples sent to customers with a clean first impression", "Commercial", False, True),
    ],
    "Gate 3: First production to launch": [
        ("First run released, deviations closed with root cause", "Quality", True, True),
        ("Work instructions and operator training signed off", "Operations", True, True),
        ("UPC, GS1 and item setup verified in every system", "Supply Chain", True, False),
        ("Regulatory and labeling approvals complete", "Regulatory", True, True),
        ("Launch readiness review held with go/no-go criteria", "Commercial", True, True),
        ("R&D to Operations handoff documented with clear owners", "R&D", False, True),
    ],
    "Gate 4: Launch to stabilization": [
        ("Yield and line performance on target", "Operations", True, True),
        ("Complaints and holds at or below baseline", "Quality", True, True),
        ("Service level and inventory tracking to plan", "Supply Chain", True, True),
        ("Audit-ready documentation file complete", "Regulatory", False, True),
        ("Customer feedback captured and issues closed", "Commercial", False, False),
        ("Lessons learned captured for the next launch", "R&D", False, False),
    ],
}

# task: (min, likely, max weeks, predecessors)
TASKS = {
    "Spec and formula lock": (2, 3, 5, []),
    "Packaging and label development": (4, 6, 10, ["Spec and formula lock"]),
    "Ingredient and packaging procurement": (3, 5, 9, ["Spec and formula lock"]),
    "Line trial plan and capacity booking": (2, 3, 5, ["Spec and formula lock"]),
    "Line trial": (1, 2, 3, ["Ingredient and packaging procurement", "Line trial plan and capacity booking"]),
    "Work instructions, SOPs and training": (3, 4, 6, ["Line trial"]),
    "Regulatory and label approval": (2, 4, 8, ["Packaging and label development"]),
    "UPC, GS1 and item setup": (1, 2, 3, ["Packaging and label development"]),
    "First production run": (1, 1, 2, ["Work instructions, SOPs and training", "Regulatory and label approval", "UPC, GS1 and item setup"]),
    "Customer samples": (2, 3, 5, ["Line trial"]),
    "Launch readiness review and ship": (1, 2, 3, ["First production run", "Customer samples"]),
    "Post-launch stabilization": (3, 4, 8, ["Launch readiness review and ship"]),
}
LAUNCH = "Launch readiness review and ship"
KICKOFF = date(2027, 1, 4)


def schedule(durs):
    es, ef = {}, {}
    for t, (_, _, _, preds) in TASKS.items():
        es[t] = max([ef[p] for p in preds], default=0)
        ef[t] = es[t] + durs[t]
    end = max(ef.values())
    lf, ls = {}, {}
    for t in reversed(list(TASKS)):
        succ = [s for s, v in TASKS.items() if t in v[3]]
        lf[t] = min([ls[s] for s in succ], default=end)
        ls[t] = lf[t] - durs[t]
    slack = {t: ls[t] - es[t] for t in TASKS}
    return es, ef, end, slack


def wk(n):
    return KICKOFF + timedelta(weeks=float(n))


# ----------------------------------------------------------------------------
# INTERACTIVE MODEL
# ----------------------------------------------------------------------------
st.markdown("## Run the process")
st.markdown(
    "<p class='note'>Illustrative new beverage moving through a four-gate launch process.</p>",
    unsafe_allow_html=True,
)
tab1, tab2, tab3 = st.tabs(["Readiness review", "Launch plan", "Risk register"])

# ---- TAB 1: GATE REVIEW ----
with tab1:
    gate_name = st.selectbox("Choose a gate", list(GATES), label_visibility="collapsed")
    crit = GATES[gate_name]
    left, right = st.columns([1.15, 1])
    done = []
    with left:
        st.markdown("### Readiness criteria")
        st.caption("Score the evidence. Must-haves are marked.")
        for i, (text, owner, must, default) in enumerate(crit):
            ok = st.checkbox(f"{text}  ({owner}{', must-have' if must else ''})", value=default, key=f"{gate_name}-{i}")
            done.append(ok)
    missing_must = [c[0] for c, d in zip(crit, done) if c[2] and not d]
    open_items = [c[0] for c, d in zip(crit, done) if not d]
    pct = sum(done) / len(done)
    if not open_items:
        label, color, why = "Go", TEAL, "Every criterion met. Advance the product."
    elif not missing_must:
        label, color, why = "Go with actions", "#4C9A6A", "All must-haves met. Track the open items with owners and dates."
    elif len(missing_must) == 1:
        label, color, why = "Conditional go", AMBER, f"One must-have is open: {missing_must[0]}. Close it before the next stage starts."
    else:
        label, color, why = "Hold", RUST, f"{len(missing_must)} must-haves are open. Do not advance; fix the gaps and re-review."
    with right:
        st.markdown(f"<div class='verdict' style='background:{color}'>{label}<small>{why}</small></div>", unsafe_allow_html=True)
        vals = []
        for f in FUNCS:
            items = [d for c, d in zip(crit, done) if c[1] == f]
            vals.append(100 * sum(items) / len(items) if items else 0)
        fig = go.Figure(go.Scatterpolar(r=vals + vals[:1], theta=FUNCS + FUNCS[:1], fill="toself",
                                        line=dict(color=TEAL, width=2), fillcolor="rgba(46,107,62,.25)"))
        fig.update_layout(polar=dict(radialaxis=dict(range=[0, 100], showticklabels=False, gridcolor=MIST),
                                     angularaxis=dict(gridcolor=MIST), bgcolor="rgba(0,0,0,0)"), showlegend=False)
        st.plotly_chart(style_fig(fig, 330), theme=None, key="radar")
        st.caption(f"{pct:.0%} of criteria met. Each axis is one function's readiness, so handoff gaps show up as dents.")

# ---- TAB 2: LAUNCH PLAN ----
with tab2:
    c1, c2, c3 = st.columns([1.3, 1.1, 1])
    with c1:
        slip_task = st.selectbox("Something slips. Which task?", list(TASKS), index=1)
    with c2:
        slip = st.slider("By how many weeks?", 0, 12, 0)
    base = {t: v[1] for t, v in TASKS.items()}
    es0, ef0, end0, slack0 = schedule(base)
    cur = dict(base)
    cur[slip_task] += slip
    es, ef, end, slack = schedule(cur)
    launch0, launch = ef0[LAUNCH], ef[LAUNCH]
    with c3:
        st.metric("Ship date", wk(launch).strftime("%b %d, %Y"), f"{launch - launch0:+d} weeks vs plan", delta_color="inverse")

    rows = [dict(Task=t, Start=wk(es[t]), Finish=wk(ef[t]), Path="Critical path" if slack[t] == 0 else "Has float") for t in TASKS]
    fig = px.timeline(rows, x_start="Start", x_end="Finish", y="Task", color="Path",
                      color_discrete_map={"Critical path": RUST, "Has float": TEAL},
                      category_orders={"Task": list(TASKS)})
    fig.update_yaxes(autorange="reversed", title=None)
    fig.update_xaxes(title=None, gridcolor=MIST)
    fig.update_layout(legend=dict(orientation="h", y=1.12, title=None))
    st.plotly_chart(style_fig(fig, 420), theme=None, key="gantt")
    if slack[slip_task] > 0 and slip > 0 and launch == launch0:
        st.markdown(f"<div class='callout'>{slip_task} has {slack0[slip_task]} weeks of float, so this slip does not move launch. Knowing where float lives is how you spend it on purpose.</div>", unsafe_allow_html=True)
    elif slip > 0:
        st.markdown(f"<div class='callout warn'>{slip_task} sits on the critical path, so every week of slip is a week of launch delay unless something is re-sequenced or resourced.</div>", unsafe_allow_html=True)

    st.markdown("### How confident should we be in that date?")
    st.caption("4,000 simulated programs, each task drawn from a best, likely, worst-case range.")
    rng = np.random.default_rng(7)
    N = 4000
    sims = {t: rng.triangular(v[0], v[1], v[2], N) for t, v in TASKS.items()}
    finish = {}
    for t, v in TASKS.items():
        start = np.maximum.reduce([finish[p] for p in v[3]]) if v[3] else np.zeros(N)
        finish[t] = start + sims[t]
    total = finish[LAUNCH]
    p50, p80 = np.percentile(total, [50, 80])
    m1, m2, m3 = st.columns(3)
    m1.metric("Plan (most-likely durations)", wk(launch0).strftime("%b %d, %Y"))
    m2.metric("50% confidence", wk(p50).strftime("%b %d, %Y"))
    m3.metric("80% confidence", wk(p80).strftime("%b %d, %Y"))
    h1, h2 = st.columns(2)
    with h1:
        fig = go.Figure(go.Histogram(x=total, nbinsx=40, marker_color=TEAL))
        fig.add_vline(x=launch0, line_color=INK, line_dash="dot", annotation_text="plan")
        fig.add_vline(x=p80, line_color=RUST, annotation_text="P80")
        fig.update_layout(xaxis_title="Weeks from kickoff", yaxis_title=None, bargap=0.04)
        st.plotly_chart(style_fig(fig, 300), theme=None, key="hist")
    with h2:
        corr = {t: np.corrcoef(sims[t], total)[0, 1] for t in TASKS}
        top = sorted(corr.items(), key=lambda kv: kv[1])[-5:]
        fig = go.Figure(go.Bar(x=[v for _, v in top], y=[k for k, _ in top], orientation="h", marker_color=AMBER))
        fig.update_layout(xaxis_title="Influence on launch date", yaxis_title=None)
        st.plotly_chart(style_fig(fig, 300), theme=None, key="tornado")
    st.caption(f"The plan date is only about {np.mean(total <= launch0):.0%} likely. Leadership gets the P80 date and the five tasks worth attacking first, not a single optimistic line.")

# ---- TAB 3: RISK ----
with tab3:
    RISKS = [
        ("Label or regulatory approval arrives late", 3, 4, "Regulatory", "Start label and claims review at Gate 1, with a legal pre-read."),
        ("Line trial exposes a formula or process issue late", 3, 5, "Operations", "Book two trial windows, not one, and keep R&D on the floor."),
        ("Ingredient or packaging lead times slip", 4, 4, "Supply Chain", "Order long-lead items at spec lock and check lead times weekly."),
        ("Formulas, specs and item codes fall out of sync", 3, 4, "Quality", "One change-control path and one owner for master data."),
        ("Launch competes with core products for line time", 3, 3, "Operations", "Reserve slots when the plan is approved; review weekly."),
        ("R&D to Operations handoff is unclear", 4, 3, "Program", "Name owners and documents at Gate 2 so nothing is assumed."),
        ("Customer samples make a weak first impression", 2, 4, "Commercial", "Quality-check every sample before it ships."),
    ]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[r[1] for r in RISKS], y=[r[2] for r in RISKS], mode="markers+text",
        text=[str(i + 1) for i in range(len(RISKS))], textfont=dict(color="#fff", size=14),
        marker=dict(size=[18 + 7 * r[1] * r[2] / 5 for r in RISKS], color=[RUST if r[1] * r[2] >= 15 else AMBER if r[1] * r[2] >= 9 else TEAL for r in RISKS]),
        hovertext=[r[0] for r in RISKS], hoverinfo="text",
    ))
    fig.update_xaxes(range=[0.5, 5.5], title="Likelihood", gridcolor=MIST, dtick=1)
    fig.update_yaxes(range=[0.5, 5.5], title="Impact", gridcolor=MIST, dtick=1)
    rl, rr = st.columns([1, 1.15])
    with rl:
        st.plotly_chart(style_fig(fig, 420), theme=None, key="risk")
    with rr:
        st.markdown("### What I would put in front of leadership")
        for i, (r, p, im, own, mit) in enumerate(sorted(RISKS, key=lambda x: -x[1] * x[2]), 1):
            idx = RISKS.index((r, p, im, own, mit)) + 1
            st.markdown(f"**{idx}. {r}**  \nOwner: {own}. {mit}")

# ----------------------------------------------------------------------------
# FIT
# ----------------------------------------------------------------------------
st.markdown("## How my background maps to the role")
FIT = [
    ("Line trials and first production runs", "I have run large-scale beverage production from brewer through cellar supervisor, so line time, changeovers, cleaning cycles and first-batch surprises are everyday work."),
    ("Scheduling, capacity and material readiness", "I plan production around real constraints and build the tools for it: a production planning and constraint optimizer and a chemical and CIP time optimizer, both in my portfolio."),
    ("Cross-functional alignment without authority", "A brewery only runs when production, quality, packaging, maintenance and sales line up. Earlier enterprise software account and campaign roles taught me to move teams I did not manage."),
    ("Clean data and documentation", "Automation and scheduling tools only work on clean inputs, so I treat formulas, specs and item data as things with one owner and one change path."),
    ("Technical foundation", "Bachelor of Mechanical Engineering (2009), so I can talk equipment, flow and scale with operations and engineering."),
]
for req, ev in FIT:
    st.markdown(f"<div class='fit'><div class='req'>{req}</div><div>{ev}</div></div>", unsafe_allow_html=True)

st.markdown("### Where I will ramp, and how")
g1, g2, g3 = st.columns(3)
g1.markdown("<div class='card amber'><h4>Milo's specifics</h4><p>Refrigerated tea, its shelf-life and its quality checks are new to me. I would spend my first weeks on the lines and with Quality learning what makes a Milo's launch clean.</p></div>", unsafe_allow_html=True)
g2.markdown("<div class='card amber'><h4>Labeling, regulatory and GS1</h4><p>I will learn Milo's exact standards for labels, UPCs and item setup first-hand, and turn them into a checklist that runs inside every gate.</p></div>", unsafe_allow_html=True)
g3.markdown("<div class='card amber'><h4>Formal PM frameworks</h4><p>I am building Lean, DMAIC and Six Sigma project work into my portfolio so my method is documented, not just practiced.</p></div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# 90 DAYS
# ----------------------------------------------------------------------------
st.markdown("## My first 90 days")
d1, d2, d3 = st.columns(3)
d1.markdown("<div class='card'><h4>Days 1 to 30: learn the lines</h4><p>Shadow every launch in flight and walk each line. Map every launch document (formulas, specs, item data, labels) and where it lives. Deliver a one-page map of what is moving and what is stuck.</p></div>", unsafe_allow_html=True)
d2.markdown("<div class='card'><h4>Days 31 to 60: own the plans</h4><p>Take over plans for current launches with named owners, float and a risk list. Run readiness reviews with written go/no-go criteria and tighten the R&D to Operations handoff.</p></div>", unsafe_allow_html=True)
d3.markdown("<div class='card'><h4>Days 61 to 90: make it repeatable</h4><p>Capture lessons from a completed launch into a playbook. Track stabilization performance and propose changes that shorten the next launch.</p></div>", unsafe_allow_html=True)
