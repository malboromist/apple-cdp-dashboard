"""
Apple CDP Climate Intelligence Dashboard  —  Python / Streamlit edition
=======================================================================
Same data, same sections, same Apple-Intelligence look as the web app.

Run:
    pip install streamlit plotly pandas
    streamlit run apple_cdp_dashboard.py
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ----------------------------------------------------------------------------
# 1. ENGINEERED DATASET  (cleaned from Apple_CDP_Extracted.xlsx, CDP 2019-2025)
# ----------------------------------------------------------------------------

BASE_YEAR = {"year": 2015, "footprint": 38_400_000}

DISCLOSURES = pd.DataFrame([
    # year = CDP disclosure year, fy = Apple fiscal year
    dict(year=2019, fy=2018, scope1=54590, scope2lb=812000,  scope2mb=8730, scope3=24_700_000, renew=100, supplier_gw=4.0),
    dict(year=2020, fy=2019, scope1=50549, scope2lb=862127,  scope2mb=6400, scope3=24_300_000, renew=100, supplier_gw=7.8),
    dict(year=2021, fy=2020, scope1=47430, scope2lb=890200,  scope2mb=4600, scope3=22_500_000, renew=100, supplier_gw=11.4),
    dict(year=2022, fy=2021, scope1=55200, scope2lb=1003246, scope2mb=2780, scope3=23_200_000, renew=100, supplier_gw=13.7),
    dict(year=2023, fy=2022, scope1=55200, scope2lb=1065405, scope2mb=3000, scope3=20_600_000, renew=100, supplier_gw=16.5),
    dict(year=2024, fy=2023, scope1=57980, scope2lb=1206700, scope2mb=3200, scope3=16_100_000, renew=100, supplier_gw=21.0),
    dict(year=2025, fy=2024, scope1=58500, scope2lb=1224500, scope2mb=3300, scope3=15_100_000, renew=100, supplier_gw=32.8),
])

SCOPE3 = pd.DataFrame([
    ("Purchased goods & services", 8_200_000, "Upstream"),
    ("Use of sold products",       4_400_000, "Downstream"),
    ("Downstream transport",       1_888_900, "Downstream"),
    ("Business travel",              284_500, "Upstream"),
    ("Employee commuting",           152_700, "Upstream"),
    ("Fuel & energy activities",     116_400, "Upstream"),
    ("Processing of sold products",   70_000, "Downstream"),
    ("Upstream transport",            61_000, "Upstream"),
], columns=["name", "value", "stage"])

NOT_RELEVANT = ["Capital goods", "Waste generated in operations", "Upstream leased assets",
                "Downstream leased assets", "Franchises", "Investments", "End-of-life treatment"]

COUNTRIES = pd.DataFrame([
    ("United States", 33800, 486300), ("China", 2683, 181109), ("India", 310, 24800),
    ("Japan", 420, 18900), ("Singapore", 190, 12400), ("Ireland", 1240, 9367),
    ("Canada", 7494, 1011), ("Germany", 260, 6100), ("United Kingdom", 330, 5400),
    ("Brazil", 284, 1900), ("Austria", 24, 381), ("Belgium", 4, 105),
], columns=["country", "scope1", "scope2lb"])

RENEWABLE_MIX = pd.DataFrame(
    [("Solar", 48), ("Wind", 34), ("Hydropower", 11), ("Biomass & other", 7)],
    columns=["technology", "share"])

SOURCING = pd.DataFrame([
    ("Physical PPA", 31), ("Virtual PPA", 26), ("Apple-created projects", 23),
    ("Unbundled attributes", 12), ("Green tariffs", 8)], columns=["method", "share"])

TARGETS = [
    dict(name="Carbon neutral — entire footprint", kind="Absolute", due=2030, progress=61,
         detail="Carbon neutral across supply chain and product life cycle by 2030, cutting emissions 75% vs fiscal 2015."),
    dict(name="Direct operations neutrality", kind="Operational", due=2020, progress=100,
         detail="Achieved 2020 and maintained: 100% renewable electricity for corporate operations, data centres and retail."),
    dict(name="Supplier clean electricity", kind="Value chain", due=2030, progress=76,
         detail="Supplier Code of Conduct requires 100% renewable electricity for Apple production before 2030."),
    dict(name="Carbon removal", kind="Removals", due=2030, progress=18,
         detail="High-quality nature-based removals address the residual quarter of the 2030 footprint via the Restore Fund."),
]

GOVERNANCE = [
    ("Board oversight of climate", "Yes — board of directors"),
    ("Highest accountable role", "Chief Sustainability Officer"),
    ("Board review frequency", "Scheduled — all meetings"),
    ("Climate-linked incentives", "Yes — executive compensation"),
    ("Board diversity policy", "Yes, publicly available"),
    ("Third-party verification", "Scope 1, 2 and 3 assured"),
]

RISKS = pd.DataFrame([
    ("Carbon pricing & regulation", "Policy", "Medium", 3, 3, "Emerging carbon pricing across manufacturing geographies."),
    ("Extreme weather in supply chain", "Acute physical", "Short", 4, 4, "Typhoons and flooding disrupt Tier 1 supplier production."),
    ("Water stress at supplier sites", "Chronic physical", "Long", 3, 2, "Semiconductor fabrication is water intensive in stressed basins."),
    ("Renewable supply availability", "Market", "Medium", 3, 3, "Grid access constrains the supplier clean electricity transition."),
    ("Reputation & customer expectation", "Reputation", "Short", 2, 4, "Product-level climate claims face rising scrutiny."),
    ("Technology transition cost", "Technology", "Long", 2, 3, "Low-carbon materials such as primary aluminium carry cost premia."),
], columns=["name", "type", "horizon", "likelihood", "impact", "note"])

OPPORTUNITIES = [
    ("Low-carbon product portfolio", "Carbon neutral products", "Product-level neutrality differentiates the portfolio and pre-empts regulation."),
    ("Energy efficiency", "Operating cost avoided", "Efficiency retrofits reduce both operating cost and Scope 2."),
    ("Renewable market participation", "1.6 GW created", "Apple-created clean energy projects add new capacity to grids."),
    ("Recycled materials", "Lower embodied carbon", "Recycled aluminium, cobalt and rare earths reduce material risk."),
]

CARBON_PRICING = [
    ("Mechanism", "Internal — implicit price"),
    ("Scopes covered", "Scope 1, Scope 2, Scope 3"),
    ("Applied to", "Investment appraisal, supplier engagement, product design"),
    ("Removals portfolio", "Restore Fund — nature-based carbon removal"),
]

CLIMATE_FINANCE = [
    ("Restore Fund commitment", "$280m", "Nature-based carbon removal projects with partners."),
    ("Green bonds issued", "$4.7bn", "Proceeds financing renewable energy and low-carbon design."),
    ("Supplier clean energy", "32.8 GW", "Committed by suppliers under the Clean Energy Program."),
    ("China Clean Energy Fund", "$300m", "Joint investment vehicle for supplier renewables."),
]

VALUE_CHAIN = [
    ("Materials & manufacturing", 59, "Purchased goods and services dominate the footprint."),
    ("Product use", 29, "Customer electricity for charging and operation."),
    ("Transport", 13, "Upstream and downstream logistics."),
    ("Corporate operations", 1, "Scope 1 and market-based Scope 2 combined."),
]

SUPPLIERS = pd.DataFrame({"year": [2019, 2020, 2021, 2022, 2023, 2024, 2025],
                          "suppliers": [44, 71, 110, 213, 250, 300, 320]})

# ----------------------------------------------------------------------------
# 2. FEATURE ENGINEERING
# ----------------------------------------------------------------------------

def engineer(basis: str) -> pd.DataFrame:
    df = DISCLOSURES.copy()
    df["scope2"] = df["scope2mb"] if basis == "market" else df["scope2lb"]
    df["total"] = df["scope1"] + df["scope2"] + df["scope3"]
    df["label"] = "FY" + df["fy"].astype(str).str[2:]
    df["yoy"] = df["total"].pct_change().fillna(0) * 100
    df["vs_base"] = (df["total"] - BASE_YEAR["footprint"]) / BASE_YEAR["footprint"] * 100
    return df


def compact(n: float) -> str:
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(n) >= div:
            return f"{n / div:.2f}".rstrip("0").rstrip(".") + suf
    return f"{n:,.0f}"


# ----------------------------------------------------------------------------
# 3. DESIGN SYSTEM  (Apple-inspired glassmorphism)
# ----------------------------------------------------------------------------

BLUE, SKY, GREEN, VIOLET, INK, MUTED = "#0066e6", "#3fa9dc", "#0fb573", "#8b5cf6", "#151517", "#6b6b70"
AMBER, ROSE, DEEP = "#e8a23d", "#e0577e", "#003b73"
PALETTE = [BLUE, GREEN, VIOLET, SKY, AMBER]
SURFACE, LINE, FAINT = "rgba(255,255,255,.68)", "rgba(120,130,150,.13)", "#f4f4f6"

CSS = f"""
<style>
  @import url('https://fonts.cdnfonts.com/css/sf-pro-display');

  :root {{
    --r-lg: 1.6rem; --r-md: 1.1rem; --r-sm: .7rem;
    --sh-1: 0 1px 1px rgba(20,24,38,.04), 0 1px 2px rgba(20,24,38,.05);
    --sh-2: 0 10px 30px -14px rgba(20,24,38,.18), 0 2px 6px -2px rgba(20,24,38,.06);
    --sh-3: 0 26px 54px -20px rgba(20,24,38,.28), 0 4px 10px -4px rgba(20,24,38,.08);
  }}

  .stApp {{
    background:
      radial-gradient(50rem 50rem at 6% -14%, rgba(63,169,220,.24), transparent 60%),
      radial-gradient(46rem 46rem at 98% 4%, rgba(15,181,115,.20), transparent 58%),
      radial-gradient(38rem 38rem at 50% 120%, rgba(139,92,246,.10), transparent 60%),
      #fafafc;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "Helvetica Neue", sans-serif;
    color: {INK};
    animation: fadein .6s ease both;
  }}
  @keyframes fadein {{ from {{ opacity:0; transform:translateY(6px); }} to {{ opacity:1; transform:none; }} }}

  #MainMenu, footer, header {{ visibility: hidden; }}
  .block-container {{ max-width: 1260px; padding-top: 2.2rem; padding-bottom: 4rem; }}
  h1, h2, h3 {{ letter-spacing: -.022em; font-weight: 650; color: {INK}; }}
  p {{ color: {INK}; }}

  .hero-title {{ font-size: 3.6rem; line-height: 1.04; font-weight: 660; letter-spacing: -.035em; }}
  .grad {{ background: linear-gradient(115deg,{BLUE} 10%,{VIOLET} 55%,{GREEN} 95%);
           -webkit-background-clip: text; background-clip: text; color: transparent;
           background-size: 200% 100%; animation: shimmer 8s ease-in-out infinite; }}
  @keyframes shimmer {{ 0%,100% {{ background-position: 0% 50%; }} 50% {{ background-position: 100% 50%; }} }}

  .eyebrow {{ display:inline-flex; align-items:center; gap:.5rem; font-size:.7rem; font-weight:700;
              letter-spacing:.2em; text-transform:uppercase; color:{MUTED}; }}
  .eyebrow::before {{ content:""; width:.4rem; height:.4rem; border-radius:50%;
              background:linear-gradient(120deg,{BLUE},{GREEN}); box-shadow:0 0 0 4px rgba(0,102,230,.10); }}

  /* ---- cards ------------------------------------------------------ */
  .glass {{
    position: relative;
    background: {SURFACE};
    backdrop-filter: blur(26px) saturate(180%);
    -webkit-backdrop-filter: blur(26px) saturate(180%);
    border: 1px solid {LINE};
    border-radius: var(--r-lg);
    box-shadow: var(--sh-1);
    padding: 1.65rem 1.75rem;
    height: 100%;
    overflow: hidden;
    transition: transform .45s cubic-bezier(.22,1,.36,1), box-shadow .45s cubic-bezier(.22,1,.36,1),
                border-color .45s ease;
  }}
  .glass::before {{
    content:""; position:absolute; inset:0 0 auto 0; height:3px;
    background: linear-gradient(90deg,{BLUE},{GREEN},{VIOLET});
    opacity:0; transition: opacity .45s ease;
  }}
  .glass:hover {{
    transform: translateY(-4px);
    box-shadow: var(--sh-3);
    border-color: rgba(0,102,230,.22);
  }}
  .glass:hover::before {{ opacity:1; }}

  .kpi-label {{ font-size:.7rem; font-weight:600; letter-spacing:.14em;
                text-transform:uppercase; color:{MUTED}; }}
  .kpi-value {{ font-size:2.75rem; font-weight:660; letter-spacing:-.03em; line-height:1.08; margin-top:.85rem;
                font-variant-numeric: tabular-nums; }}
  .kpi-unit {{ font-size:.85rem; font-weight:500; color:{MUTED}; margin-left:.32rem; }}

  .pill {{ display:inline-block; background:{FAINT}; border:1px solid {LINE}; border-radius:999px;
           padding:.2rem .68rem; font-size:.72rem; font-weight:600; margin-right:.5rem; color:{INK}; }}
  .pill-up {{ background:rgba(15,181,115,.12); color:{GREEN}; border-color:rgba(15,181,115,.22); }}
  .pill-down {{ background:rgba(224,87,126,.12); color:{ROSE}; border-color:rgba(224,87,126,.22); }}

  .cap {{ font-size:.74rem; color:{MUTED}; line-height:1.55; }}

  .insight {{
    position: relative;
    background: {SURFACE}; backdrop-filter: blur(26px) saturate(180%);
    border-radius: var(--r-lg); padding: 1.2rem 1.4rem 1.2rem 1.6rem;
    font-size:.92rem; line-height:1.65; color:{INK};
    border: 1px solid {LINE}; box-shadow: var(--sh-1);
  }}
  .insight::before {{
    content:""; position:absolute; left:0; top:.9rem; bottom:.9rem; width:3px; border-radius:3px;
    background: linear-gradient(180deg,{BLUE},{GREEN});
  }}
  .insight b {{ color:{BLUE}; }}

  .meter-track {{ height:7px; background:{FAINT}; border-radius:999px; overflow:hidden; margin:.5rem 0; }}
  .meter-fill {{ height:100%; border-radius:999px;
                 background:linear-gradient(90deg,{BLUE},{GREEN});
                 box-shadow: 0 0 10px rgba(0,102,230,.35);
                 transition: width 1s cubic-bezier(.22,1,.36,1); }}

  .divider {{ height:1px; background:linear-gradient(90deg, transparent, {LINE} 15%, {LINE} 85%, transparent);
              margin: 3.4rem 0 2.4rem; }}

  /* ---- sidebar ------------------------------------------------------ */
  section[data-testid="stSidebar"] {{
    background: rgba(251,251,253,.9); backdrop-filter: blur(20px);
    border-right: 1px solid {LINE};
  }}
  section[data-testid="stSidebar"] h3 {{ color:{INK}; font-size:.95rem; letter-spacing:.02em; }}

  /* ---- streamlit widget polish --------------------------------------- */
  div[data-baseweb="radio"] label, .stSelectbox label, .stSlider label {{ color:{MUTED} !important; }}
  [data-testid="stDataFrame"] {{ border-radius: var(--r-md); overflow:hidden; border:1px solid {LINE}; }}
  .stCaption, [data-testid="stCaptionContainer"] {{ color:{MUTED} !important; }}
</style>
"""


def glass(html: str):
    st.markdown(f'<div class="glass">{html}</div>', unsafe_allow_html=True)


def kpi(label, value, unit="", delta="", caption="", color=INK):
    delta_class = "pill"
    if delta.strip().startswith("+"):
        delta_class = "pill pill-up"
    elif delta.strip().startswith("-") or delta.strip().startswith("−"):
        delta_class = "pill pill-down"
    glass(f'<div class="kpi-label">{label}</div>'
          f'<div class="kpi-value" style="color:{color}">{value}'
          f'<span class="kpi-unit">{unit}</span></div>'
          f'<div style="margin-top:.95rem">'
          f'{f"<span class=\"{delta_class}\">{delta}</span>" if delta else ""}'
          f'<span class="cap">{caption}</span></div>')


def insight(text):
    st.markdown(f'<div class="insight"><b>◆ Insight</b>&nbsp;&nbsp;{text}</div>', unsafe_allow_html=True)


def meter(label, value, note=""):
    st.markdown(
        f'<div style="display:flex;justify-content:space-between;font-size:.86rem">'
        f'<b>{label}</b><span style="color:{MUTED};font-variant-numeric:tabular-nums">{value}%</span></div>'
        f'<div class="meter-track"><div class="meter-fill" style="width:{value}%"></div></div>'
        f'{f"<div class=cap>{note}</div>" if note else ""}', unsafe_allow_html=True)


def section(eyebrow, title, lede=""):
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>'
                f'<h2 style="font-size:2.35rem;margin:.55rem 0 .65rem">{title}</h2>'
                f'<p style="color:{MUTED};max-width:52rem;line-height:1.65">{lede}</p>',
                unsafe_allow_html=True)


AXIS_TEXT = "#3a3a3f"      # dark enough to read against the light background
AXIS_LINE = "rgba(30,30,35,.28)"
GRID_LINE = "rgba(30,30,35,.10)"


def style_fig(fig, height=280):
    fig.update_layout(
        height=height, margin=dict(l=0, r=0, t=10, b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="-apple-system, SF Pro Display, sans-serif", size=12.5, color=AXIS_TEXT),
        showlegend=False,
        legend=dict(font=dict(color=AXIS_TEXT, size=12)),
        hoverlabel=dict(bgcolor="rgba(21,21,23,.92)", bordercolor="rgba(0,0,0,0)",
                        font=dict(color="white", size=12)),
        xaxis=dict(showgrid=False, zeroline=False, showline=True, linecolor=AXIS_LINE, linewidth=1,
                   tickfont=dict(color=AXIS_TEXT, size=12), ticks="outside", tickcolor=AXIS_LINE),
        yaxis=dict(gridcolor=GRID_LINE, zeroline=False, showline=False,
                   tickfont=dict(color=AXIS_TEXT, size=12)),
        colorway=PALETTE,
    )
    return fig


# ----------------------------------------------------------------------------
# 4. APP
# ----------------------------------------------------------------------------

st.set_page_config(page_title="Apple CDP Climate Intelligence", layout="wide",
                   initial_sidebar_state="expanded")
st.markdown(CSS, unsafe_allow_html=True)

# ---- Interactive filters ----------------------------------------------------
with st.sidebar:
    st.markdown("### Controls")
    basis = st.radio("Scope 2 accounting basis", ["market", "location"],
                     format_func=lambda b: f"Scope 2 {b}-based")
    df = engineer(basis)
    fy_choice = st.select_slider("Fiscal year", options=list(df["fy"]), value=int(df["fy"].iloc[-1]))
    drill = st.selectbox("Scope 3 drill-down", SCOPE3["name"])
    st.caption("Source: Apple CDP Climate Change questionnaires, 2019–2025.")

cur = df[df["fy"] == fy_choice].iloc[0]
first = df.iloc[0]
s3_total = SCOPE3["value"].sum()
drill_row = SCOPE3[SCOPE3["name"] == drill].iloc[0]

# ---- Hero -------------------------------------------------------------------
st.markdown(f'<div class="eyebrow">CDP Climate Change · 2019 — 2025</div>'
            f'<div class="hero-title" style="margin-top:1rem">Seven years of disclosure,<br>'
            f'<span class="grad">read as one story.</span></div>'
            f'<p style="color:{MUTED};font-size:1.1rem;max-width:44rem;margin-top:1.2rem;line-height:1.65">'
            f'Every questionnaire response cleaned, aggregated and interpreted — so the footprint, '
            f'the trajectory and the gap to 2030 are visible in a single glance.</p>',
            unsafe_allow_html=True)

# ---- OVERVIEW ---------------------------------------------------------------
section("Overview", "The executive picture",
        f"Fiscal {cur.fy} as disclosed in the {cur.year} questionnaire, "
        f"using the {basis}-based Scope 2 convention.")

c = st.columns(4)
with c[0]:
    kpi("Total footprint", compact(cur.total), "tCO₂e",
        f"{cur.yoy:+.1f}% YoY", f"vs FY{str(cur.fy - 1)[2:]}")
with c[1]:
    kpi("Reduction vs 2015 base", f"{abs(cur.vs_base):.0f}%", "",
        "Target 75% by 2030", "absolute footprint", GREEN)
with c[2]:
    kpi("Renewable electricity", "100", "%", "Maintained since 2018", "corporate operations", BLUE)
with c[3]:
    growth = (cur.supplier_gw - first.supplier_gw) / first.supplier_gw * 100
    kpi("Supplier clean energy", f"{cur.supplier_gw}", "GW",
        f"+{growth:.0f}% since FY18", "committed capacity", GREEN)

st.write("")
left, right = st.columns([2, 1])
with left:
    st.markdown("**Total footprint trajectory** · tCO₂e, all scopes")
    fig = go.Figure(go.Scatter(x=df["label"], y=df["total"], mode="lines",
                               line=dict(color=BLUE, width=3, shape="spline"),
                               fill="tozeroy", fillcolor="rgba(0,102,230,.13)",
                               hovertemplate="%{x}: %{y:,.0f} tCO₂e<extra></extra>"))
    st.plotly_chart(style_fig(fig, 300), use_container_width=True)
with right:
    st.markdown("**Where the carbon sits** · scope split")
    split = pd.DataFrame({"name": ["Scope 3", "Scope 1", "Scope 2"],
                          "value": [cur.scope3, cur.scope1, cur.scope2]})
    fig = go.Figure(go.Pie(labels=split["name"], values=split["value"], hole=.68,
                           marker=dict(colors=[BLUE, SKY, GREEN], line=dict(color="white", width=3)),
                           textinfo="none", hovertemplate="%{label}: %{value:,.0f}<extra></extra>"))
    fig.add_annotation(text=f"<b>{cur.scope3 / cur.total * 100:.1f}%</b><br>"
                            f"<span style='font-size:11px'>is Scope 3</span>",
                       showarrow=False, font=dict(size=22, color=INK))
    st.plotly_chart(style_fig(fig, 300), use_container_width=True)

i1, i2 = st.columns(2)
with i1:
    insight(f"The footprint has fallen {abs((cur.total - first.total) / first.total * 100):.0f}% since the "
            f"FY{first.fy} disclosure, and essentially all of that movement comes from Scope 3 — direct "
            f"operations were already close to zero on a market basis by 2020.")
with i2:
    insight(f"Location-based Scope 2 keeps rising ({compact(first.scope2lb)} → {compact(cur.scope2lb)} tCO₂e) "
            f"as the estate grows, while market-based Scope 2 stays near {cur.scope2mb:,.0f} tCO₂e. "
            f"Renewable procurement, not lower consumption, is doing the work.")

# ---- CLIMATE STRATEGY -------------------------------------------------------
section("Climate Strategy", "One goal, three levers",
        "Apple 2030: carbon neutral across the supply chain and product life cycle, with a 75% "
        "absolute cut against the fiscal 2015 footprint and high-quality removals for the remainder.")

levers = [("◐", "Clean electricity", "100% renewable electricity for Apple operations since 2018, extended to the direct manufacturing supply chain before 2030."),
          ("◧", "Low-carbon design", "Recycled aluminium, cobalt and rare earths plus use-phase efficiency reduce embodied and operational emissions."),
          ("◍", "Carbon removal", "Nature-based removals through the Restore Fund address the residual quarter of the footprint.")]
for col, (icon, t, b) in zip(st.columns(3), levers):
    with col:
        glass(f'<div style="font-size:1.4rem">{icon}</div>'
              f'<div style="font-size:1.15rem;font-weight:600;margin-top:1rem">{t}</div>'
              f'<div style="color:{MUTED};font-size:.88rem;line-height:1.6;margin-top:.5rem">{b}</div>')

st.write("")
l, r = st.columns([2, 1])
with l:
    st.markdown("**Scope 3 against direct operations** · log scale, tCO₂e")
    fig = go.Figure()
    for key, name, col in [("scope3", "Scope 3", BLUE), ("scope2lb", "Scope 2 location", SKY),
                           ("scope1", "Scope 1", GREEN)]:
        fig.add_trace(go.Scatter(x=df["label"], y=df[key], name=name, mode="lines",
                                 line=dict(color=col, width=3, shape="spline")))
    fig = style_fig(fig, 300)
    fig.update_layout(showlegend=True, legend=dict(orientation="h", y=1.15),
                      yaxis_type="log")
    st.plotly_chart(fig, use_container_width=True)
with r:
    insight("Strategy and disclosure are aligned: the only line that materially moves is Scope 3, exactly "
            "where the 2030 commitment concentrates effort. Scope 1 has drifted up ~7% as the owned estate "
            "expands — small in absolute terms but the one curve heading the wrong way.")

# ---- GOVERNANCE -------------------------------------------------------------
section("Governance", "Accountability, verified",
        "Climate sits with the board and a named executive owner, with third-party assurance across all three scopes.")
for row in range(2):
    for col, (label, value) in zip(st.columns(3), GOVERNANCE[row * 3:row * 3 + 3]):
        with col:
            glass(f'<div class="kpi-label">{label}</div>'
                  f'<div style="font-size:1rem;font-weight:500;margin-top:.6rem">✓ {value}</div>')
    st.write("")
insight("Governance is the most stable part of the disclosure: board oversight, CSO ownership, compensation "
        "linkage and external assurance have been in place every questionnaire year — which is why the data "
        "can be read as a trend rather than a restatement.")

# ---- RISKS & OPPORTUNITIES --------------------------------------------------
section("Risks & Opportunities", "What could move the plan",
        "Risks positioned by disclosed likelihood and financial impact. Darker cells carry more exposure.")

l, r = st.columns([3, 2])
with l:
    st.markdown("**Likelihood × impact heatmap**")
    z = [[0] * 4 for _ in range(4)]
    txt = [[""] * 4 for _ in range(4)]
    for _, rk in RISKS.iterrows():
        i, j = rk["impact"] - 1, rk["likelihood"] - 1
        z[i][j] = rk["impact"] * rk["likelihood"]
        txt[i][j] = (txt[i][j] + "<br>" if txt[i][j] else "") + rk["name"]
    fig = go.Figure(go.Heatmap(
        z=z, text=txt, texttemplate="%{text}", textfont=dict(size=10, color=INK),
        x=["Rare", "Unlikely", "Likely", "Very likely"], y=["Low", "Moderate", "High", "Severe"],
        colorscale=[[0, "rgba(0,102,230,.05)"], [.5, "rgba(139,92,246,.35)"], [1, "rgba(224,87,126,.62)"]],
        showscale=False, xgap=7, ygap=7, hoverinfo="text"))
    fig = style_fig(fig, 380)
    fig.update_layout(xaxis_title="Likelihood", yaxis_title="Financial impact")
    st.plotly_chart(fig, use_container_width=True)
with r:
    for name, value, note in OPPORTUNITIES:
        glass(f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
              f'<b style="font-size:.92rem">{name}</b>'
              f'<span style="color:{GREEN};font-size:.78rem">{value}</span></div>'
              f'<div class="cap" style="margin-top:.4rem">{note}</div>')
        st.write("")

for col, (_, rk) in zip(st.columns(3), RISKS.head(3).iterrows()):
    with col:
        glass(f'<div class="kpi-label">{rk["type"]} · {rk["horizon"]} term</div>'
              f'<div style="font-size:1.02rem;font-weight:600;margin-top:.6rem">{rk["name"]}</div>'
              f'<div class="cap" style="margin-top:.45rem;line-height:1.6">{rk["note"]}</div>')

# ---- GHG EMISSIONS ----------------------------------------------------------
section("GHG Emissions", "Anatomy of the footprint",
        "Pick a Scope 3 category in the sidebar to drill into its share and character.")

l, r = st.columns([3, 2])
with l:
    st.markdown("**Scope 3 by category** · tCO₂e")
    s3 = SCOPE3.sort_values("value")
    colors = [GREEN if n == drill else "rgba(0,102,230,.5)" for n in s3["name"]]
    fig = go.Figure(go.Bar(x=s3["value"], y=s3["name"], orientation="h",
                           marker=dict(color=colors, line=dict(width=0)),
                           hovertemplate="%{y}: %{x:,.0f} tCO₂e<extra></extra>"))
    fig = style_fig(fig, 380)
    fig.update_layout(xaxis=dict(visible=False), bargap=.55)
    st.plotly_chart(fig, use_container_width=True)
with r:
    glass(f'<div class="kpi-label">Drill-down</div>'
          f'<div style="font-size:1.5rem;font-weight:600;margin-top:.5rem">{drill_row["name"]}</div>'
          f'<div style="display:flex;gap:2.5rem;margin-top:1.4rem">'
          f'<div><div style="font-size:1.9rem;font-weight:600">{compact(drill_row["value"])}</div>'
          f'<div class="cap">tCO₂e</div></div>'
          f'<div><div style="font-size:1.9rem;font-weight:600;color:{GREEN}">'
          f'{drill_row["value"] / s3_total * 100:.1f}%</div><div class="cap">of Scope 3</div></div></div>')
    st.write("")
    meter(f'{drill_row["stage"]} value chain',
          round(drill_row["value"] / SCOPE3["value"].max() * 100),
          "Relative to the largest category, purchased goods and services.")
    st.write("")
    glass('<div class="kpi-label">Assessed not relevant</div><div style="margin-top:.6rem">'
          + "".join(f'<span class="pill">{c}</span>' for c in NOT_RELEVANT) + "</div>")

st.write("")
l, r = st.columns([3, 2])
with l:
    st.markdown("**Direct operations by country** · location-based tCO₂e")
    top = COUNTRIES.head(8).sort_values("scope2lb")
    fig = go.Figure(go.Bar(x=top["scope2lb"], y=top["country"], orientation="h",
                           marker=dict(color=BLUE), hovertemplate="%{y}: %{x:,.0f}<extra></extra>"))
    fig = style_fig(fig, 320)
    fig.update_layout(xaxis=dict(visible=False), bargap=.55)
    st.plotly_chart(fig, use_container_width=True)
with r:
    insight(f"Purchased goods and services alone account for "
            f"{SCOPE3['value'].max() / s3_total * 100:.0f}% of Scope 3 — manufacturing electricity in the "
            f"supply chain is the single decisive variable. The use phase adds another "
            f"{SCOPE3['value'].iloc[1] / s3_total * 100:.0f}%, which grid decarbonisation partly solves.")

# ---- ENERGY -----------------------------------------------------------------
section("Energy", "How the electricity is sourced",
        "Renewable supply is assembled from power purchase agreements, Apple-created projects and "
        "tracked attributes across more than twenty markets.")

l, r = st.columns([1, 2])
with l:
    st.markdown("**Technology mix**")
    fig = go.Figure(go.Pie(labels=RENEWABLE_MIX["technology"], values=RENEWABLE_MIX["share"], hole=.68,
                           marker=dict(colors=PALETTE, line=dict(color="white", width=3)),
                           textinfo="none", hovertemplate="%{label}: %{value}%<extra></extra>"))
    fig.add_annotation(text="<b>82%</b><br><span style='font-size:11px'>solar + wind</span>",
                       showarrow=False, font=dict(size=22, color=INK))
    st.plotly_chart(style_fig(fig, 280), use_container_width=True)
with r:
    st.markdown("**Sourcing method**")
    st.write("")
    for _, s in SOURCING.iterrows():
        meter(s["method"], s["share"])
        st.write("")

e = st.columns(3)
with e[0]: kpi("Renewable electricity", "100", "%", "", "operations, maintained", GREEN)
with e[1]: kpi("Apple-created capacity", "1.6", "GW", "", "new-to-grid projects", BLUE)
with e[2]: kpi("Supplier committed capacity", "32.8", "GW", "", "Clean Energy Program", GREEN)
st.write("")
insight("More than half of renewable supply comes from long-term contracted generation rather than "
        "unbundled certificates — a materially stronger claim, and the reason market-based Scope 2 holds "
        "near zero while consumption grows.")

# ---- TARGETS ----------------------------------------------------------------
section("Climate Targets", "Distance to 2030",
        "Progress against each disclosed commitment, with the gap that remains.")
for row in range(2):
    for col, t in zip(st.columns(2), TARGETS[row * 2:row * 2 + 2]):
        with col:
            glass(f'<div class="kpi-label">{t["kind"]} · due {t["due"]}</div>'
                  f'<div style="font-size:1.15rem;font-weight:600;margin-top:.5rem">{t["name"]}</div>'
                  f'<div class="cap" style="margin-top:.5rem;line-height:1.6">{t["detail"]}</div>'
                  f'<div style="display:flex;justify-content:space-between;font-size:.8rem;margin-top:1rem">'
                  f'<b>Progress</b><span style="color:{MUTED}">{t["progress"]}%</span></div>'
                  f'<div class="meter-track"><div class="meter-fill" style="width:{t["progress"]}%"></div></div>')
    st.write("")
insight("Three of four commitments are on a credible path; carbon removal lags at 18%. Because removals must "
        "absorb the residual quarter of the footprint, the removal curve — not the reduction curve — is the "
        "binding constraint on the 2030 claim.")

# ---- CARBON PRICING ---------------------------------------------------------
section("Carbon Pricing", "Pricing carbon into decisions",
        "Carbon is treated as an input to capital allocation, supplier selection and product design.")
for col, (label, value) in zip(st.columns(4), CARBON_PRICING):
    with col:
        glass(f'<div class="kpi-label">{label}</div>'
              f'<div style="font-size:.95rem;font-weight:500;margin-top:.7rem;line-height:1.5">{value}</div>')

# ---- CLIMATE FINANCE --------------------------------------------------------
section("Climate Finance", "Capital behind the commitment",
        "Disclosed financing instruments and funds supporting decarbonisation.")
for col, (label, value, note) in zip(st.columns(4), CLIMATE_FINANCE):
    with col:
        glass(f'<div class="kpi-label">{label}</div>'
              f'<div style="font-size:2.2rem;font-weight:600;margin-top:.8rem">{value}</div>'
              f'<div class="cap" style="margin-top:.7rem;line-height:1.55">{note}</div>')

# ---- VALUE CHAIN ------------------------------------------------------------
section("Value Chain", "From materials to end of life",
        "Mapped upstream and downstream to Tier 1, with Tier 2 identified but not yet mapped.")
l, r = st.columns([3, 2])
with l:
    st.markdown("**Share of total footprint by life-cycle stage**")
    st.write("")
    for stage, share, note in VALUE_CHAIN:
        meter(stage, share, note)
        st.write("")
with r:
    st.markdown("**Suppliers in the Clean Energy Program**")
    fig = go.Figure(go.Scatter(x=SUPPLIERS["year"], y=SUPPLIERS["suppliers"], mode="lines",
                               line=dict(color=GREEN, width=3, shape="spline"),
                               fill="tozeroy", fillcolor="rgba(29,185,122,.14)",
                               hovertemplate="%{x}: %{y} suppliers<extra></extra>"))
    st.plotly_chart(style_fig(fig, 260), use_container_width=True)
    st.caption("Participation has grown more than sevenfold since 2019.")

# ---- PROGRESS OVER TIME -----------------------------------------------------
section("Progress Over Time", "Year over year, in one table",
        "Every disclosure year, normalised to the same basis so the comparison holds.")

table = pd.DataFrame({
    "Fiscal year": "FY" + df["fy"].astype(str),
    "Scope 1": df["scope1"].map("{:,.0f}".format),
    "Scope 2": df["scope2"].map("{:,.0f}".format),
    "Scope 3": df["scope3"].map("{:,.0f}".format),
    "Total": df["total"].map(compact),
    "YoY": df["yoy"].map(lambda v: "—" if v == 0 else f"{v:+.1f}%"),
    "vs 2015": df["vs_base"].map("{:.0f}%".format),
})
st.dataframe(table, hide_index=True, use_container_width=True)

st.write("")
i1, i2 = st.columns(2)
with i1:
    insight(f"Cumulatively the footprint is {abs(cur.vs_base):.0f}% below the fiscal 2015 baseline, leaving "
            f"roughly {75 - abs(cur.vs_base):.0f} percentage points to find in six years — a steeper annual "
            f"rate than any year delivered so far.")
with i2:
    insight("The cleanest leading indicator is supplier committed capacity, which grew faster than any "
            "emissions line fell. If that curve holds, purchased goods and services should bend materially "
            "before 2028.")

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.caption("Built from Apple CDP Climate Change questionnaire disclosures, 2019–2025. Figures are cleaned "
           "and aggregated from the source responses; derived shares and progress indicators are analytical "
           "estimates.")