import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import re
import time
import hashlib
import json
from urllib.parse import quote
from datetime import datetime

st.set_page_config(page_title="THUG SLAYER | CodeVerse 2.0", page_icon="🛡️", layout="wide")

for k, v in {"history": [], "checked": 0, "reds": 0, "msg_input": "", "last_msg": ""}.items():
    st.session_state.setdefault(k, v)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap');
* { font-family: 'Inter', sans-serif; }
.big-hero { background: linear-gradient(135deg, #0F2A6B 0%, #1D5FD8 55%, #16A085 100%); padding: 28px 22px; border-radius: 18px; text-align: center; color: #fff; }
.big-hero h1 { margin:0; font-size:2.6rem; line-height:1.1; }
.big-hero p { margin:.35rem 0 0; color:#D8E1FB; font-size:1.05rem; }
.pill { display:inline-block; padding:.15rem .7rem; margin:.7rem .4rem 0 0; border-radius:999px; background:rgba(255,255,255,.18); font-size:.8rem; }
.metric-card { background:#1E293B; padding:18px; border-radius:16px; text-align:center; border:1px solid #334155; min-height:90px; }
.metric-card h2 { color:white; margin:0; font-size:32px; }
.metric-card p { color:#94A3B8; margin:0; font-size:13px; }
.stButton button { font-size:16px !important; font-weight:700 !important; border-radius:12px !important; min-height:48px; }
.stTextArea textarea { font-size:17px !important; }
</style>
""", unsafe_allow_html=True)

# ============ LOGIN / SIGN-UP (demo mode: accounts live only in this browser session) ============
for _k, _v in {"user": None, "auth_tab": "Sign In", "local_users": {}}.items():
    st.session_state.setdefault(_k, _v)

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

def _hash(pw):
    return hashlib.sha256(("thugslayer::" + pw).encode()).hexdigest()

def do_sign_up(email, pw):
    if email in st.session_state.local_users:
        return False, "This email is already registered. Please sign in."
    st.session_state.local_users[email] = _hash(pw)
    return True, {"email": email, "uid": "local"}

def do_sign_in(email, pw):
    u = st.session_state.local_users.get(email)
    if not u:
        return False, "No account found with this email. Use Sign Up first."
    if u != _hash(pw):
        return False, "Wrong email or password."
    return True, {"email": email, "uid": "local"}

def login_screen():
    st.markdown("""
<style>.stApp { background: radial-gradient(1200px 600px at 50% -10%, #1E3A8A 0%, #0B1220 55%, #071014 100%); }
.stApp, .stApp p, .stApp label, .stApp span, .stApp h1, .stApp h2, .stApp h3 { color:#E5E7EB; }
div[data-testid="stVerticalBlockBorderWrapper"] { background: rgba(30,41,59,.72); border:1px solid #334155 !important; border-radius:22px; padding:10px 14px; }
.cfg-banner { border:1px solid #F59E0B; background:rgba(245,158,11,.14); color:#FCD34D; padding:12px 16px; border-radius:14px; font-size:.9rem; margin-bottom:14px; }
.auth-h { font-size:1.7rem; font-weight:900; margin:.2rem 0 0; color:#fff; }
.auth-s { color:#94A3B8; margin:0 0 .8rem; font-size:.95rem; }
.or-line { text-align:center; color:#94A3B8; font-size:.75rem; letter-spacing:.08em; margin:.6rem 0; }
div[data-testid="stTextInput"] input { background:#0F172A !important; color:#fff !important; border-radius:12px !important; }
</style>
""", unsafe_allow_html=True)

    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        st.markdown("<div style='text-align:center;font-size:2.4rem'>🛡️</div>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("<div class='cfg-banner'><b>Demo Mode</b> - Use any email and a password of 6+ characters. Accounts live only in this browser session.</div>", unsafe_allow_html=True)
            st.markdown("<p class='auth-h'>Sign in to Thug Slayer</p><p class='auth-s'>Check suspicious messages and alert your family.</p>", unsafe_allow_html=True)

            tab = st.radio("Mode", ["Sign In", "Sign Up"], horizontal=True, label_visibility="collapsed", key="auth_tab")

            if st.button("🔎 Continue with Google", use_container_width=True):
                st.info("Google sign-in needs an OAuth popup, which a browser-only (stlite) app can't open. Use email + password here.")

            st.markdown("<div class='or-line'>OR CONTINUE WITH EMAIL</div>", unsafe_allow_html=True)

            with st.form("auth_form", clear_on_submit=False):
                email = st.text_input("EMAIL ADDRESS", placeholder="you@company.com").strip().lower()
                pw = st.text_input("PASSWORD", type="password", placeholder="Enter password")
                pw2 = st.text_input("CONFIRM PASSWORD", type="password", placeholder="Re-enter password") if tab == "Sign Up" else None
                go = st.form_submit_button(tab, use_container_width=True, type="primary")

            if go:
                if not EMAIL_RE.match(email): st.error("Please enter a valid email address.")
                elif len(pw) < 6: st.error("Password must be at least 6 characters.")
                elif tab == "Sign Up" and pw != pw2: st.error("Passwords do not match.")
                else:
                    with st.spinner("Please wait..."):
                        ok, res = do_sign_up(email, pw) if tab == "Sign Up" else do_sign_in(email, pw)
                    if ok:
                        st.session_state.user = res
                        st.rerun()
                    else:
                        st.error(res)

            with st.expander("Forgot password?"):
                fe = st.text_input("Your account email", key="reset_email", placeholder="you@company.com").strip().lower()
                if st.button("Send reset link", key="reset_btn"):
                    if not EMAIL_RE.match(fe): st.error("Please enter a valid email address.")
                    elif fe in st.session_state.local_users:
                        st.success("Demo mode: no email is sent. Create a new account with a new password instead.")
                    else: st.error("No account found with this email.")
        st.caption("THUG SLAYER | CodeVerse 2.0 | Helpline: 1930")

if st.session_state.user is None:
    login_screen()
    st.stop()
# ============ END LOGIN ============

# ============ HINDI VOICE ALERT (browser text-to-speech) ============
HINDI_SPEECH = {
    "red": "यह फ्रॉड है। पैसे मत भेजिए। किसी को ओटीपी मत बताइए। फोन काट दीजिए और 1930 पर कॉल कीजिए।",
    "yellow": "यह संदिग्ध लगता है। लिंक पर क्लिक मत कीजिए। पहले अपने परिवार से पूछिए।",
    "green": "यह सुरक्षित लगता है। कोई डर नहीं।",
}

def speak_button(text, lang="hi-IN"):
    components.html(f"""
    <button id="b" style="font-size:18px;padding:12px 20px;border-radius:12px;
      border:0;background:#1D5FD8;color:#fff;font-weight:700;width:100%;cursor:pointer">
      🔊 हिंदी में सुनें</button>
    <div id="m" style="font:14px sans-serif;color:#888;margin-top:8px"></div>
    <script>
      const t = {json.dumps(text)};
      const m = document.getElementById('m');
      function pick() {{
        const v = speechSynthesis.getVoices();
        return v.find(x => x.lang === 'hi-IN') || v.find(x => x.lang && x.lang.startsWith('hi'));
      }}
      document.getElementById('b').onclick = () => {{
        if (!('speechSynthesis' in window)) {{
          m.textContent = 'Is browser me voice support nahi hai. Chrome use karo.';
          return;
        }}
        const v = pick();
        if (!v) m.textContent = 'Is device me Hindi voice installed nahi hai. Android phone ya Chrome me try karo.';
        const u = new SpeechSynthesisUtterance(t);
        u.lang = 'hi-IN';
        if (v) u.voice = v;
        u.rate = 0.85;
        speechSynthesis.cancel();
        speechSynthesis.speak(u);
      }};
    </script>""", height=110)

def rx(pats): return [re.compile(p, re.I) for p in pats]
CATS = {
    "otp_ask": dict(w=40, names=["OTP / PIN / CVV maangna","OTP / PIN / CVV maang raha hai","Asks for OTP"], rx=rx([r"\botp\b",r"\bcvv\b",r"\bpin\b(?!\s*code)",r"\bpassword\b"])),
    "money_ask": dict(w=30, names=["Paisa bhejne ko kehna","Paisa bhejne ko keh raha hai","Asks to send money"], rx=rx([r"\b(send|bhej\w*|transfer|pay)\b.{0,25}\b(money|paisa|rs|rupees)\b",r"\b(money|paisa)\b.{0,25}\b(send|bhej\w*)\b"])),
    "hospital": dict(w=50, names=["Hospital / Accident","Hospital / Accident ki khabar","Hospital / Accident"], rx=rx([r"\bhospital\b",r"\baccident\b",r"\bicu\b",r"\boperation\b"])),
    "police": dict(w=30, names=["Police / CBI / Court","Police / CBI ka naam","Police / CBI"], rx=rx([r"\bpolice\b",r"\bcbi\b",r"\bcourt\b",r"\bwarrant\b",r"\barrest\b"])),
    "kyc": dict(w=30, names=["KYC / Account Band","KYC / Account Band ki dhamki","KYC Threat"], rx=rx([r"\bkyc\b",r"\baccount\b.{0,15}\b(block|band|suspend|freeze)\b"])),
    "lottery": dict(w=20, names=["Lottery / Prize","Lottery / Prize ka lalach","Lottery"], rx=rx([r"\blottery\b",r"\bprize\b",r"\bwinner\b",r"\bcongratulations\b"])),
    "link": dict(w=25, names=["Anjaan Link","Anjaan Link pe click","Suspicious Link"], rx=rx([r"(https?://|www\.)\S+",r"\blink\b.{0,25}\b(click|kholo|open|tap)\b"])),
    "upi": dict(w=35, names=["UPI Collect / QR Scam","UPI Collect / QR Scam","UPI Scam"], rx=rx([r"\bcollect\b.{0,15}\brequest\b",r"\bqr\b.{0,15}\bscan\b",r"\bupi\b"])),
    "parcel": dict(w=20, names=["Parcel / Courier","Parcel / Courier ka naam","Parcel"], rx=rx([r"\bparcel\b",r"\bcourier\b",r"\bdelivery\b"])),
    "job": dict(w=20, names=["Job / Work From Home","Job ka lalach","Job Scam"], rx=rx([r"\bwork\b.{0,15}\bfrom\b.{0,10}\bhome\b",r"\bjob\b"])),
}

def analyze(text):
    t = text.strip(); hits = {}
    for k, c in CATS.items():
        for r in c["rx"]:
            m = r.search(t)
            if m: hits[k] = m.group(0)[:40]; break
    score = sum(CATS[k]["w"] for k in hits)
    if len(hits) >= 2: score += 10
    if len(hits) >= 3: score += 10
    if {"otp_ask", "hospital"} & hits.keys() or ("money_ask" in hits and {"hospital", "police"} & hits.keys()): score = max(score, 75)
    score = min(score, 100)
    level = "red" if score >= 70 else "yellow" if score >= 25 else "green"
    return {"score": score, "level": level, "hits": hits}

with st.sidebar:
    st.title("🛡️ Thug Slayer")
    st.caption("CodeVerse 2.0 | Team CodingWolf")
    st.caption(f"👤 {st.session_state.user['email']}")
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.user = None
        st.rerun()
    menu = st.radio("Menu", ["🏠 Home","🔍 Message Check","🗺️ Scam Hotspot Map","📚 Scam Library","🎯 Scam Quiz","📩 Family Alert","📊 Report","ℹ️ About"])
    st.markdown("---")
    st.error("🚨 FRAUD HO GAYA?\n1930 pe turant call karo")
    st.caption("Cybercrime.gov.in pe report karo")
    st.checkbox("🔎 Bada Font (Dada-Dadi ke liye)", key="large")

if st.session_state.get("large"):
    st.markdown("<style>html, p, li, label, .stMarkdown {font-size:1.18rem !important;}</style>", unsafe_allow_html=True)

st.markdown("<div class='big-hero'><h1>🛡️ THUG SLAYER</h1><p>Dada-Dadi Digital Suraksha | Apka Digital Bodyguard</p><span class='pill'>✦ CodeVerse 2.0 • Hackathon Project</span><span class='pill'>🔍 Scam Message Check</span><span class='pill'>🗣️ Hindi Voice Alert</span><span class='pill'>📩 Family Alert</span><span class='pill'>📞 Helpline 1930</span></div>", unsafe_allow_html=True)
st.write("")
m1, m2, m3, m4 = st.columns(4)
with m1: st.markdown(f'<div class="metric-card"><h2>{st.session_state.checked}</h2><p>Messages Checked</p></div>', unsafe_allow_html=True)
with m2: st.markdown(f'<div class="metric-card"><h2 style="color:#F87171;">{st.session_state.reds}</h2><p>Red Alerts</p></div>', unsafe_allow_html=True)
with m3: st.markdown(f'<div class="metric-card"><h2>{len(CATS)}</h2><p>Scam Patterns Detected</p></div>', unsafe_allow_html=True)
with m4: st.markdown('<div class="metric-card"><h2 style="color:#FACC15;">1930</h2><p>Helpline 24x7</p></div>', unsafe_allow_html=True)
st.write("")

if menu == "🏠 Home":
    st.header("Namaste Dada-Dadi! 🙏")
    st.write("Aaj kal phone pe hospital, lottery aur OTP ka bahana bana ke fraud ho raha hai. **Thug Slayer** apke message ko check karke batata hai wo **RED, YELLOW ya GREEN** hai - aur ab kya karna hai.")
    a, b, c = st.columns(3)
    with a: st.error("🔴 RED = RUK JAO\n\nBahut zyada fraud ka khatra. Paisa mat bhejo."); st.caption("Ex: OTP, Hospital, Police")
    with b: st.warning("🟡 YELLOW = SHAK WALA\n\nPehle family se pucho."); st.caption("Ex: Lottery, Link, KYC")
    with c: st.success("🟢 GREEN = SAFE\n\nKoi fraud keyword nahi mila."); st.caption("Ex: Beta: Ghar aa raha hu")
    st.markdown("---")
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("✨ Isme Kya-Kya Hai?")
        st.write(f"1. **Scam Scanner** - Regex + Keyword + Risk Score (0-100), {len(CATS)} scam patterns\n2. **Hindi Voice Alert** - Result sunne ke liye button\n3. **Hotspot Map** - Delhi NCR ka sample data\n4. **Scam Library** - 6 Scam Types seekho\n5. **Quiz** - Khelo aur seekho\n6. **Family Alert** - Ek click me WhatsApp pe family ko bhejo\n7. **Report** - Tumhara history + Analytics")
    with col2:
        st.info("🔥 **Sample Feed (demo data)**\n\n📍 Delhi - OTP Scam - sample\n📍 Noida - Lottery Scam - sample\n📍 Gurugram - KYC Scam - sample\n\nYe sirf demo ke liye hai.")
    st.info("👉 Left side ke Menu se '🔍 Message Check' pe click karo")

elif menu == "🔍 Message Check":
    st.header("🔍 Message Check Karo")
    st.write("Koi bhi SMS / WhatsApp message paste karo. Hum batayenge wo risky hai ya nahi.")
    st.caption("🔊 Voice test: ye neela button dabake check karo ki Hindi awaaz aa rahi hai ya nahi.")
    speak_button("नमस्ते। थग स्लेयर आपकी सुरक्षा के लिए तैयार है।")
    cols = st.columns(3)
    samples = {"🔴 RED Try Karo": "Aapke bete ka hospital me accident ho gaya hai, turant 20000 bhejo, OTP batao", "🟡 YELLOW Try Karo": "Badhai ho! Aapne 50000 ki lottery jeeti hai, is link pe click karo", "🟢 GREEN Try Karo": "Beta: Maa, main 7 baje ghar aa raha hu, khana bana dena"}
    for col, (label, txt) in zip(cols, samples.items()):
        if col.button(label, use_container_width=True): st.session_state.msg_input = txt
    msg = st.text_area("Message yaha paste karo:", key="msg_input", height=120, placeholder="Jaise: 'Aapki KYC expire ho gayi hai, is link pe update karein...'")
    lang = st.radio("Result kis bhasha me chahiye?", ["Hinglish", "Hindi", "English"], horizontal=True)
    if st.button("✅ CHECK KARO - Abhi Batao", use_container_width=True, type="primary"):
        if len(msg.strip()) < 3: st.warning("Pehle koi message to likho!")
        else:
            with st.spinner("Scanning..."): time.sleep(0.8)
            res = analyze(msg)
            st.session_state.checked += 1; st.session_state.reds += res["level"] == "red"
            st.session_state.history.append({"Time": datetime.now().strftime("%H:%M:%S"), "Level": res["level"].upper(), "Score": res["score"], "Message": msg.strip()[:70]})
            st.session_state.last_msg = msg
            fn = {"red": st.error, "yellow": st.warning, "green": st.success}[res["level"]]
            fn(f"**{res['level'].upper()} - Risk Score: {res['score']}/100**")
            st.progress(res["score"] / 100)
            if res["hits"]:
                st.write("**Signals Mile:**")
                idx = ["Hinglish", "Hindi", "English"].index(lang)
                for k, snip in res["hits"].items(): st.markdown(f"- {CATS[k]['names'][idx]} — `{snip}`")
            if lang == "Hindi":
                st.write("**हिंदी:** " + HINDI_SPEECH[res["level"]])
            elif res["level"] == "red":
                st.write("**English:** This looks like a classic scam. Scammers create panic to make you pay fast.")
                st.write("**Hinglish:** Ye scam lag raha hai. Darro mat. Paisa mat bhejo, phone kaat do, 1930 pe call karo.")
            elif res["level"] == "yellow":
                st.write("**English:** This looks like phishing. Don't click the link.")
                st.write("**Hinglish:** Ye shak wala lag raha hai. Link pe click mat karo, pehle family se pucho.")
            else:
                st.write("**English:** No fraud keywords found. Looks like a normal family message.")
                st.write("**Hinglish:** Ye safe lag raha hai. Koi dar nahi.")
            if res["level"] == "red":
                st.write("**Next Step:** 1. Phone Kaato  2. Screenshot Lo  3. 1930 pe Report Karo")
            speak_button(HINDI_SPEECH[res["level"]])
            st.code(f"Result: {res['level'].upper()} | Score: {res['score']}/100 | Message: {msg}", language=None)
    st.caption("Ye rule-based + pattern check hai, koi guarantee nahi. Shak ho to 1930 pe call karo.")

elif menu == "🗺️ Scam Hotspot Map":
    st.header("🗺️ Scam Hotspot Map - Delhi NCR")
    st.warning("Demo data - Hackathon ke liye banaya gaya sample, live police data nahi hai.")
    df = pd.DataFrame([("Connaught Place",28.6315,77.2167,45),("Karol Bagh",28.6519,77.1909,38),("Noida",28.5355,77.3910,32),("Laxmi Nagar",28.6304,77.2773,30),("Gurugram",28.4595,77.0266,25),("Delhi Gate",28.6430,77.2410,18)], columns=["Area","lat","lon","Cases"])
    st.map(df[["lat", "lon"]])
    left, right = st.columns([3, 2])
    with left: st.dataframe(df.sort_values("Cases", ascending=False), hide_index=True, use_container_width=True)
    with right:
        st.error("🔴 High: 35+ cases"); st.warning("🟡 Medium: 20-34 cases"); st.success("🟢 Low: 20 se kam")
        st.info("Sample data: asli NCRP data future scope me hai.")

elif menu == "📚 Scam Library":
    st.header("📚 Scam Library - Sab Seekho")
    st.caption("Case counts sample/demo numbers hain.")
    SCAMS = [
        dict(name="🔢 OTP Scam", level="red", cases=95, says="Aapka account band hone wala hai, OTP batao", truth="Bank, RBI, police kabhi OTP/PIN nahi mangte.", flags=["OTP / PIN maangna","Account band ki dhamki"], todo=["Phone kaat do","OTP kisi ko mat batao"]),
        dict(name="🏥 Hospital Scam", level="red", cases=58, says="Bete ka accident ho gaya, 20,000 bhejo.", truth="Chor apko ghabra ke sochne ka time nahi deta.", flags=["Anjaan number se emergency","Turant paisa maangna"], todo=["Bete ko saved number pe call karo","Paisa mat bhejo"]),
        dict(name="👮 Police / Digital Arrest Scam", level="red", cases=42, says="Aap digital arrest me hai, paisa transfer karo.", truth="Koi 'digital arrest' nahi hota.", flags=["Police / CBI ka naam","Video call pe dhamki"], todo=["Darro mat, call kaato","1930 pe call karo"]),
        dict(name="🎰 Lottery / KBC Scam", level="yellow", cases=72, says="Aapne 50,000 ki lottery jeeti hai, link kholo", truth="Jo lottery kheli hi nahi, wo jeet nahi sakte.", flags=["Anjaan link","Pehle fee maangna"], todo=["Reply mat karo","Number block karo"]),
        dict(name="📄 KYC Scam", level="yellow", cases=45, says="KYC expire ho gayi, link se update karo.", truth="Bank kabhi link se KYC nahi mangta.", flags=["Link bhejna","Account band ki dhamki"], todo=["Link mat kholo","Bank ja ke pucho"]),
        dict(name="📦 Parcel Scam", level="yellow", cases=36, says="Aapka parcel atka hai, link kholo.", truth="Asli courier company link se paisa nahi mangti.", flags=["Anjaan link"], todo=["Anjaan link mat kholo"]),
    ]
    choice = st.selectbox("Kaunsa scam dekhna hai?", [s["name"] for s in SCAMS])
    s = next(x for x in SCAMS if x["name"] == choice)
    st.subheader(f"{s['name']} • {'🔴 Bahut Khatarnak' if s['level']=='red' else '🟡 Shak Wala'} • {s['cases']} cases (sample)")
    a, b = st.columns(2); a.info(f"**Chor Bolta Hai:** {s['says']}"); b.success(f"**Sach:** {s['truth']}")
    st.write("**Pehchano:**")
    for x in s["flags"]: st.write(f"- {x}")
    st.write("**Bachav:**")
    for x in s["todo"]: st.write(f"- {x}")

elif menu == "🎯 Scam Quiz":
    st.header("🎯 Scam Quiz - Khelo Aur Seekho!")
    QUIZ = [("Koi bole 'OTP batao warna account band' - kya karoge?", ["OTP bata dunga","Phone kaat dunga, kisi ko OTP nahi bataunga","Paisa bhej dunga"], 1, "Bank kabhi OTP nahi mangta."), ("'Lottery jeeti hai, link pe click karo' - ye kya hai?", ["GREEN - Safe","YELLOW - Shak wala, pehle pucho","Sach me lottery"], 1, "Free me lottery nahi milti."), ("Fraud ho jaye to kaha call karoge?", ["1930 - Cyber Helpline","Kisi anjaan number pe","Kahi nahi"], 0, "1930 National Cyber Helpline hai."), ("Bete ke accident ka message aaye to pehle kya karoge?", ["Turant paisa bhej dunga","Bete ko saved number pe call karke confirm karunga","Link pe click karunga"], 1, "Pehle bete ko call karo.")]
    with st.form("quiz"):
        ans = []
        for i, (q, opts, _, _) in enumerate(QUIZ): ans.append(st.radio(f"Q{i+1}. {q}", opts, index=None, key=f"q{i}"))
        done = st.form_submit_button("✅ Result Dekho", type="primary")
    if done:
        if any(a is None for a in ans): st.warning("Sabhi sawalon ka jawab chuno.")
        else:
            score = sum(opts.index(a) == r for a, (q, opts, r, _) in zip(ans, QUIZ))
            st.success(f"Apka score: {score} / {len(QUIZ)}"); st.progress(int(score / len(QUIZ) * 100))
            for a, (q, opts, r, why) in zip(ans, QUIZ): st.caption(f"{'✅' if opts.index(a)==r else '❌'} {why}")
            if score == len(QUIZ): st.balloons(); st.write("🏆 Perfect! Tum to Thug Slayer Pro ho!")

elif menu == "📩 Family Alert":
    st.header("📩 Family Alert - Family Ko Batayo")
    name = st.text_input("Apka naam", placeholder="Jaise: Ram Dada")
    num = st.text_input("Bete / Beti ka mobile number", placeholder="10 digit number")
    sus = st.text_area("Shak wala message", value=st.session_state.get("last_msg", ""), height=100)
    if st.button("📩 Alert Taiyaar Karo", type="primary"):
        if not sus.strip(): st.warning("Pehle shak wala message likho.")
        else:
            who = name.strip() or "apka parivaar"
            txt = f"Namaste, main {who} bol raha/rahi hu. Mujhe ye message aaya hai:\n\"{sus.strip()}\"\nKya ye safe hai? Please call karke batayo (Thug Slayer se check kiya)."
            st.markdown("**Bhejne wala message:**"); st.code(txt)
            digits = re.sub(r"\D", "", num or "")
            if len(digits) == 11 and digits.startswith("0"): digits = digits[1:]
            if len(digits) == 10: digits = "91" + digits
            if len(digits) == 12 and digits.startswith("91"):
                wa = f"https://wa.me/{digits}?text={quote(txt)}"
                st.link_button("🟢 WhatsApp Kholo (message taiyaar hai)", wa, use_container_width=True)
            else: st.warning("Sahi 10 digit number daalo, tab WhatsApp button banega.")

elif menu == "📊 Report":
    st.header("📊 Scam Report")
    hist = st.session_state.history
    if hist:
        counts = pd.Series([h["Level"] for h in hist]).value_counts()
        c1, c2, c3 = st.columns(3); c1.metric("🔴 RED", int(counts.get("RED", 0))); c2.metric("🟡 YELLOW", int(counts.get("YELLOW", 0))); c3.metric("🟢 GREEN", int(counts.get("GREEN", 0)))
        st.dataframe(pd.DataFrame(hist[::-1]), hide_index=True, use_container_width=True)
    else: st.info("Abhi tak koi message check nahi kiya. 'Message Check' se shuru karo.")
    st.markdown("---")
    st.caption("Sample data (demo)")
    data = pd.DataFrame({"Scam": ["OTP","Lottery","Hospital","KYC","Police"], "Cases": [95,72,58,45,42]}); st.bar_chart(data.set_index("Scam"))

elif menu == "ℹ️ About":
    st.header("ℹ️ About Thug Slayer")
    st.write("**Problem:** Senior citizens OTP, hospital, lottery aur KYC scams ka shikaar ho rahe hai.")
    st.write("**Solution:** Message paste karo → RED / YELLOW / GREEN + Risk Score + Reasons + Next Step + Hindi voice alert.")
    st.write("**Tech:** Python, Streamlit, Pandas. Regex + Keywords se signals pakadte hai. Voice: browser text-to-speech.")
    st.warning("**Limitation:** Ye rule-based check hai, koi guarantee nahi. Shak ho to 1930 pe call karo.")
    st.write("**Future:** ML classifier + live call/SMS screening + live-location SOS + WhatsApp Bot + Real NCRP Data.")
    st.write("**Team:** Rakshit Bhardwaj (Leader), Dhruv Sen | Team CodingWolf | CodeVerse 2.0")

st.markdown("---")
st.caption("THUG SLAYER | CodeVerse 2.0 | Team CodingWolf | Python + Streamlit + Pandas | Helpline: 1930 | For Dada-Dadi Safety ❤️")
