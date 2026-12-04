import html
import urllib.parse

import streamlit as st
import streamlit.components.v1 as components

import config
import data as D

PAGES = {}  # filled in by app.py on every run


def esc(s):
    return html.escape(str(s))


def rs(n):
    return f"Rs {int(n):,}"


# ----------------------------------------------------------------------------
# Theme
# ----------------------------------------------------------------------------
LIGHT = dict(
    bg="#FAF4E8", surface="#FFFDF8", surface2="#F1E8D5", ink="#1A211E", muted="#5E6A63", head="#0C3C2D",
    primary="#0D4C3C", primary_deep="#0A3A2D", gold="#BF9238", sale="#8B1E2D", line="#E4D9C2", on_primary="#FBF6EA",
)
DARK = dict(
    bg="#08140F", surface="#0F211A", surface2="#16302A", ink="#F1EBDC", muted="#A6B4AA", head="#EBD6A0",
    primary="#1F7A5A", primary_deep="#176247", gold="#D4AE5F", sale="#E4806F", line="#1F3A30", on_primary="#FBF6EA",
)

STATIC_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Manrope:wght@400;500;600;700&family=Noto+Nastaliq+Urdu:wght@500;700&display=swap');

html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--bg) !important; color: var(--ink); font-family: 'Manrope', system-ui, sans-serif; color-scheme: var(--scheme);
}
[data-testid="stHeader"] { background: #FAF4E8 !important; border-bottom: 1px solid #E4D9C2; box-shadow: 0 1px 0 rgba(191,146,56,.35); }
[data-testid="stHeader"] a, [data-testid="stHeader"] button, [data-testid="stHeader"] p, [data-testid="stHeader"] span { color: #0C3C2D !important; font-weight: 600; font-family: 'Manrope', sans-serif; }
[data-testid="stLogo"], .stLogo { height: 3.1rem !important; width: auto !important; max-width: none !important; }
.block-container { max-width: 1180px; padding-top: 1.3rem; padding-bottom: 3rem; }
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }

h1, h2, h3, h4 { font-family: 'Playfair Display', Georgia, serif !important; color: var(--head) !important; font-weight: 600 !important; letter-spacing: 0; }
.stMarkdown p, .stMarkdown li, label, [data-testid="stWidgetLabel"] p, [data-testid="stRadio"] p, [data-testid="stCheckbox"] p { color: var(--ink); }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }

.stTextInput input, .stTextArea textarea, .stNumberInput input {
  background: var(--surface) !important; color: var(--ink) !important; border: 1px solid var(--line) !important; border-radius: 8px;
}
.stTextInput input:focus, .stTextArea textarea:focus { border-color: var(--gold) !important; box-shadow: 0 0 0 1px var(--gold) !important; }
[data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"] { background: var(--surface) !important; border-color: var(--line) !important; }
[data-baseweb="select"] div, [data-baseweb="select"] span, [data-baseweb="select"] input { color: var(--ink) !important; }
[data-baseweb="popover"] ul, [data-baseweb="popover"] [role="listbox"], [data-baseweb="menu"] { background: var(--surface) !important; }
[data-baseweb="popover"] li, [data-baseweb="popover"] li * { color: var(--ink) !important; }
.stNumberInput button { background: var(--surface2) !important; color: var(--ink) !important; }
button[data-baseweb="tab"] p { color: var(--muted); font-weight: 600; }
button[data-baseweb="tab"][aria-selected="true"] p { color: var(--head); }
[data-baseweb="tab-highlight"] { background: var(--gold) !important; height: 3px !important; }
[data-baseweb="tab-border"] { background: var(--line) !important; }
[data-testid="stExpander"] { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; }
[data-testid="stExpander"] summary p, [data-testid="stExpander"] summary span { color: var(--ink) !important; font-weight: 600; }
[data-testid="stFileUploader"] section { background: var(--surface); border: 1px dashed var(--gold); }
[data-testid="stFileUploader"] small, [data-testid="stFileUploader"] span, [data-testid="stFileUploader"] p { color: var(--muted) !important; }
[data-testid="stProgress"] > div > div > div { background-color: var(--gold) !important; }

[data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"], .stLinkButton a {
  border-radius: 8px; border: 1.5px solid var(--primary) !important; background: transparent !important; font-weight: 600; transition: all .15s ease;
}
[data-testid="stBaseButton-secondary"] p, [data-testid="stBaseButton-secondaryFormSubmit"] p, .stLinkButton a p { color: var(--head) !important; }
[data-testid="stBaseButton-secondary"]:hover { background: var(--primary) !important; }
[data-testid="stBaseButton-secondary"]:hover p { color: var(--on-primary) !important; }
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {
  border-radius: 8px; border: 1.5px solid var(--primary) !important; background: var(--primary) !important; font-weight: 600; transition: all .15s ease;
}
[data-testid="stBaseButton-primary"] p, [data-testid="stBaseButton-primaryFormSubmit"] p { color: var(--on-primary) !important; letter-spacing: .2px; }
[data-testid="stBaseButton-primary"]:hover { background: var(--primary-deep) !important; box-shadow: 0 4px 14px rgba(0,0,0,.18); }

[class*="st-key-card_"], [class*="st-key-tile_"], [class*="st-key-panel_"] {
  background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 10px; transition: box-shadow .2s ease, transform .2s ease;
}
[class*="st-key-card_"]:hover, [class*="st-key-tile_"]:hover { box-shadow: 0 10px 28px rgba(12,60,45,.16); transform: translateY(-2px); }
[class*="st-key-panel_"] { padding: 22px; }
[class*="st-key-panel_auth"] { padding: 26px 26px 22px 26px; box-shadow: 0 14px 40px rgba(12,60,45,.18); border-top: 4px solid var(--gold); }
[class*="st-key-card_"] img, [class*="st-key-tile_"] img { border-radius: 8px; }

.strip { background: var(--primary-deep-c); color: #F3EBDA; text-align: center; padding: 8px 14px; border-radius: 8px; font-size: .86rem; margin-bottom: 14px; letter-spacing: .2px; }
.strip b { color: #E7C77B; font-weight: 600; }
.rule { display: flex; align-items: center; gap: 14px; margin: 34px 0 6px 0; }
.rule::before, .rule::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, transparent, var(--gold)); }
.rule::after { background: linear-gradient(270deg, transparent, var(--gold)); }
.rule i { width: 9px; height: 9px; background: var(--gold); transform: rotate(45deg); display: block; }

.hero2 { position: relative; border-radius: 18px; overflow: hidden; min-height: 430px; background-size: cover; background-position: 50% 18%; display: flex; align-items: flex-end; }
.hero2::before { content: ""; position: absolute; inset: 0; background: linear-gradient(95deg, rgba(6,36,27,.96) 0%, rgba(6,36,27,.84) 38%, rgba(6,36,27,.18) 80%); }
.hero2.tall { min-height: 600px; background-position: 50% 8%; }
.hero2.tall::before { background: linear-gradient(180deg, rgba(6,36,27,.30) 0%, rgba(6,36,27,.62) 40%, rgba(6,36,27,.97) 100%); }
.hero-in { position: relative; padding: 36px 38px 40px 38px; max-width: 620px; color: #FBF6EA; }
.kicker { color: #E7C77B; font-size: .78rem; font-weight: 700; letter-spacing: 2.4px; text-transform: uppercase; margin-bottom: 12px; }
.hero2 h1 { color: #FBF6EA !important; font-size: clamp(2.1rem, 4.6vw, 3.7rem); line-height: 1.05; margin: 0 0 14px 0; font-weight: 700 !important; }
.hero2 p { color: #E9E1CF !important; margin: 0 0 8px 0; font-size: 1.04rem; line-height: 1.55; }
.urdu { font-family: 'Noto Nastaliq Urdu', 'Playfair Display', serif; direction: rtl; font-size: 1.4rem; line-height: 2.2; color: #E7C77B !important; }
.pills { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.pills span { border: 1px solid rgba(231,199,123,.55); color: #F3E7C6; font-size: .8rem; font-weight: 600; padding: 5px 12px; border-radius: 99px; background: rgba(6,36,27,.45); }
@media (max-width: 700px) { .hero2::before { background: linear-gradient(180deg, rgba(6,36,27,.55), rgba(6,36,27,.96)); } .hero-in { padding: 24px 22px 28px 22px; } .hero2.tall { min-height: 300px; } }

.cbanner { position: relative; border-radius: 16px; padding: 30px 34px; background: var(--primary-deep-c); color: #FBF6EA; margin-bottom: 18px; overflow: hidden; border-bottom: 4px solid var(--gold); }
.cbanner h1 { color: #FBF6EA !important; margin: 0 0 6px 0; font-size: clamp(1.8rem, 3.6vw, 2.7rem); }
.cbanner p { color: #E9E1CF !important; margin: 3px 0; }
.cbanner .slogan { font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.2rem; color: #E7C77B !important; }

.region-t { color: var(--gold); font-size: .72rem; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase; margin: 8px 0 2px 0; }
.pname { font-family: 'Playfair Display', Georgia, serif; font-size: 1.1rem; font-weight: 600; color: var(--head); line-height: 1.25; min-height: 2.6em; }
.price-row { display: flex; align-items: baseline; gap: 9px; flex-wrap: wrap; margin: 6px 0 4px 0; }
.sale { font-size: 1.2rem; font-weight: 700; color: var(--ink); }
.old { text-decoration: line-through; color: var(--muted); font-size: .92rem; }
.badge { background: var(--sale); color: #FFF6EC; font-size: .72rem; font-weight: 700; padding: 2px 8px; border-radius: 4px; letter-spacing: .3px; }
.pdesc { color: var(--muted); font-size: .88rem; line-height: 1.45; height: 2.9em; overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; margin-bottom: 8px; }
.cust-t { color: var(--primary); font-size: .74rem; font-weight: 700; }
.chip { display: inline-block; background: var(--surface2); color: var(--head); font-size: .76rem; font-weight: 600; padding: 3px 10px; border-radius: 99px; margin-right: 6px; }
.chip.gold { background: var(--gold); color: #261A05; }

.sec-title { margin: 30px 0 4px 0; }
.sec-title::after { content: ""; display: block; width: 48px; height: 3px; background: var(--gold); margin-top: 8px; border-radius: 2px; }
.sec-sub { color: var(--muted); margin: 6px 0 16px 0; }
.region-card { background: var(--surface); border: 1px solid var(--line); border-left: 4px solid var(--gold); border-radius: 10px; padding: 14px 16px; height: 100%; }
.region-card h4 { margin: 0 0 4px 0; font-size: 1.05rem; }
.region-card p { margin: 0; color: var(--muted); font-size: .9rem; line-height: 1.45; }
.promo-card { border-radius: 14px; padding: 20px 22px; background: var(--primary-deep-c); color: #FBF6EA; height: 100%; border-top: 3px solid var(--gold); }
.promo-card h4 { color: #E7C77B !important; margin: 0 0 6px 0; }
.promo-card p { color: #E9E1CF !important; margin: 0; font-size: .93rem; line-height: 1.5; }
.step { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 20px; height: 100%; }
.step .n { font-family: 'Playfair Display', serif; font-size: 2.2rem; color: var(--gold); font-weight: 700; line-height: 1; }
.step h4 { margin: 8px 0 4px 0; }
.step p { margin: 0; color: var(--muted); font-size: .92rem; line-height: 1.5; }
.sum { background: var(--surface2); border: 1px solid var(--line); border-radius: 10px; padding: 12px 16px; line-height: 1.8; }
.sum b { color: var(--head); }
.avatar { width: 112px; height: 112px; border-radius: 50%; object-fit: cover; border: 4px solid var(--gold); }
.avatar-ph { width: 112px; height: 112px; border-radius: 50%; background: var(--primary); color: #FBF6EA; display: flex; align-items: center; justify-content: center; font-size: 2.6rem; font-family: 'Playfair Display', serif; border: 4px solid var(--gold); }
.foot { text-align: center; color: var(--muted); font-size: .88rem; padding: 14px 0 4px 0; }
.foot b { color: var(--head); }
.price-big { font-size: 1.9rem; font-weight: 700; color: var(--ink); }
.note { background: var(--surface2); border-left: 4px solid var(--gold); border-radius: 6px; padding: 10px 14px; font-size: .92rem; color: var(--ink); }
</style>
"""


def init_state():
    st.session_state.setdefault("theme", "light")
    st.session_state.setdefault("cart", [])
    st.session_state.setdefault("cart_step", "cart")


def inject_css():
    t = DARK if st.session_state.get("theme") == "dark" else LIGHT
    scheme = "dark" if st.session_state.get("theme") == "dark" else "light"
    root = (
        "<style>:root{"
        f"--bg:{t['bg']};--surface:{t['surface']};--surface2:{t['surface2']};--ink:{t['ink']};--muted:{t['muted']};"
        f"--head:{t['head']};--primary:{t['primary']};--primary-deep:{t['primary_deep']};--sale:{t['sale']};"
        f"--gold:{t['gold']};--line:{t['line']};--on-primary:{t['on_primary']};--scheme:{scheme};"
        f"--primary-deep-c:{'#0C3C2D' if scheme == 'light' else '#0B2A21'};"
        "}</style>"
    )
    st.markdown(root + STATIC_CSS, unsafe_allow_html=True)


def html_frame(page, height):
    """Embed an HTML page. Uses st.iframe on new Streamlit, components.html on older versions."""
    if hasattr(st, "iframe"):
        st.iframe(page, height=height)
    else:
        components.html(page, height=height)


def scroll_top():
    html_frame(
        "<script>try{var m=window.parent.document.querySelector('[data-testid=\"stMain\"]');"
        "if(m){m.scrollTo({top:0});}window.parent.scrollTo(0,0);}catch(e){}</script>",
        1,
    )


# ----------------------------------------------------------------------------
# Small building blocks
# ----------------------------------------------------------------------------
def ajrak():
    st.markdown("<div class='rule'><i></i></div>", unsafe_allow_html=True)


def top_strip():
    user = st.session_state.get("user") or {}
    name = "" if user.get("guest") else (user.get("name") or "").split(" ")[0]
    hi = f"Salaam, {esc(name)} &nbsp;&middot;&nbsp; " if name else ""
    st.markdown(
        f"<div class='strip'>{hi}Free delivery above <b>{rs(config.FREE_DELIVERY_ABOVE)}</b>"
        f" &nbsp;&middot;&nbsp; Cash on Delivery &nbsp;&middot;&nbsp; Customization on most pieces</div>",
        unsafe_allow_html=True,
    )


def section_title(title, sub=""):
    st.markdown(f"<h2 class='sec-title'>{esc(title)}</h2>", unsafe_allow_html=True)
    if sub:
        st.markdown(f"<p class='sec-sub'>{esc(sub)}</p>", unsafe_allow_html=True)


def hero(title, line, urdu="", kicker="", pills=None, tall=False):
    uri = D.img_uri("hero_banner.jpg")
    k = f"<div class='kicker'>{esc(kicker)}</div>" if kicker else ""
    u = f"<p class='urdu'>{esc(urdu)}</p>" if urdu else ""
    pl = "<div class='pills'>" + "".join(f"<span>{esc(x)}</span>" for x in pills) + "</div>" if pills else ""
    st.markdown(
        f"<div class='hero2{' tall' if tall else ''}' style=\"background-image:url('{uri}')\">"
        f"<div class='hero-in'>{k}<h1>{title}</h1><p>{esc(line)}</p>{u}{pl}</div></div>",
        unsafe_allow_html=True,
    )


def category_banner(cat):
    c = D.CATEGORY_INFO[cat]
    n = sum(1 for p in D.load_products() if p["category"] == cat)
    st.markdown(
        f"<div class='cbanner'><div class='kicker'>{n} pieces</div><h1>{esc(c['title'])}</h1>"
        f"<p class='slogan'>{esc(c['slogan'])}</p><p>{esc(c['sub'])}</p></div>",
        unsafe_allow_html=True,
    )


def whatsapp_ready():
    return "X" not in config.WHATSAPP_NUMBER.upper()


def whatsapp_link(text):
    return f"https://wa.me/{config.WHATSAPP_NUMBER}?text={urllib.parse.quote(text)}"


# ----------------------------------------------------------------------------
# Products
# ----------------------------------------------------------------------------
def open_product(pid):
    st.session_state["view_pid"] = pid
    st.rerun()


def product_card(p, ctx):
    with st.container(key=f"card_{ctx}_{p['id']}"):
        data = D.img_bytes(p["thumb"])
        if data:
            st.image(data, width="stretch")
        old = f"<span class='old'>{rs(p['price'])}</span>" if p["discount"] else ""
        badge = f"<span class='badge'>{p['discount']}% OFF</span>" if p["discount"] else ""
        cust = " &nbsp;&middot;&nbsp; <span class='cust-t'>Customizable</span>" if p["customizable"] else ""
        st.markdown(
            f"<div class='region-t'>{esc(p['region'])}{cust}</div><div class='pname'>{esc(p['name'])}</div>"
            f"<div class='price-row'><span class='sale'>{rs(p['sale'])}</span>{old}{badge}</div>"
            f"<div class='pdesc'>{esc(p['short'])}</div>",
            unsafe_allow_html=True,
        )
        if st.button("View details", key=f"view_{ctx}_{p['id']}", width="stretch"):
            open_product(p["id"])


def product_grid(products, ctx, cols=3):
    for i in range(0, len(products), cols):
        row = st.columns(cols, gap="medium")
        for col, p in zip(row, products[i : i + cols]):
            with col:
                product_card(p, ctx)
        st.write("")


# ----------------------------------------------------------------------------
# Zoom viewer (zoom in / out, drag, thumbnails for different angles)
# ----------------------------------------------------------------------------
VIEWER = """
<style>
*{box-sizing:border-box;font-family:'Manrope',system-ui,sans-serif}
body{margin:0;background:transparent}
#stage{position:relative;height:__SH__px;overflow:hidden;border-radius:14px;background:__BG__;border:1px solid __LINE__;touch-action:none;user-select:none;-webkit-user-select:none}
#main{width:100%;height:100%;object-fit:contain;transform-origin:center center;will-change:transform;display:block}
#ctrl{display:flex;align-items:center;gap:8px;margin:10px 0 8px 0}
.b{border:1.5px solid __GOLD__;background:__BTN__;color:__TXT__;border-radius:9px;padding:7px 13px;font-weight:700;font-size:15px;cursor:pointer}
.b:hover{filter:brightness(.95)}
#zs{flex:1;accent-color:__GOLD__}
#pct{min-width:48px;text-align:right;color:__TXT__;font-size:13px;font-weight:600}
#thumbs{display:flex;gap:8px;flex-wrap:wrap}
.th{width:62px;height:62px;object-fit:cover;border-radius:9px;border:2px solid transparent;cursor:pointer;opacity:.75}
.th.on{border-color:__GOLD__;opacity:1}
#hint{position:absolute;left:10px;bottom:8px;background:rgba(0,0,0,.55);color:#fff;font-size:12px;padding:3px 9px;border-radius:99px;pointer-events:none}
</style>
<div id="stage"><img id="main" draggable="false" alt="product"><div id="hint">Scroll or pinch to zoom, drag to move</div></div>
<div id="ctrl"><button class="b" id="zo">&minus;</button><input type="range" id="zs" min="100" max="400" value="100"><button class="b" id="zi">+</button><span id="pct">100%</span><button class="b" id="rs">Reset</button></div>
<div id="thumbs"></div>
<script>
var imgs=__IMGS__, cur=0, scale=1, tx=0, ty=0;
var main=document.getElementById('main'), stage=document.getElementById('stage'), zs=document.getElementById('zs'), pct=document.getElementById('pct');
function clampT(){var w=stage.clientWidth,h=stage.clientHeight;var mx=Math.max(0,(w*scale-w)/2),my=Math.max(0,(h*scale-h)/2);tx=Math.min(mx,Math.max(-mx,tx));ty=Math.min(my,Math.max(-my,ty));}
function apply(){clampT();main.style.transform='translate('+tx+'px,'+ty+'px) scale('+scale+')';zs.value=Math.round(scale*100);pct.textContent=Math.round(scale*100)+'%';stage.style.cursor=scale>1?'grab':'zoom-in';}
function zoomTo(s,px,py){s=Math.min(4,Math.max(1,s));tx=px-(px-tx)*s/scale;ty=py-(py-ty)*s/scale;scale=s;if(scale===1){tx=0;ty=0;}apply();}
function centerPt(e){var r=stage.getBoundingClientRect();return [e.clientX-r.left-r.width/2,e.clientY-r.top-r.height/2];}
function show(i){cur=i;main.src=imgs[i];scale=1;tx=0;ty=0;apply();var t=document.querySelectorAll('.th');for(var k=0;k<t.length;k++){t[k].className='th'+(k===i?' on':'');}}
var th=document.getElementById('thumbs');
if(imgs.length>1){for(var i=0;i<imgs.length;i++){(function(i){var im=document.createElement('img');im.src=imgs[i];im.className='th';im.onclick=function(){show(i);};th.appendChild(im);})(i);}}
document.getElementById('zi').onclick=function(){zoomTo(scale+0.5,0,0);};
document.getElementById('zo').onclick=function(){zoomTo(scale-0.5,0,0);};
document.getElementById('rs').onclick=function(){scale=1;tx=0;ty=0;apply();};
zs.oninput=function(){zoomTo(zs.value/100,0,0);};
stage.addEventListener('wheel',function(e){e.preventDefault();var p=centerPt(e);zoomTo(scale*(e.deltaY<0?1.15:0.87),p[0],p[1]);},{passive:false});
stage.addEventListener('dblclick',function(e){var p=centerPt(e);zoomTo(scale>1?1:2.5,p[0],p[1]);});
var pts={}, last=null, pinch=0;
stage.addEventListener('pointerdown',function(e){stage.setPointerCapture(e.pointerId);pts[e.pointerId]=e;last=[e.clientX,e.clientY];if(scale>1)stage.style.cursor='grabbing';});
stage.addEventListener('pointermove',function(e){
  if(!pts[e.pointerId])return; pts[e.pointerId]=e; var ids=Object.keys(pts);
  if(ids.length===2){var a=pts[ids[0]],b=pts[ids[1]];var d=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(pinch){var r=stage.getBoundingClientRect();zoomTo(scale*d/pinch,(a.clientX+b.clientX)/2-r.left-r.width/2,(a.clientY+b.clientY)/2-r.top-r.height/2);}pinch=d;return;}
  if(scale>1&&last){tx+=e.clientX-last[0];ty+=e.clientY-last[1];last=[e.clientX,e.clientY];apply();}
});
function up(e){delete pts[e.pointerId];pinch=0;last=null;apply();}
stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);
setTimeout(function(){document.getElementById('hint').style.display='none';},5000);
show(0);
</script>
"""


def zoom_viewer(image_names, height=520):
    import json

    dark = st.session_state.get("theme") == "dark"
    uris = [D.img_uri(n) for n in image_names if D.img_uri(n)]
    if not uris:
        return
    page = (
        VIEWER.replace("__IMGS__", json.dumps(uris))
        .replace("__SH__", str(height))
        .replace("__BG__", "#0B1A14" if dark else "#FFFFFF")
        .replace("__LINE__", "#1F3A30" if dark else "#E4D9C2")
        .replace("__GOLD__", "#D4AE5F" if dark else "#BF9238")
        .replace("__BTN__", "#16302A" if dark else "#FFFDF8")
        .replace("__TXT__", "#F1EBDC" if dark else "#0C3C2D")
    )
    html_frame(page, height + 120)


# ----------------------------------------------------------------------------
# Cart helpers
# ----------------------------------------------------------------------------
def cart():
    return st.session_state.setdefault("cart", [])


def cart_count():
    return sum(i["qty"] for i in cart())


def line_total(item):
    p = D.product_by_id(item["pid"])
    base = p["sale"] * item["qty"]
    fee = config.CUSTOMIZATION_FEE * item["qty"] if item.get("custom") else 0
    return base + fee


def cart_subtotal():
    return sum(line_total(i) for i in cart())


def delivery_for(subtotal):
    return 0 if subtotal >= config.FREE_DELIVERY_ABOVE or subtotal == 0 else config.DELIVERY_CHARGE


def custom_text(custom):
    return "; ".join(f"{k}: {v}" for k, v in (custom or {}).items())


def item_label(item):
    p = D.product_by_id(item["pid"])
    return f"{item['qty']} x {p['name']} ({item['size']}, {item['color']})"


# ----------------------------------------------------------------------------
# Footer
# ----------------------------------------------------------------------------
def footer():
    ajrak()
    c1, c2, c3 = st.columns([1.3, 1, 1.2])
    with c1:
        st.markdown("#### MardAan")
        st.caption(config.TAGLINE + " Heritage menswear from every corner of Pakistan, delivered to your door.")
    with c2:
        st.markdown("#### Shop")
        for key, label in (("shoes", "Shoes"), ("caps", "Caps & Turbans"), ("waistcoats", "Waistcoats & Jackets"), ("shawls", "Shawls & Chadars")):
            if key in PAGES:
                st.page_link(PAGES[key], label=label)
    with c3:
        st.markdown("#### Help")
        st.caption(
            f"Cash on Delivery. Delivery {config.DELIVERY_DAYS_CITY} in main cities. "
            f"{config.RETURN_DAYS}-day exchange. Customization: {config.CUSTOMIZATION_DAYS}."
        )
        if whatsapp_ready():
            st.link_button("Chat on WhatsApp", whatsapp_link("Assalam o Alaikum, I have a question about MardAan."))
        if config.CONTACT_EMAIL:
            st.caption(config.CONTACT_EMAIL)
    st.markdown(
        f"<div class='foot'><b>MardAan</b> | Punjab &#9670; KPK &#9670; Balochistan &#9670; Sindh &#9670; Gilgit-Baltistan &#9670; Kashmir"
        f"<br>{esc(config.URDU_SLOGAN)}</div>",
        unsafe_allow_html=True,
    )
