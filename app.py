import json
import uuid
from html import escape

import requests
import streamlit as st


_TN_LOGO_URL = "https://upload.wikimedia.org/wikipedia/commons/7/7c/Seal_of_Tamil_Nadu.svg"
_TN_EMBLEM = f'<img src="{_TN_LOGO_URL}" width="50" height="50" alt="Seal of Tamil Nadu" />'
_TN_EMBLEM_SM = f'<img src="{_TN_LOGO_URL}" width="44" height="44" alt="Seal of Tamil Nadu" />'

st.set_page_config(
    page_title="AgriAssist AI | Tamil Nadu Agriculture Scheme Advisor",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _load_css() -> str:
    with open("styles.css", "r", encoding="utf-8") as fh:
        return fh.read()


def _init_session_state() -> None:
    defaults = {
        "theme": "dark",
        "language": "English",
        "chats": {},
        "current_chat_id": None,
        "rename_id": None,
        "show_hero": True,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def new_chat() -> None:
    chat_id = str(uuid.uuid4())[:8]
    st.session_state.chats[chat_id] = {"title": "New Chat", "messages": []}
    st.session_state.current_chat_id = chat_id
    st.session_state.show_hero = True


_init_session_state()

if (
    not st.session_state.chats
    or st.session_state.current_chat_id is None
    or st.session_state.current_chat_id not in st.session_state.chats
):
    new_chat()

D = st.session_state.theme == "dark"

BG = "#0d1117" if D else "#f0fdf4"
SIDEBAR = "#010409" if D else "#ffffff"
CARD = "#161b22" if D else "#ffffff"
CARD2 = "#1c2128" if D else "#f8fafc"
TEXT = "#e6edf3" if D else "#0f172a"
SUB = "#8b949e" if D else "#475569"
BORDER = "#30363d" if D else "#e2e8f0"
INP = "#161b22" if D else "#ffffff"
HOVER = "#21262d" if D else "#f1f5f9"
GREEN = "#3fb950" if D else "#15803d"
GOLD = "#d29922" if D else "#b45309"
BADGE_BG = "#0d2818" if D else "#dcfce7"
BADGE_T = "#3fb950" if D else "#15803d"
PROMPT_BG = "#161b22" if D else "#ffffff"
PROMPT_BD = "#30363d" if D else "#bbf7d0"
PROMPT_TX = "#e6edf3" if D else "#0f172a"
PROMPT_PH = "#9ca3af" if D else "#64748b"
BTN_BG = "rgba(255, 255, 255, 0.08)" if D else "rgba(15, 23, 42, 0.08)"
BTN_HOVER = "rgba(255, 255, 255, 0.14)" if D else "rgba(15, 23, 42, 0.12)"
BTN_TX = "#e6edf3" if D else "#0f172a"
BTN_BD = "rgba(255, 255, 255, 0.12)" if D else "rgba(15, 23, 42, 0.16)"

st.markdown(
    f"""<style>
{_load_css()}
:root{{
    --app-bg:{BG};
    --app-text:{TEXT};
    --app-sidebar:{SIDEBAR};
    --app-card:{CARD};
    --app-card2:{CARD2};
    --app-border:{BORDER};
    --app-input:{INP};
    --app-hover:{HOVER};
    --app-button-bg:{BTN_BG};
    --app-button-hover-bg:{BTN_HOVER};
    --app-button-text:{BTN_TX};
    --app-button-border:{BTN_BD};
    --app-chat-input-bg:{PROMPT_BG};
    --app-chat-input-border:{PROMPT_BD};
}}
.stApp{{background-color:{BG}!important;color:{TEXT}!important;}}
body{{background-color:{BG}!important;}}
[data-testid="stSidebar"]{{background:{SIDEBAR}!important;border-right:1px solid {BORDER}!important;}}
[data-testid="stSidebarContent"]{{background:{SIDEBAR}!important;}}
.stMarkdown p,.stMarkdown span,h1,h2,h3,h4,h5,h6{{color:{TEXT}!important;}}
.stCaption,.stCaption p{{color:{SUB}!important;}}
[data-testid="stChatInput"]{{background:{PROMPT_BG}!important;border:1px solid {PROMPT_BD}!important;}}
[data-testid="stChatInput"] textarea{{color:{PROMPT_TX}!important;background:transparent!important;-webkit-text-fill-color:{PROMPT_TX}!important;}}
[data-testid="stChatInput"] textarea::placeholder{{color:{PROMPT_PH}!important;opacity:1!important;-webkit-text-fill-color:{PROMPT_PH}!important;}}
[data-testid="stChatInput"]:focus-within{{border-color:{GREEN}!important;box-shadow:0 14px 34px rgba(0,0,0,0.18),0 0 0 3px {GREEN}24!important;}}
[data-testid="stChatMessage"]{{background:{CARD}!important;border:1px solid {BORDER}!important;color:{TEXT}!important;}}
[data-testid="stTextInput"] input{{background:{INP}!important;color:{TEXT}!important;border-color:{BORDER}!important;}}
.source-badge{{background:{BADGE_BG}!important;color:{BADGE_T}!important;border:1px solid {GREEN}44!important;}}
.hero-section{{background:linear-gradient(135deg,{GREEN}18,{GOLD}10)!important;border:1px solid {BORDER}!important;}}
.copy-btn{{color:{SUB}!important;border-color:{BORDER}!important;background:transparent!important;}}
.copy-btn:hover{{color:{GREEN}!important;border-color:{GREEN}!important;}}
</style>""",
    unsafe_allow_html=True,
)

TRANSLATIONS = {
    "English": {
        "app_name": "AgriAssist AI",
        "tagline": "Tamil Nadu Agriculture Scheme Assistant",
        "sub_tagline": "AI-Powered Guidance for Farmers · Official Scheme Information",
        "new_chat": "＋ New Chat",
        "search_ph": "Search conversations...",
        "chat_history": "Conversations",
        "no_chats": "No conversations yet",
        "capabilities": "Capabilities",
        "cap1": "RAG-Powered Knowledge Base",
        "cap2": "Real-Time Streaming Responses",
        "cap3": "Multi-Language Support",
        "cap4": "Verified Government Sources",
        "hero_title": "🌾 Tamil Nadu Agriculture\nScheme Assistant",
        "hero_desc": "Get instant AI-guidance on government schemes, subsidies, loans, and benefits for Tamil Nadu farmers.",
        "hb1": "🏛️ Government Schemes",
        "hb2": "🤖 AI Assistant",
        "hb3": "✅ Verified Information",
        "sug_title": "💡 Frequently Asked Questions",
        "sq": [
            "What is PM Kisan scheme eligibility?",
            "How to apply for Crop Insurance (PMFBY)?",
            "Fertilizer subsidy for small & marginal farmers",
            "Drip Irrigation scheme – who can apply?",
        ],
        "cards_title": "🌱 Explore Scheme Categories",
        "cards": [
            ("🏦", "Loan Schemes", "Kisan Credit Card, NABARD, crop loans"),
            ("🛡️", "Crop Insurance", "PMFBY, weather-based coverage"),
            ("💰", "Subsidies", "Seeds, fertilizers, equipment grants"),
            ("📚", "Training & KVK", "ATMA programs, workshops"),
            ("🌾", "Crop Support", "MSP and procurement support"),
            ("📊", "Market Prices", "Mandi rates, FPO support"),
        ],
        "card_queries": [
            "What crop loan schemes are available for Tamil Nadu farmers?",
            "Explain crop insurance schemes available for Tamil Nadu farmers.",
            "What subsidies are available for seeds and fertilizers?",
            "What farmer training programs are available in TN?",
            "What is MSP and crop procurement support for Tamil Nadu farmers?",
            "What are current mandi prices and market schemes for Tamil Nadu farmers?",
        ],
        "input_ph": "Ask about any Tamil Nadu agriculture scheme...",
        "src_title": "📚 Verified Source Documents",
        "pg_pre": "Page",
        "welcome": "Vanakkam! 🌾 I am your Tamil Nadu Agriculture Scheme AI Assistant. Ask about schemes, subsidies, loans, or insurance.",
        "rename": "Rename",
        "delete": "Delete",
        "save": "Save",
        "cancel": "Cancel",
        "copy": "Copy",
        "copied": "Copied!",
        "announce": "📢 PM Kisan updates · 🌾 Kharif 2025 registrations open · 🏦 Zero-interest crop loans active",
        "district": "Select District",
        "quick_label": "⚡ Quick Prompts",
        "q": ["🌾 Paddy Seed", "🚜 Drip Irrigation", "🧪 Soil Health Card"],
        "v": [
            "What subsidy is available for paddy seed in the Seed Village Scheme?",
            "What drip irrigation support is available for oilpalm cultivation?",
            "What is the fee for a Soil Health Card?",
        ],
        "districts": [
            "Select District", "Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem",
            "Tirunelveli", "Erode", "Vellore", "Thanjavur", "Tiruvarur", "Nagapattinam",
            "Cuddalore", "Villupuram", "Kancheepuram", "Dharmapuri", "Krishnagiri", "Namakkal",
            "Karur", "Dindigul", "Theni", "Virudhunagar", "Ramanathapuram", "Sivaganga",
            "Pudukkottai", "Ariyalur", "Perambalur", "Thoothukudi", "Kanyakumari", "Nilgiris",
            "Tiruppur", "Tiruvannamalai", "Ranipet", "Chengalpattu", "Kallakurichi", "Tirupathur",
            "Mayiladuthurai",
        ],
        "season_title": "🌾 Crop Season",
        "kharif": "Kharif 2025",
        "rabi": "Rabi 2025-26",
        "ck": "Paddy · Maize · Groundnut · Cotton",
        "cr": "Wheat · Sorghum · Pulses · Mustard",
    },
    "Tamil": {
        "app_name": "AgriAssist AI",
        "tagline": "தமிழ்நாடு வேளாண் திட்ட உதவியாளர்",
        "sub_tagline": "விவசாயிகளுக்கு AI வழிகாட்டுதல் · அரசு திட்ட தகவல்கள்",
        "new_chat": "＋ புதிய உரையாடல்",
        "search_ph": "உரையாடல்களை தேடுங்கள்...",
        "chat_history": "உரையாடல்கள்",
        "no_chats": "இன்னும் உரையாடல்கள் இல்லை",
        "capabilities": "திறன்கள்",
        "cap1": "RAG-வழி அறிவுத்தளம்",
        "cap2": "நேரலை AI பதில்கள்",
        "cap3": "பல மொழி ஆதரவு",
        "cap4": "சரிபார்க்கப்பட்ட அரசு மூலங்கள்",
        "hero_title": "🌾 தமிழ்நாடு வேளாண்\nதிட்ட உதவியாளர்",
        "hero_desc": "விவசாயிகளுக்கான அரசு திட்டங்கள், மானியங்கள், கடன்கள் மற்றும் சலுகைகள் குறித்து உடனடி AI வழிகாட்டுதல்.",
        "hb1": "🏛️ அரசு திட்டங்கள்",
        "hb2": "🤖 AI உதவியாளர்",
        "hb3": "✅ சரிபார்க்கப்பட்ட தகவல்",
        "sug_title": "💡 அடிக்கடி கேட்கப்படும் கேள்விகள்",
        "sq": ["PM கிசான் திட்டத்திற்கான தகுதி என்ன?", "பயிர் காப்பீட்டிற்கு எப்படி விண்ணப்பிக்கலாம்?"],
        "cards_title": "🌱 திட்ட வகைகளை ஆராயுங்கள்",
        "cards": [
            ("🏦", "கடன் திட்டங்கள்", "கிசான் கிரெடிட் கார்டு, காலாண்டு கடன்கள்"),
            ("🛡️", "பயிர் காப்பீடு", "PMFBY, வானிலை காப்பீடு"),
            ("💰", "மானியங்கள்", "விதைகள், உரங்கள், மானியங்கள்"),
        ],
        "card_queries": ["தமிழ்நாடு விவசாயிகளுக்கு என்ன கடன் திட்டங்கள் உள்ளன?"],
        "input_ph": "தமிழ்நாடு வேளாண் திட்டங்கள் பற்றி கேட்கவும்...",
        "src_title": "📚 சரிபார்க்கப்பட்ட மூல ஆவணங்கள்",
        "pg_pre": "பக்கம்",
        "welcome": "வணக்கம்! 🌾 நான் உங்கள் தமிழ்நாடு வேளாண் திட்ட AI உதவியாளர். திட்டங்கள், மானியங்கள் மற்றும் கடன்கள் பற்றி கேளுங்கள்.",
        "rename": "மறுபெயர்",
        "delete": "நீக்கு",
        "save": "சேமி",
        "cancel": "ரத்து",
        "copy": "நகல்",
        "copied": "நகலெடுக்கப்பட்டது!",
        "announce": "📢 PM கிசான் தகவல்கள் · 🌾 கரீஃப் 2025 பதிவுகள் திறந்துள்ளன",
        "district": "மாவட்டம் தேர்ந்தெடுக்கவும்",
        "quick_label": "⚡ விரைவு வினாக்கள்",
        "q": ["🌾 நெல் விதை", "🚜 சொட்டு நீர்"],
        "v": ["நெல் விதைக்கு என்ன மானியம் உள்ளது?", "சொட்டு நீர் ஆதரவு என்ன?"],
        "districts": ["மாவட்டம் தேர்ந்தெடுக்கவும்", "சென்னை", "கோயம்புத்தூர்", "மதுரை"],
        "season_title": "🌾 பயிர் பருவம்",
        "kharif": "கரீஃப் 2025",
        "rabi": "ரபி 2025-26",
        "ck": "நெல் · சோளம் · நிலக்கடலை · பருத்தி",
        "cr": "கோதுமை · சோளம் · பருப்பு · கடுகு",
    },
}

L = TRANSLATIONS.get(st.session_state.language, TRANSLATIONS["English"])

with st.sidebar:
    st.markdown(
        f"""
        <div class="sidebar-brand">
          <div class="tn-logo-wrap">{_TN_EMBLEM}</div>
          <div class="brand-info">
            <div class="brand-name">{L['app_name']}</div>
            <div class="brand-sub">{L['tagline']}</div>
          </div>
        </div>
        <div class="sidebar-sep"></div>
        """,
        unsafe_allow_html=True,
    )

    if st.button(L["new_chat"], use_container_width=True, key="new_chat_btn"):
        new_chat()
        st.rerun()

    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)

    dist_name = st.selectbox(L["district"], options=L["districts"], label_visibility="collapsed", key="dist_sel")
    if dist_name != L["districts"][0]:
        selected_dist = dist_name
    else:
        selected_dist = "Tamil Nadu"

    st.markdown(
        f"""
        <div class="weather-widget">
          <div class="w-left">
            <span class="w-icon">☀️</span>
            <div><div class="w-temp">28°C</div><div class="w-loc">{selected_dist}</div></div>
          </div>
          <div class="w-right">
            <div class="w-det">💧 65% Humidity</div>
            <div class="w-det">💨 12 km/h Wind</div>
            <div class="w-det w-good">🌱 Good for Farming</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="season-panel">
          <div class="season-title">{L['season_title']}</div>
          <div class="season-row">
            <span class="s-badge kharif">🌱 {L['kharif']}</span>
            <div class="s-crops">{L['ck']}</div>
          </div>
          <div class="season-row" style="margin-top:8px">
            <span class="s-badge rabi">🌾 {L['rabi']}</span>
            <div class="s-crops">{L['cr']}</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-sep"></div>', unsafe_allow_html=True)
    search_query = st.text_input("s", placeholder=L["search_ph"], label_visibility="collapsed", key="chat_search")

    st.markdown(f'<div class="section-label">{L["chat_history"]}</div>', unsafe_allow_html=True)
    chats = st.session_state.chats
    chat_ids = list(chats.keys())
    if search_query:
        chat_ids = [chat_id for chat_id in chat_ids if search_query.lower() in chats[chat_id]["title"].lower()]

    if not chat_ids:
        st.markdown(f'<div class="no-chats">{L["no_chats"]}</div>', unsafe_allow_html=True)
    else:
        for chat_id in reversed(chat_ids):
            active = chat_id == st.session_state.current_chat_id
            title = chats[chat_id]["title"]
            msg_count = len(chats[chat_id]["messages"])
            prefix = "▶️" if active else "·"
            label = f"{prefix} {title[:24]}{'…' if len(title) > 24 else ''}"
            if st.button(label, key=f"sel{chat_id}", use_container_width=True, help=f"{msg_count} messages"):
                st.session_state.current_chat_id = chat_id
                st.session_state.show_hero = (len(chats[chat_id]["messages"]) == 0)
                st.rerun()

    st.markdown('<div class="sidebar-sep"></div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="cap-section">
          <div class="cap-title">{L['capabilities']}</div>
          <div class="cap-item">✅ {L['cap1']}</div>
          <div class="cap-item">⚡ {L['cap2']}</div>
          <div class="cap-item">🌐 {L['cap3']}</div>
          <div class="cap-item">🏛️ {L['cap4']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

_sp, _hl, _hm, _hr = st.columns([0.04, 0.06, 0.58, 0.32])
with _hl:
    st.markdown(f'<div class="hdr-logo">{_TN_EMBLEM_SM}</div>', unsafe_allow_html=True)
with _hm:
    st.markdown(f"""
    <div class="hdr-title-wrap">
      <div class="hdr-main">{L['tagline']}</div>
      <div class="hdr-sub">{L['sub_tagline']}</div>
    </div>""", unsafe_allow_html=True)
with _hr:
    _c1, _c2, _c3 = st.columns([0.08, 0.46, 0.46])
    with _c2:
        lang_options = ["English", "Tamil"]
        current_lang = st.session_state.language
        selected_lang = st.selectbox("l", lang_options, index=lang_options.index(current_lang) if current_lang in lang_options else 0, label_visibility="collapsed", key="lang_sel")
        if selected_lang != st.session_state.language:
            st.session_state.language = selected_lang
            st.rerun()
    with _c3:
        theme_label = "☀️ Light" if D else "🌙 Dark"
        if st.button(theme_label, key="theme_btn", use_container_width=True):
            st.session_state.theme = "light" if D else "dark"
            st.rerun()

st.markdown(f"""
<div class="announce-bar" role="marquee" aria-label="Announcements">
  <span class="announce-ticker">{L['announce']}</span>
</div>""", unsafe_allow_html=True)

chat_id = st.session_state.current_chat_id
messages = st.session_state.chats[chat_id]["messages"]

if st.session_state.show_hero and not messages:
    st.markdown(
        f"""
        <div class="hero-section" role="banner">
          <div class="hero-inner">
            <div class="hero-left">
              <div class="trust-row">
                <span class="trust-badge">{L['hb1']}</span>
                <span class="trust-badge">{L['hb2']}</span>
                <span class="trust-badge">{L['hb3']}</span>
              </div>
              <h1 class="hero-title">{L['hero_title']}</h1>
              <p class="hero-desc">{L['hero_desc']}</p>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f'<div class="section-hdr">{L["cards_title"]}</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for idx, (icon, title, desc) in enumerate(L["cards"]):
        with cols[idx % 3]:
            if st.button(f"{icon} {title}\n{desc}", key=f"card{idx}", use_container_width=True):
                st.session_state.show_hero = False
                st.session_state.chats[chat_id]["title"] = title
                st.session_state.chats[chat_id]["messages"].append({"role": "user", "content": L["card_queries"][idx]})
                st.session_state.chats[chat_id]["messages"].append({"role": "assistant", "content": f"I can help with {title}."})
                st.rerun()

    st.markdown(f'<div class="section-hdr">{L["sug_title"]}</div>', unsafe_allow_html=True)
    for idx, question in enumerate(L["sq"]):
        if st.button(f"❓ {question}", key=f"sq{idx}", use_container_width=True):
            st.session_state.show_hero = False
            st.session_state.chats[chat_id]["title"] = question[:35]
            st.session_state.chats[chat_id]["messages"].append({"role": "user", "content": question})
            st.session_state.chats[chat_id]["messages"].append({"role": "assistant", "content": f"Here is guidance for: {question}"})
            st.rerun()

if messages:
    for idx, message in enumerate(messages):
        avatar = "🧑‍🌾" if message["role"] == "user" else "🌾"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])
            if message["role"] == "assistant" and message.get("sources"):
                with st.expander(L["src_title"]):
                    for src in message["sources"]:
                        st.markdown(f"<span class='source-badge'>{L['pg_pre']} {src['page']}</span> {src['preview']}", unsafe_allow_html=True)
else:
    with st.chat_message("assistant", avatar="🌾"):
        st.markdown(L["welcome"])

st.markdown(f'<div class="quick-label">{L["quick_label"]}</div>', unsafe_allow_html=True)
quick_cols = st.columns(3)
for idx, (label, value) in enumerate(zip(L["q"], L["v"])):
    with quick_cols[idx % 3]:
        if st.button(label, key=f"qp{idx}", use_container_width=True):
            st.session_state.show_hero = False
            st.session_state.chats[chat_id]["messages"].append({"role": "user", "content": value})
            st.session_state.chats[chat_id]["messages"].append({"role": "assistant", "content": f"Here is guidance for: {value}"})
            st.rerun()

user_query = st.chat_input(L["input_ph"])
if user_query:
    st.session_state.show_hero = False
    messages.append({"role": "user", "content": user_query})
    with st.chat_message("user", avatar="🧑‍🌾"):
        st.markdown(user_query)

    with st.chat_message("assistant", avatar="🌾"):
        placeholder = st.empty()
        full_reply = ""
        sources = []
        try:
            response = requests.post(
                "http://127.0.0.1:8000/api/chat/stream",
                json={"query": user_query, "language": st.session_state.language},
                stream=True,
                timeout=20,
            )
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                chunk = json.loads(line.decode("utf-8"))
                if chunk["type"] == "sources":
                    sources = chunk["data"]
                elif chunk["type"] == "token":
                    full_reply += chunk["data"]
                    placeholder.markdown(full_reply + " ▌")
            placeholder.markdown(full_reply or "No answer returned.")
        except Exception as exc:
            full_reply = f"⚠️ Unable to reach the AI server. Ensure the backend is running at http://127.0.0.1:8000.\n\n{exc}"
            placeholder.markdown(full_reply)

    messages.append({"role": "assistant", "content": full_reply, "sources": sources})
    st.rerun()