# -*- coding: utf-8 -*-
"""
Happy New Year 2027 — a small page made for Rashuu.

Run locally:   streamlit run app.py
Deploy:        push this folder to GitHub, then deploy on share.streamlit.io
               with main file path = app.py
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy New Year, Rashuu ✨",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# Global styles: hide Streamlit chrome, set the midnight background, fonts.
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,800;1,500&family=Poppins:wght@300;400;500;600&display=swap');

    #MainMenu, header, footer { visibility: hidden; }
    .stApp {
        background:
            radial-gradient(900px 500px at 85% -5%, rgba(255,183,197,.20), transparent 60%),
            radial-gradient(800px 500px at 8% 12%, rgba(205,180,255,.16), transparent 60%),
            linear-gradient(180deg, #070b24 0%, #150d33 45%, #241040 100%);
        color: #fff7ec;
        font-family: 'Poppins', sans-serif;
    }
    .block-container { max-width: 980px; padding: 0.4rem 1rem 3rem 1rem; }
    iframe { border: none !important; }

    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(1.7rem, 5vw, 2.5rem);
        font-weight: 700; text-align: center; margin: 2.6rem 0 .4rem 0;
        background: linear-gradient(90deg, #f7c8a0, #ffb7c5, #cdb4ff, #f7c8a0);
        background-size: 200% auto;
        -webkit-background-clip: text; background-clip: text; color: transparent;
        animation: shimmer 5s linear infinite;
    }
    @keyframes shimmer { to { background-position: 200% center; } }
    .section-sub { text-align: center; color: #d9cfee; font-weight: 300;
                   margin-bottom: 1.6rem; font-size: .98rem; }

    .glass {
        background: rgba(255,255,255,.055);
        border: 1px solid rgba(247,200,160,.35);
        border-radius: 22px; padding: 1.8rem 1.6rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 18px 45px rgba(0,0,0,.35);
        animation: fadeUp 1s ease both;
    }
    @keyframes fadeUp { from { opacity: 0; transform: translateY(22px); }
                        to   { opacity: 1; transform: translateY(0); } }

    .letter { font-size: 1.06rem; line-height: 1.9; font-weight: 300; color: #fdf3e3; }
    .letter .dear { font-family: 'Playfair Display', serif; font-size: 1.5rem;
                    color: #ffb7c5; }
    .letter .sign { text-align: right; color: #f7c8a0; font-style: italic; }

    .marquee { overflow: hidden; white-space: nowrap; margin: 2.2rem 0 .4rem 0;
               -webkit-mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent);
                       mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent); }
    .marquee-track { display: inline-block; animation: scrollX 22s linear infinite;
                     font-family: 'Playfair Display', serif; font-size: 1.35rem;
                     color: rgba(247,200,160,.85); }
    @keyframes scrollX { from { transform: translateX(0); }
                         to   { transform: translateX(-50%); } }

    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
            gap: 1rem; }
    .wish-card { text-align: center; padding: 1.5rem 1rem; border-radius: 20px;
        background: rgba(255,255,255,.05); border: 1px solid rgba(205,180,255,.30);
        transition: transform .35s ease, box-shadow .35s ease, border-color .35s ease;
        animation: fadeUp 1s ease both; }
    .wish-card:hover { transform: translateY(-8px) scale(1.02);
        border-color: rgba(247,200,160,.8);
        box-shadow: 0 20px 40px rgba(0,0,0,.4), 0 0 24px rgba(255,183,197,.25); }
    .wish-card .icon { font-size: 2.1rem; }
    .wish-card h3 { font-family: 'Playfair Display', serif; margin: .5rem 0 .35rem 0;
                    color: #f7c8a0; font-size: 1.2rem; }
    .wish-card p { color: #e6def7; font-weight: 300; font-size: .92rem; line-height: 1.65; margin: 0; }

    .finale { text-align: center; padding: 2.6rem 1.4rem; margin-top: 1rem; }
    .finale .big { font-family: 'Playfair Display', serif; font-weight: 800;
        font-size: clamp(1.8rem, 6vw, 3rem); line-height: 1.3;
        background: linear-gradient(90deg, #f7c8a0, #ffb7c5, #cdb4ff);
        -webkit-background-clip: text; background-clip: text; color: transparent; }
    .finale p { color: #e6def7; font-weight: 300; line-height: 1.85; }
    .stSelectbox label, .stTextArea label, .stTextInput label {
        color: #f7c8a0 !important; font-family: 'Poppins', sans-serif; }
    div[data-baseweb="select"] > div, .stTextArea textarea, .stTextInput input {
        background: rgba(255,255,255,.07) !important; color: #fff7ec !important;
        border: 1px solid rgba(247,200,160,.45) !important; border-radius: 14px !important; }
    /* Every button on the page gets the SAME style + animation:
       form submit, normal buttons (WhatsApp / Instagram), link buttons
       (Gmail / open-app links). */
    .stFormSubmitButton button, .stButton button, .stLinkButton a {
        background: linear-gradient(90deg,#f7c8a0,#ffb7c5) !important;
        color: #2a1250 !important; font-weight: 600 !important; border: none !important;
        border-radius: 999px !important; padding: .7rem 2rem !important;
        box-shadow: 0 10px 28px rgba(255,183,197,.35) !important;
        transition: transform .25s ease, box-shadow .25s ease !important;
        text-decoration: none !important; }
    .stFormSubmitButton button:hover, .stButton button:hover,
    .stLinkButton a:hover {
        transform: translateY(-3px) scale(1.03) !important;
        box-shadow: 0 16px 36px rgba(255,183,197,.55) !important;
        color: #2a1250 !important; }
    .stFormSubmitButton button:active, .stButton button:active,
    .stLinkButton a:active {
        transform: scale(.97) !important; }
    .stFormSubmitButton button:focus, .stButton button:focus,
    .stLinkButton a:focus {
        color: #2a1250 !important; outline: none !important;
        box-shadow: 0 0 0 3px rgba(247,200,160,.7),
                    0 10px 28px rgba(255,183,197,.35) !important; }
    .tiny { text-align: center; color: #9d92c4; font-size: .82rem; margin-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 1) HERO — fireworks canvas, rotating nicknames, countdown, EN/TE toggle.
# ----------------------------------------------------------------------------
HERO_HTML = r"""
<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,500&family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Poppins', sans-serif; overflow: hidden; background: transparent; }
  .hero { position: relative; height: 640px; border-radius: 26px; overflow: hidden;
    background:
      radial-gradient(600px 340px at 82% 8%, rgba(255,183,197,.28), transparent 60%),
      radial-gradient(520px 320px at 10% 90%, rgba(205,180,255,.25), transparent 60%),
      linear-gradient(180deg, #05081d 0%, #150d33 55%, #2a1250 100%);
    border: 1px solid rgba(247,200,160,.35);
    box-shadow: 0 24px 60px rgba(0,0,0,.45);
    cursor: pointer; -webkit-tap-highlight-color: transparent; }
  canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
  .moon { position: absolute; top: 34px; right: 42px; width: 64px; height: 64px;
    border-radius: 50%; background: radial-gradient(circle at 35% 35%, #fff8e6, #f7d9a0 70%);
    box-shadow: 0 0 45px 14px rgba(247,217,160,.45); animation: floaty 6s ease-in-out infinite; }
  @keyframes floaty { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
  .content { position: relative; z-index: 3; height: 100%; display: flex;
    flex-direction: column; align-items: center; justify-content: center;
    text-align: center; padding: 24px; color: #fff7ec; }
  .kicker { letter-spacing: .35em; font-size: .72rem; text-transform: uppercase;
    color: #cdb4ff; margin-bottom: 14px; animation: fadeUp 1s .1s ease both; }
  h1 { font-family: 'Playfair Display', serif; font-weight: 800; line-height: 1.12;
    font-size: clamp(2.3rem, 8vw, 4.2rem);
    background: linear-gradient(90deg,#f7c8a0,#ffb7c5,#cdb4ff,#f7c8a0);
    background-size: 200% auto; -webkit-background-clip: text; background-clip: text;
    color: transparent; animation: fadeUp 1s .25s ease both, shimmer 5s linear infinite; }
  @keyframes shimmer { to { background-position: 200% center; } }
  @keyframes fadeUp { from { opacity: 0; transform: translateY(24px); }
                      to { opacity: 1; transform: translateY(0); } }
  .name-line { margin-top: 10px; font-family: 'Playfair Display', serif; font-style: italic;
    font-size: clamp(1.5rem, 5.5vw, 2.3rem); color: #ffd9e2; min-height: 1.4em;
    text-shadow: 0 0 26px rgba(255,183,197,.55); animation: fadeUp 1s .4s ease both; }
  #nick { display: inline-block; transition: opacity .55s ease, transform .55s ease; }
  #nick.out { opacity: 0; transform: translateY(12px) scale(.96); }
  .sub { margin-top: 16px; max-width: 560px; font-weight: 300; line-height: 1.8;
    color: #e9e1fb; font-size: clamp(.95rem, 3.4vw, 1.05rem);
    animation: fadeUp 1s .55s ease both; transition: opacity .4s ease; }
  .count { margin-top: 22px; display: flex; gap: 10px; animation: fadeUp 1s .7s ease both; }
  .count .box { min-width: 66px; padding: 10px 8px; border-radius: 14px;
    background: rgba(255,255,255,.07); border: 1px solid rgba(247,200,160,.4);
    backdrop-filter: blur(6px); }
  .count .num { font-size: 1.45rem; font-weight: 600; color: #f7c8a0; }
  .count .lab { font-size: .62rem; letter-spacing: .22em; text-transform: uppercase; color: #cdb4ff; }
  .here { margin-top: 22px; font-family: 'Playfair Display', serif; font-style: italic;
    font-size: 1.25rem; color: #f7c8a0; display: none; }
  .tap { margin-top: 26px; font-size: .85rem; color: #ffb7c5; letter-spacing: .06em;
    animation: pulse 2.2s ease-in-out infinite; }
  @keyframes pulse { 0%,100% { opacity: .55; } 50% { opacity: 1; } }
  .lang { position: absolute; top: 16px; left: 16px; z-index: 5; display: flex; gap: 6px; }
  .lang button { border: 1px solid rgba(247,200,160,.55); background: rgba(10,8,35,.55);
    color: #f7c8a0; padding: 6px 14px; border-radius: 999px; font-family: 'Poppins';
    font-size: .8rem; cursor: pointer; transition: all .3s; }
  .lang button.active { background: linear-gradient(90deg,#f7c8a0,#ffb7c5); color: #2a1250; font-weight: 600; }
  @media (max-width: 560px) { .hero { height: 600px; } .moon { width: 46px; height: 46px; right: 24px; } }
</style></head><body>
<div class="hero" id="hero">
  <canvas id="sky"></canvas>
  <div class="moon"></div>
  <div class="lang">
    <button id="btnEN" class="active">English</button>
    <button id="btnTE">తెలుగు</button>
  </div>
  <div class="content">
    <div class="kicker" id="kicker">✨ &nbsp;A wish, just for you&nbsp; ✨</div>
    <h1 id="title">Happy New Year<br>2027</h1>
    <div class="name-line"><span id="nick">bangaram</span> <span>🥰✨</span></div>
    <p class="sub" id="sub">Bangaram, may this year be gentle with your heart, kind to your dreams,
       and full of moments that make you smile without even trying 🤗🥰</p>
    <div class="count" id="count">
      <div class="box"><div class="num" id="d">--</div><div class="lab">Days</div></div>
      <div class="box"><div class="num" id="h">--</div><div class="lab">Hours</div></div>
      <div class="box"><div class="num" id="m">--</div><div class="lab">Minutes</div></div>
      <div class="box"><div class="num" id="s">--</div><div class="lab">Seconds</div></div>
    </div>
    <div class="here" id="here">🎆 2027 is here, bangaram — and it already looks brighter with you in it 🎆</div>
    <div class="tap" id="tap">👆 Tap anywhere for fireworks, bangaram 😚 · then scroll, there is more for you ↓</div>
  </div>
</div>
<script>
const canvas = document.getElementById('sky'), ctx = canvas.getContext('2d');
let W, H, stars = [], rockets = [], sparks = [];
const COLORS = ['#f7c8a0','#ffb7c5','#cdb4ff','#fff3d6','#a8e6ff','#ffd166'];
function resize(){ const r = canvas.parentElement.getBoundingClientRect();
  W = canvas.width = r.width; H = canvas.height = r.height;
  stars = Array.from({length: 130}, () => ({x: Math.random()*W, y: Math.random()*H*.85,
    r: Math.random()*1.6+.4, p: Math.random()*Math.PI*2, sp: .008+Math.random()*.02})); }
resize(); addEventListener('resize', resize);
function launch(x){ rockets.push({ x: x ?? (60+Math.random()*(W-120)), y: H+6,
  vy: -(9+Math.random()*3.5), target: 70+Math.random()*H*.42,
  color: COLORS[Math.floor(Math.random()*COLORS.length)] }); }
function burst(x,y,color){ for(let i=0;i<85;i++){ const a=Math.random()*Math.PI*2,
  v=1.2+Math.random()*4.6; sparks.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,
  life:1,decay:.008+Math.random()*.012,color:Math.random()<.75?color:COLORS[Math.floor(Math.random()*COLORS.length)],
  r:1.4+Math.random()*1.8}); } }
function frame(){ ctx.clearRect(0,0,W,H);
  for(const s of stars){ s.p+=s.sp; ctx.globalAlpha=.35+.65*Math.abs(Math.sin(s.p));
    ctx.fillStyle='#fff7ec'; ctx.beginPath(); ctx.arc(s.x,s.y,s.r,0,7); ctx.fill(); }
  ctx.globalAlpha=1;
  rockets = rockets.filter(r=>{ r.y+=r.vy; r.vy+=.12;
    ctx.fillStyle=r.color; ctx.beginPath(); ctx.arc(r.x,r.y,2.6,0,7); ctx.fill();
    if(r.y<=r.target||r.vy>=-1){ burst(r.x,r.y,r.color); return false; } return true; });
  sparks = sparks.filter(p=>{ p.x+=p.vx; p.y+=p.vy; p.vy+=.045; p.vx*=.985; p.life-=p.decay;
    ctx.globalAlpha=Math.max(p.life,0); ctx.fillStyle=p.color;
    ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,7); ctx.fill(); return p.life>0; });
  ctx.globalAlpha=1; requestAnimationFrame(frame); }
frame();
launch(); setTimeout(launch,450); setTimeout(launch,950);
setInterval(()=>{ if(Math.random()<.75) launch(); }, 2100);
document.getElementById('hero').addEventListener('pointerdown', e=>{
  const r=canvas.getBoundingClientRect(); const x=e.clientX-r.left, y=e.clientY-r.top;
  burst(x,y,COLORS[Math.floor(Math.random()*COLORS.length)]);
  setTimeout(()=>burst(x+(Math.random()*90-45),y-40,COLORS[Math.floor(Math.random()*COLORS.length)]),160);
});
// Rotating nicknames
const NICKS=['bangaram','Rashuu','bangaram','rashuluuu','bangaram','bangaraluuu','dear','bangaram'];
let ni=0; const nickEl=document.getElementById('nick');
setInterval(()=>{ nickEl.classList.add('out');
  setTimeout(()=>{ ni=(ni+1)%NICKS.length; nickEl.textContent=NICKS[ni];
    nickEl.classList.remove('out'); },560); }, 2300);
// Countdown to 1 Jan 2027 (visitor's local time)
const target=new Date('2027-01-01T00:00:00');
function tick(){ const diff=target-new Date();
  if(diff<=0){ document.getElementById('count').style.display='none';
    document.getElementById('here').style.display='block'; return; }
  const set=(id,v)=>document.getElementById(id).textContent=String(v).padStart(2,'0');
  set('d',Math.floor(diff/864e5)); set('h',Math.floor(diff/36e5)%24);
  set('m',Math.floor(diff/6e4)%60); set('s',Math.floor(diff/1e3)%60); }
tick(); setInterval(tick,1000);
// Language toggle
const TEXT={
 en:{kicker:'✨ &nbsp;A wish, just for you&nbsp; ✨',title:'Happy New Year<br>2027',
     sub:'Bangaram, may this year be gentle with your heart, kind to your dreams, and full of moments that make you smile without even trying 🤗🥰',
     tap:'👆 Tap anywhere for fireworks, bangaram 😚 · then scroll, there is more for you ↓'},
 te:{kicker:'✨ &nbsp;నీ కోసమే ఈ శుభాకాంక్ష&nbsp; ✨',title:'నూతన సంవత్సర<br>శుభాకాంక్షలు 2027',
     sub:'బంగారం, ఈ ఏడాది నీ మనసుకు మృదువుగా, నీ కలలకు అనుకూలంగా, నువ్వు ప్రయత్నించకుండానే చిరునవ్వు వచ్చే క్షణాలతో నిండిపోవాలి 🤗🥰',
     tap:'👆 బాణాసంచా కోసం ఎక్కడైనా తాకు · తర్వాత కిందికి వెళ్లు, నీ కోసం ఇంకా ఉంది ↓'}};
function setLang(l){ const t=TEXT[l];
  document.getElementById('kicker').innerHTML=t.kicker;
  document.getElementById('title').innerHTML=t.title;
  document.getElementById('sub').textContent=t.sub;
  document.getElementById('tap').textContent=t.tap;
  document.getElementById('btnEN').classList.toggle('active',l==='en');
  document.getElementById('btnTE').classList.toggle('active',l==='te'); }
document.getElementById('btnEN').onclick=e=>{e.stopPropagation();setLang('en');};
document.getElementById('btnTE').onclick=e=>{e.stopPropagation();setLang('te');};
</script></body></html>
"""
components.html(HERO_HTML, height=660)

# ----------------------------------------------------------------------------
# 2) A SMALL LETTER
# ----------------------------------------------------------------------------
st.markdown('<div class="section-title">A small letter for you</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">నీ కోసం ఒక చిన్న లేఖ</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="glass letter">
      <div class="dear">Dear bangaram, 🤗</div><br>
      Can I tell you a small secret, <b>bangaram</b>? ☺️ Some people make a
      year feel special just by being in it — and you, with that smile of
      yours, are dangerously good at it. Seriously, <b>bangaram</b>, one
      smile from you and an ordinary day forgets how to be ordinary 🫠<br><br>
      And <b>bangaram</b>… how can I end this year without saying this?
      <b>Our first-ever date on December 27 was the most memorable and
      happiest moment of my 2026.</b> 🥰 Of all the days this year gave me,
      that one sits closest to my heart — your smile, your presence, and
      that feeling I still carry with me. If 2026 gave me one gift I will
      never stop being grateful for, it was that day with you, <b>bangaram</b> 🤗☺️
      I enjoyed every moment I spent with you that day — sitting beside you
      in the theatre, sharing lunch with you, and simply being with you
      through the whole day. Honestly, <b>bangaram</b>, the movie and the
      food were just excuses; the best part of December 27 was you ☺️🫠
      Here is hoping 2027 gives us many more moments like December 27 —
      because honestly, one was never going to be enough 😚🫠<br><br>
      As 2027 begins, I only wish simple, beautiful things for you: good
      health, a peaceful mind, work that makes you proud, and people around
      you who treat your heart with care. And maybe… a few more moments
      where I get to be the reason behind that smile 😚<br><br>
      May your hardest days become lighter, may your quiet prayers find
      their answers, and may you always find a reason to blush a little.
      Keep shining in your own way, <b>bangaram</b> — the world is softer,
      and honestly a little more distracting, because of you 🥰<br><br>
      Happy New Year, <b>bangaram</b> 😘 This page is small, but the wish
      behind it is not. ✨
      <div class="sign">— someone who melts a little every time you smile 🫠</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 3) NAME RIBBON (marquee)
# ----------------------------------------------------------------------------
ribbon = " &nbsp;✨&nbsp; ".join(
    ["Rashuu", "rashuluuu", "bangaram", "bangaraluuu", "dear"] * 4
)
st.markdown(
    f'<div class="marquee"><div class="marquee-track">{ribbon} &nbsp;✨&nbsp; {ribbon} &nbsp;✨&nbsp;</div></div>',
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 4) FIVE WISHES
# ----------------------------------------------------------------------------
st.markdown('<div class="section-title">Five wishes for your 2027</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">నీ 2027 కోసం ఐదు శుభాకాంక్షలు</div>', unsafe_allow_html=True)

WISHES = [
    ("☺️", "Your Smile", "Warning, bangaram: that smile is distracting 🫠 May it appear more often this year — in photos, in small wins, and for no reason at all."),
    ("🤗", "Your Health", "Strong body, calm mind, deep sleep, bangaram. Take care of yourself — you are precious cargo 😚"),
    ("🥰", "Your Peace", "Less overthinking, more breathing room. May your heart stay light, bangaram — and may I never be a reason it feels heavy."),
    ("🌙", "Your Dreams", "Every dream you quietly carry, bangaram — may this be the year they start walking toward you, one by one 😘"),
    ("🏆", "Your Success", "May your hard work finally get the recognition it deserves, bangaram. I will be cheering the loudest ☺️"),
]
cards = "".join(
    f'<div class="wish-card" style="animation-delay:{i * 0.12}s">'
    f'<div class="icon">{icon}</div><h3>{title}</h3><p>{text}</p></div>'
    for i, (icon, title, text) in enumerate(WISHES)
)
st.markdown(f'<div class="grid">{cards}</div>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# 5) WISH GENERATOR — a new quote every tap (English + Telugu)
# ----------------------------------------------------------------------------
st.markdown('<div class="section-title">Pick a wish, any wish</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Tap the button — a new wish is waiting for you each time</div>',
    unsafe_allow_html=True,
)

GENERATOR_HTML = r"""
<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,500&family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Poppins', sans-serif; background: transparent; }
  .box { position: relative; overflow: hidden; border-radius: 24px; text-align: center;
    padding: 44px 26px 38px; color: #fff7ec;
    background: radial-gradient(500px 260px at 50% -10%, rgba(255,183,197,.25), transparent 65%),
                linear-gradient(160deg, rgba(255,255,255,.07), rgba(255,255,255,.03));
    border: 1px solid rgba(247,200,160,.4); }
  .star { font-size: 2rem; display: inline-block; animation: spinGlow 5s ease-in-out infinite; }
  @keyframes spinGlow { 0%,100% { transform: scale(1) rotate(0deg); }
                        50% { transform: scale(1.18) rotate(20deg); } }
  #quote { font-family: 'Playfair Display', serif; font-style: italic;
    font-size: clamp(1.25rem, 4.6vw, 1.7rem); line-height: 1.65; min-height: 3.4em;
    display: flex; align-items: center; justify-content: center; margin: 14px auto 6px;
    max-width: 640px; transition: opacity .45s ease, transform .45s ease; }
  #quote.out { opacity: 0; transform: translateY(14px); }
  #who { color: #ffb7c5; font-size: .95rem; margin-bottom: 24px; min-height: 1.2em;
    transition: opacity .45s ease; }
  .row { display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; }
  button { border: none; cursor: pointer; font-family: 'Poppins'; border-radius: 999px;
    padding: 13px 28px; font-size: .98rem; transition: transform .25s, box-shadow .25s; }
  button:hover { transform: translateY(-2px); }
  button:active { transform: scale(.97); }
  #draw { background: linear-gradient(90deg,#f7c8a0,#ffb7c5); color: #2a1250; font-weight: 600;
    box-shadow: 0 10px 28px rgba(255,183,197,.35); }
  #langBtn { background: rgba(255,255,255,.08); color: #f7c8a0;
    border: 1px solid rgba(247,200,160,.55); }
  .sparkle { position: absolute; pointer-events: none; font-size: 15px;
    animation: rise 1.5s ease-out forwards; }
  @keyframes rise { from { opacity: 1; transform: translateY(0) scale(1); }
                    to { opacity: 0; transform: translateY(-130px) scale(1.5) rotate(50deg); } }
</style></head><body>
<div class="box" id="box">
  <div class="star">🥰</div>
  <div id="quote"></div>
  <div id="who"></div>
  <div class="row">
    <button id="draw">✨ Give me a wish</button>
    <button id="langBtn">తెలుగులో చూపించు</button>
  </div>
</div>
<script>
const QUOTES = [
 {en:"Bangaram, if smiles were stars, yours would make the whole sky jealous ☺️✨",
  te:"బంగారం, చిరునవ్వులే నక్షత్రాలైతే, నీ చిరునవ్వు చూసి ఆకాశమంతా అసూయపడేది ☺️✨"},
 {en:"My only New Year resolution, bangaram? See you smile more — and be the reason sometimes 😚",
  te:"నా ఏకైక నూతన సంవత్సర తీర్మానం, బంగారం? నువ్వు ఇంకా ఎక్కువ నవ్వడం చూడాలి — కొన్నిసార్లు దానికి కారణం నేనే కావాలి 😚"},
 {en:"Warning, bangaram 🫠 That smile of yours should come with a caution sign. Happy New Year!",
  te:"హెచ్చరిక, బంగారం 🫠 నీ చిరునవ్వుకు ఒక జాగ్రత్త బోర్డు ఉండాలి. నూతన సంవత్సర శుభాకాంక్షలు!"},
 {en:"2027, please be extra kind to my bangaram. She is soft-hearted, sweet, and a little too cute for her own good 🥰",
  te:"2027, నా బంగారం పట్ల చాలా దయగా ఉండు. ఆమె మనసు మృదువైనది, మాట తీయనిది, అందం కొంచెం ఎక్కువే 🥰"},
 {en:"Bangaram, may this year give you a hundred reasons to blush — starting with this page ☺️",
  te:"బంగారం, ఈ ఏడాది నీకు సిగ్గుపడటానికి వంద కారణాలు ఇవ్వాలి — ఈ పేజీతోనే మొదలు ☺️"},
 {en:"Some people enter a year. You, bangaram, make the year worth entering 😘",
  te:"కొందరు ఏడాదిలోకి వస్తారు. నువ్వు, బంగారం, ఆ ఏడాదినే విలువైనదిగా చేస్తావు 😘"},
 {en:"Wishing you health, peace and success, bangaram — and a hug whenever the day feels heavy 🤗",
  te:"నీకు ఆరోగ్యం, ప్రశాంతత, విజయం కలగాలి బంగారం — రోజు భారంగా అనిపించినప్పుడు ఒక కౌగిలింత కూడా 🤗"},
 {en:"Bangaram, your laugh is my favourite notification. May 2027 send it to me often 🫠",
  te:"బంగారం, నీ నవ్వే నాకు అత్యంత ఇష్టమైన నోటిఫికేషన్. 2027 దాన్ని నాకు తరచుగా పంపాలి 🫠"},
 {en:"New year, same wonderful bangaram — just with more reasons to be proud of yourself 🥰",
  te:"కొత్త ఏడాది, అదే అద్భుతమైన బంగారం — కేవలం నీ గురించి నువ్వు గర్వపడే కారణాలు ఇంకా ఎక్కువగా 🥰"},
 {en:"May every door you knock on open easier this year, bangaram. And may my door always be open for you 😚",
  te:"ఈ ఏడాది నువ్వు తట్టే ప్రతి తలుపూ సులభంగా తెరుచుకోవాలి, బంగారం. నా తలుపు నీ కోసం ఎప్పుడూ తెరిచే ఉంటుంది 😚"},
 {en:"Bangaram, if 2027 is a story, I hope I get to be a happy chapter in yours ☺️",
  te:"బంగారం, 2027 ఒక కథ అయితే, నీ కథలో నేను ఒక సంతోషకరమైన అధ్యాయం కావాలని కోరుకుంటున్నాను ☺️"},
 {en:"Cheers to you, bangaram 🥂 May your efforts bloom, your heart rest easy, and your smile stay exactly like that 😘",
  te:"నీకు శుభాకాంక్షలు, బంగారం 🥂 నీ ప్రయత్నాలు వికసించాలి, మనసు ప్రశాంతంగా ఉండాలి, నీ చిరునవ్వు అలాగే ఉండాలి 😘"},
 {en:"Bangaram, may this be the year we hug for the very first time 🙈🤗",
  te:"బంగారం, ఈ ఏడాదే మనం మొదటిసారి కౌగిలించుకునే ఏడాది కావాలి 🙈🤗"},
 {en:"Bangaram, may this be the year we kiss for the very first time 🙈😘",
  te:"బంగారం, ఈ ఏడాదే మనం మొదటిసారి ముద్దు పెట్టుకునే ఏడాది కావాలి 🙈😘"}
];
let lang='en', last=-1;
const q=document.getElementById('quote'), who=document.getElementById('who'),
      box=document.getElementById('box');
function show(i){ q.classList.add('out'); who.style.opacity=0;
  setTimeout(()=>{ q.textContent='“'+QUOTES[i][lang]+'”';
    who.textContent = lang==='en' ? '— for you, bangaram, always 🥰' : '— నీ కోసం, బంగారం, ఎల్లప్పుడూ 🥰';
    q.classList.remove('out'); who.style.opacity=1; }, 450); }
function draw(){ let i; do{ i=Math.floor(Math.random()*QUOTES.length); }while(i===last);
  last=i; show(i); sparkleBurst(); }
function sparkleBurst(){ for(let k=0;k<16;k++){ const s=document.createElement('div');
  s.className='sparkle'; s.textContent=['✨','🥰','😘','🤗','☺️','🫠'][k%6];
  s.style.left=(12+Math.random()*76)+'%'; s.style.bottom='18px';
  s.style.animationDelay=(Math.random()*.35)+'s'; box.appendChild(s);
  setTimeout(()=>s.remove(),2100); } }
document.getElementById('draw').onclick=draw;
document.getElementById('langBtn').onclick=function(){
  lang = lang==='en' ? 'te' : 'en';
  this.textContent = lang==='en' ? 'తెలుగులో చూపించు' : 'Show in English';
  document.getElementById('draw').textContent =
    lang==='en' ? '✨ Give me a wish' : '✨ నాకు ఒక శుభాకాంక్ష ఇవ్వు';
  if(last>=0) show(last); };
last=0; q.textContent='“'+QUOTES[0].en+'”'; who.textContent='— for you, bangaram, always 🥰';
</script></body></html>
"""
components.html(GENERATOR_HTML, height=430)


# ----------------------------------------------------------------------------
# 5b) SEND ME A GIFT — she selects a gift (or types her own) and it is
#     emailed to GIFT_TO_EMAIL. Direct sending needs SMTP details in
#     Streamlit secrets (see README). Without them, the button falls back
#     to opening Gmail directly with the gift already written.
# ----------------------------------------------------------------------------
st.markdown('<div class="section-title">Send me a gift, bangaram 🎁</div>', unsafe_allow_html=True)
st.caption('✨ gift version 7 — matching buttons')
st.markdown(
    '<div class="section-sub">Select a gift for me, or type your own — '
    'then tap the button and it will reach me 🥰</div>',
    unsafe_allow_html=True,
)

GIFT_OPTIONS = [
    "🙈🤗 A hug — our very first one",
    "🙈😘 A kiss — our very first one",
    "☺️ Your smile, sent specially for me",
    "🎬 A movie date, just the two of us",
    "☕ A coffee / tea date with you",
    "🍽️ Lunch together again, like December 27",
    "🚶‍♀️🚶 A long walk and long talks with you",
    "🎵 Your favourite song, dedicated to me",
    "✍️ A small handwritten note from you",
    "📸 A cute selfie of yours, only for me",
    "😘 A flying kiss, bangaram style",
    "✨ Something else — I will type it below",
]

# Where gifts are delivered. To keep this address out of a public GitHub
# repo, set GIFT_TO_EMAIL in Streamlit secrets instead and delete it here.
GIFT_TO_EMAIL = "bss.vihar@gmail.com"

# Optional: fill these in and the page will not need to ask her.
# WhatsApp number with country code, digits only, e.g. "919876543210".
WHATSAPP_NUMBER = ""
# Instagram username without @, e.g. "your_username".
INSTAGRAM_USERNAME = ""


def _secret(name, default=""):
    try:
        return str(st.secrets.get(name, default))
    except Exception:
        return default


def send_gift_email(gift_text, sender_name):
    """Send the gift by SMTP using Streamlit secrets. Returns (ok, message)."""
    import smtplib
    from email.message import EmailMessage

    host = _secret("SMTP_HOST", "smtp.gmail.com")
    port = int(_secret("SMTP_PORT", "587") or 587)
    user = _secret("SMTP_USER")
    password = _secret("SMTP_PASSWORD")  # Gmail App Password, never in code
    to_email = _secret("GIFT_TO_EMAIL", GIFT_TO_EMAIL)
    if not user or not password:
        return False, "smtp_not_configured"

    msg = EmailMessage()
    msg["Subject"] = "🎁 Bangaram sent you a gift!"
    msg["From"] = user
    msg["To"] = to_email
    msg.set_content(
        "Bangaram chose a gift for you from the New Year page.\n\n"
        f"Gift: {gift_text}\n"
        f"From: {sender_name or 'bangaram'}\n\n"
        "Happy New Year 2027! ✨",
        charset="utf-8",
    )
    with smtplib.SMTP(host, port, timeout=20) as server:
        server.starttls()
        server.login(user, password)
        server.send_message(msg)
    return True, "sent"


with st.form("gift_form", clear_on_submit=False):
    selected_gift = st.selectbox("🎁 Select a gift for me, bangaram", GIFT_OPTIONS)
    custom_gift = st.text_area(
        "✍️ Or type your own gift here (this will be sent instead)",
        placeholder="Type your own gift for me, bangaram… 🙈",
        max_chars=500,
    )
    sender_name = st.text_input(
        "Your name (optional)", placeholder="bangaram 🥰", max_chars=60
    )
    submitted = st.form_submit_button("💌 Send me the gift")

if submitted:
    gift_text = custom_gift.strip() or selected_gift
    if gift_text.startswith("✨ Something else") and not custom_gift.strip():
        st.warning("Type your gift in the box above first, bangaram 🙈")
    else:
        # Remember the gift so the delivery buttons below can use it.
        st.session_state["gift_text"] = gift_text
        st.session_state["gift_sender"] = sender_name.strip() or "bangaram"
        st.session_state["gift_delivery"] = None
        try:
            ok, status = send_gift_email(gift_text, sender_name.strip())
        except Exception:
            ok, status = False, "send_failed"
        st.session_state["gift_email_sent"] = ok

if st.session_state.get("gift_text"):
    import re
    import urllib.parse

    gift_text = st.session_state["gift_text"]
    gift_sender = st.session_state.get("gift_sender", "bangaram")

    def clean_gift(text):
        """Repair emojis that arrived as replacement characters."""
        if "\ufffd" not in text:
            return text
        cleaned = text.replace("\ufffd", "").strip()
        lowered = cleaned.lower()
        # Emoji are written as unicode escapes (plain ASCII in this file),
        # so they cannot be corrupted by file encoding anywhere.
        emoji_map = [
            ("hug", "\U0001F648\U0001F917"),        # shy + hug
            ("kiss", "\U0001F648\U0001F618"),       # shy + kiss
            ("smile", "\u263A\uFE0F"),
            ("movie", "\U0001F3AC"),
            ("coffee", "\u2615"),
            ("lunch", "\U0001F37D\uFE0F"),
            ("walk", "\U0001F6B6"),
            ("song", "\U0001F3B5"),
            ("note", "\u270D\uFE0F"),
            ("selfie", "\U0001F4F8"),
            ("flying", "\U0001F618"),
        ]
        for keyword, emoji in emoji_map:
            if keyword in lowered:
                return f"{emoji} {cleaned}"
        return cleaned

    gift_text = clean_gift(gift_text)
    gift_sender = gift_sender.replace("\ufffd", "").strip() or "bangaram"
    gift_message = (
        "\U0001F381 My gift for you: " + gift_text + "\n\n"
        "\u2014 " + gift_sender + " \U0001F970\n"
        "Happy New Year 2027! \u2728"
    )

    if st.session_state.get("gift_email_sent"):
        st.success(
            "Gift sent to my mail! 🎁 Thank you, bangaram — "
            "you just made my New Year 🥰🤗"
        )
    else:
        st.info(
            "Your gift is ready, bangaram 🙈 Choose how to send it to me:"
        )

    # Detect phone vs laptop once, so every delivery section below can
    # show the right (app / web) button first.
    try:
        user_agent = str(st.context.headers.get("User-Agent", ""))
    except Exception:
        user_agent = ""
    is_phone = any(
        word in user_agent for word in ("Android", "iPhone", "iPad", "Mobile")
    )

    # Button order: WhatsApp first, then Instagram, then Gmail.
    col_wa, col_ig, col_gmail = st.columns(3)
    with col_wa:
        if st.button("💬 WhatsApp"):
            st.session_state["gift_delivery"] = "whatsapp"
    with col_ig:
        if st.button("📸 Instagram"):
            st.session_state["gift_delivery"] = "instagram"
    with col_gmail:
        subject = urllib.parse.quote("🎁 A gift for you, from bangaram", safe="", encoding="utf-8")
        body = urllib.parse.quote(gift_message, safe="", encoding="utf-8")
        st.link_button(
            "💌 Gmail",
            f"https://mail.google.com/mail/?view=cm&fs=1&to={GIFT_TO_EMAIL}"
            f"&su={subject}&body={body}",
        )

    delivery = st.session_state.get("gift_delivery")

    if delivery == "whatsapp":
        # Ask for the number, then redirect to WhatsApp with the gift typed.
        number_input = st.text_input(
            "📱 Enter the WhatsApp number to send this gift to "
            "(with country code, e.g. 91XXXXXXXXXX)",
            value=WHATSAPP_NUMBER,
            placeholder="91XXXXXXXXXX",
            max_chars=20,
        )
        digits = re.sub(r"\D", "", number_input or "")
        if len(digits) >= 10:
            encoded = urllib.parse.quote(
                gift_message, safe="", encoding="utf-8"
            )
            # NOTE: WhatsApp's wa.me / api.whatsapp.com landing page corrupts
            # emojis into replacement characters on desktop (verified live).
            # web.whatsapp.com keeps the encoded message intact, so laptop
            # users get that link; phone users get the app link.
            # Detect phone vs laptop so the right button comes first.
            # Phone: wa.me opens the WhatsApp app (emojis work there).
            # Laptop: web.whatsapp.com bypasses WhatsApp's landing page,
            # which corrupts emojis into replacement characters.
            web_button = (
                "💬 Open WhatsApp Web and send my gift (laptop)",
                f"https://web.whatsapp.com/send?phone={digits}&text={encoded}",
            )
            app_button = (
                "📱 Open WhatsApp app and send my gift (phone)",
                f"https://wa.me/{digits}?text={encoded}",
            )
            for label, url in (
                [app_button, web_button] if is_phone else [web_button, app_button]
            ):
                st.link_button(label, url)
            st.caption(
                "On a laptop use WhatsApp Web, on a phone use the app — "
                "your gift will already be typed, just press send 🙈"
            )
            st.text_area(
                "If emojis ever look broken, copy your gift from here and paste it in WhatsApp",
                value=gift_message,
                height=120,
                key="gift_copy_text_wa",
            )
        elif number_input:
            st.warning("That number looks incomplete, bangaram — include the country code 🙈")

    if delivery == "instagram":
        # Ask for the Instagram ID, then redirect to that DM.
        # Instagram does not allow pre-filled DMs, so she copies the gift.
        insta_input = st.text_input(
            "📸 Enter the Instagram ID to send this gift to",
            value=INSTAGRAM_USERNAME,
            placeholder="username (without @)",
            max_chars=40,
        )
        username = (insta_input or "").strip().lstrip("@")
        if username:
            st.write("Copy your gift message, bangaram 🙈")
            st.text_area(
                "Your gift message (copy this)",
                value=gift_message,
                height=120,
                key="gift_copy_text",
            )
            safe_username = urllib.parse.quote(
                username, safe="", encoding="utf-8"
            )
            ig_app_button = (
                "📱 Open Instagram app DM and send my gift (phone)",
                f"https://ig.me/m/{safe_username}",
            )
            ig_web_button = (
                "💻 Open Instagram Web DM and send my gift (laptop)",
                "https://www.instagram.com/direct/inbox/",
            )
            for label, url in (
                [ig_app_button, ig_web_button]
                if is_phone
                else [ig_web_button, ig_app_button]
            ):
                st.link_button(label, url)
            st.caption(
                "On a phone use the Instagram app button, on a laptop use "
                "Instagram Web — paste your copied gift in the DM and press send 🥰"
            )

# ----------------------------------------------------------------------------
# 6) SEASONS OF 2027
# ----------------------------------------------------------------------------
st.markdown('<div class="section-title">Your 2027, season by season</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">నీ 2027, ఋతువుల వారీగా</div>', unsafe_allow_html=True)

SEASONS = [
    ("🌸", "Spring", "New beginnings bloom for you, bangaram — fresh energy, fresh hope, same cute smile ☺️"),
    ("☀️", "Summer", "Bright days and brighter news. May your efforts shine, bangaram 😚"),
    ("🍂", "Autumn", "A season of harvest — may you gather the results you worked for."),
    ("❄️", "Winter", "Warm hearts around you and a peaceful end to a beautiful year, bangaram 🤗"),
]
cards = "".join(
    f'<div class="wish-card" style="animation-delay:{i * 0.12}s">'
    f'<div class="icon">{icon}</div><h3>{title}</h3><p>{text}</p></div>'
    for i, (icon, title, text) in enumerate(SEASONS)
)
st.markdown(f'<div class="grid">{cards}</div>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# 7) FINALE
# ----------------------------------------------------------------------------
st.markdown(
    """
    <div class="glass finale">
      <div style="font-size:2rem">🎆 🥰 🎆</div>
      <div class="big">May 2027 be gentle<br>with you, bangaram.</div>
      <p>Thank you for being one of the best parts of the year that passed, bangaram ☺️<br>
      Here is to health, peace, success — and many, many smiles ahead.<br><br>
      <b>Happy New Year, bangaram 😘 · Rashuu · rashuluuu · bangaraluuu · dear</b> ✨</p>
    </div>
    <div class="tiny">Made with a melting heart, just for you, bangaram 🫠 · 2027</div>
    """,
    unsafe_allow_html=True,
)
