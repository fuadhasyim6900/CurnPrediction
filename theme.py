"""Shared look for Fuad Hasyim's portfolio apps."""
import streamlit as st

RED, INK, GREY, GREEN, AMBER, BLUE = "#DC2626", "#18181B", "#A1A1AA", "#0F9F6E", "#D97706", "#2563EB"
PALETTE = [RED, INK, AMBER, BLUE, GREEN, GREY]
PORTFOLIO_URL = "https://fuad-hasyim-portfolio.vercel.app/"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
html, body, .stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp button, .stApp h1, .stApp h2, .stApp h3,
.facts, .score, .foot, .kpis, .stApp [data-baseweb] { font-family: 'Plus Jakarta Sans', sans-serif; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1180px; padding: 2.5rem 1.5rem 3rem; }

.hero { background: #18181B; border-radius: 24px; padding: 34px 38px; margin-bottom: 8px; }
.hero h1 { color: #fff; font-size: 2.3rem; font-weight: 800; letter-spacing: -.03em; line-height: 1.15; padding: 0; margin: 0 0 10px; }
.hero p { color: #C4C4CC; font-size: 1rem; line-height: 1.6; max-width: 72ch; margin: 0; }
.facts { display: flex; flex-wrap: wrap; gap: 14px 40px; margin-top: 24px; padding-top: 20px; border-top: 1px solid #3F3F46; }
.facts b, .facts span, .score span, .kpis b, .kpis span { font-family: inherit; }
.facts b { display: block; color: #fff; font-size: 1.15rem; font-weight: 800; }
.facts span { color: #A1A1AA; font-size: .82rem; }

[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [class*="st-key-card"]) { background: #fff; border: 1px solid #E8E8EB; border-radius: 20px; padding: 22px 24px 24px; }
.sec { font-size: 1.05rem; font-weight: 800; color: #18181B; margin: 0 0 6px; }
.sub { font-size: .88rem; line-height: 1.55; color: #63636B; margin: -2px 0 6px; }
[data-testid="stWidgetLabel"] p { font-weight: 600; font-size: .88rem; color: #3F3F46; }
[data-baseweb="select"] > div, [data-testid="stNumberInputContainer"] { background: #F7F7F8; border-radius: 12px; border-color: #E4E4E7; }
[data-testid="stNumberInputContainer"] input { background: #F7F7F8; }

.stButton button, .stDownloadButton button { border-radius: 999px; font-weight: 700; padding: .7rem 1.2rem; }
.stButton button:focus-visible, .stDownloadButton button:focus-visible { outline: 3px solid #FCA5A5; outline-offset: 2px; }
.stTabs [data-baseweb="tab-list"] { gap: 6px; overflow-x: auto; }
.stTabs [data-baseweb="tab"] { padding: 10px 14px; }
.stTabs [data-baseweb="tab"] p { font-weight: 700; font-size: .95rem; }

.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 14px; margin-bottom: 14px; }
.kpis > div { background: #fff; border: 1px solid #E8E8EB; border-radius: 18px; padding: 16px 18px; }
.kpis span { display: block; font-size: .82rem; font-weight: 600; color: #63636B; }
.kpis b { display: block; font-size: 1.5rem; font-weight: 800; letter-spacing: -.02em; color: #18181B; margin-top: 4px; }

.res { border-radius: 16px; padding: 22px; }
.res h2 { font-size: 1.5rem; font-weight: 800; letter-spacing: -.02em; padding: 0; margin: 0 0 6px; }
.res p { margin: 0; font-size: .92rem; line-height: 1.55; }
.res.ok { background: #ECFDF5; } .res.ok h2 { color: #047857; } .res.ok p { color: #065F46; }
.res.mid { background: #FFFBEB; } .res.mid h2 { color: #B45309; } .res.mid p { color: #78350F; }
.res.no { background: #FEF2F2; } .res.no h2 { color: #B91C1C; } .res.no p { color: #7F1D1D; }
.res.idle { background: #F7F7F8; } .res.idle h2 { color: #18181B; font-size: 1.15rem; } .res.idle p { color: #52525B; }
.score { display: flex; justify-content: space-between; font-size: .88rem; font-weight: 600; color: #3F3F46; margin: 18px 0 8px; }
.bar { height: 10px; border-radius: 99px; background: #E4E4E7; position: relative; }
.bar i { display: block; height: 100%; border-radius: 99px; }
.bar u { position: absolute; top: -4px; width: 2px; height: 18px; background: #18181B; }
.acts { margin: 14px 0 0; padding-left: 1.1rem; } .acts li { font-size: .9rem; line-height: 1.5; color: #3F3F46; margin-bottom: 6px; }
.note { font-size: .8rem; line-height: 1.55; color: #63636B; margin: 12px 0 0; }
.foot { text-align: center; font-size: .85rem; color: #63636B; padding-top: 18px; }
.foot a { color: #DC2626; font-weight: 600; text-decoration: none; }

@media (min-width: 900px) { [data-testid="stVerticalBlockBorderWrapper"]:has(> div > .st-key-card_result) { position: sticky; top: 24px; } }
@media (max-width: 640px) { .hero { padding: 26px 22px; } .hero h1 { font-size: 1.75rem; } .kpis { grid-template-columns: 1fr 1fr; } .kpis b { font-size: 1.2rem; } }
</style>
"""


def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def setup(title, icon):
    st.set_page_config(page_title=title, page_icon=icon, layout="wide")
    html(CSS)


def hero(title, text, facts):
    cells = "".join(f"<div><b>{value}</b><span>{label}</span></div>" for value, label in facts)
    html(f'<div class="hero"><h1>{title}</h1><p>{text}</p><div class="facts">{cells}</div></div>')


def card(key):
    return st.container(key=f"card_{key}")


def section(title, text=""):
    html(f'<p class="sec">{title}</p>' + (f'<p class="sub">{text}</p>' if text else ""))


def kpis(items):
    html('<div class="kpis">' + "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in items) + "</div>")


def idle(title, text):
    html(f'<div class="res idle"><h2>{title}</h2><p>{text}</p></div>')


def result(kind, title, text):
    html(f'<div class="res {kind}"><h2>{title}</h2><p>{text}</p></div>')


def score(label, value, kind, marks=(50,)):
    """Probability bar. `value` is 0-1, `marks` are the decision limits in percent."""
    shown = "&lt; 1%" if value < 0.01 else "&gt; 99%" if value > 0.99 else f"{value:.0%}"
    color = {"ok": GREEN, "mid": AMBER, "no": RED}[kind]
    ticks = "".join(f'<u style="left:{m}%"></u>' for m in marks)
    html(
        f'<div class="score"><span>{label}</span><span>{shown}</span></div>'
        f'<div class="bar"><i style="width:{max(value * 100, 2):.0f}%;background:{color}"></i>{ticks}</div>'
    )


def actions(items):
    html('<ul class="acts">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def note(text):
    html(f'<p class="note">{text}</p>')


def footer(code_url):
    html(
        f'<div class="foot">Built by Fuad Hasyim · <a href="{PORTFOLIO_URL}">Portfolio</a> · '
        f'<a href="{code_url}">Source code</a></div>'
    )


def chart(fig, height=340, legend=False, key=None):
    """Draw a Plotly figure in the shared style."""
    fig.update_layout(
        template="plotly_white", height=height, showlegend=legend, title=None,
        margin=dict(l=8, r=8, t=16, b=8), colorway=PALETTE, coloraxis_showscale=False,
        font=dict(family="Plus Jakarta Sans, sans-serif", size=13, color="#3F3F46"),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=1.12, x=0, title=None),
    )
    fig.update_xaxes(gridcolor="#EFEFF1", zeroline=False, automargin=True, ticks="outside", tickcolor="rgba(0,0,0,0)", ticklen=8)
    fig.update_yaxes(gridcolor="#EFEFF1", zeroline=False, automargin=True, ticks="outside", tickcolor="rgba(0,0,0,0)", ticklen=6)
    st.plotly_chart(fig, use_container_width=True, theme=None, key=key, config={"displayModeBar": False})
