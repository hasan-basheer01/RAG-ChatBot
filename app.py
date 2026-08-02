import streamlit as st
import requests
import json

st.set_page_config(
    page_title="AgriAssist AI | Scheme Advisor",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 1. State Management
if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "language" not in st.session_state:
    st.session_state.language = "English"
if "sidebar_open" not in st.session_state:
    st.session_state.sidebar_open = True

# 2. Dynamic Theme Variables
is_dark = st.session_state.theme == "dark"

bg_color = "#0f172a" if is_dark else "#f8fafc"
sidebar_bg = "#1e293b" if is_dark else "#ffffff"
card_bg = "#1e293b" if is_dark else "#ffffff"
text_color = "#f8fafc" if is_dark else "#0f172a"
sub_text_color = "#94a3b8" if is_dark else "#475569"
border_color = "#334155" if is_dark else "#cbd5e1"
badge_bg = "#1e3a8a" if is_dark else "#e0f2fe"
badge_text = "#93c5fd" if is_dark else "#0369a1"
dropdown_bg = "#1e293b" if is_dark else "#ffffff"
button_bg = "#334155" if is_dark else "#f1f5f9"
chat_input_bg = "#1e293b" if is_dark else "#ffffff"
toggle_icon_color = "#f8fafc" if is_dark else "#0f172a"

# 3. Load External CSS File & Apply Dynamic Theme Overrides
def load_css(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        return f.read()

css_code = load_css("styles.css")

theme_override = f"""
<style>
    {css_code}
    
    .stApp {{ background-color: {bg_color} !important; color: {text_color} !important; }}
    [data-testid="stSidebar"] {{ background-color: {sidebar_bg} !important; border-right: 1px solid {border_color}; }}
    
    .stMarkdown, .stMarkdown p, h1, h2, h3, h4, h5, h6, label {{ color: {text_color} !important; }}
    .stCaption, .stCaption p {{ color: {sub_text_color} !important; }}
    
    div[data-baseweb="select"] > div {{ background-color: {card_bg} !important; color: {text_color} !important; border-color: {border_color} !important; }}
    div[data-baseweb="popover"] div, ul[data-baseweb="menu"], li[data-baseweb="option"] {{ background-color: {dropdown_bg} !important; color: {text_color} !important; }}
    
    .stButton > button {{ background-color: {button_bg} !important; color: {text_color} !important; border: 1px solid {border_color} !important; }}
    
    [data-testid="stChatInput"] {{ background-color: {chat_input_bg} !important; border: 1px solid {border_color} !important; }}
    [data-testid="stChatInput"] textarea {{ color: {text_color} !important; }}
    
    [data-testid="stChatMessage"] {{ background-color: {card_bg} !important; border: 1px solid {border_color} !important; color: {text_color} !important; }}
    
    [data-testid="stExpander"] details summary {{ color: {text_color} !important; background-color: {card_bg} !important; }}
    [data-testid="stExpander"] details summary p, [data-testid="stExpander"] details summary svg {{ color: {text_color} !important; fill: {text_color} !important; }}
    
    .source-badge {{ background-color: {badge_bg} !important; color: {badge_text} !important; }}
    
    /* Dynamic styling for the sidebar expand/collapse button */
    [data-testid="stSidebarCollapseButton"] button, 
    [data-testid="collapsedControl"] button,
    [data-testid="stSidebarCollapsedControl"] button,
    button[aria-label="Expand sidebar"],
    button[aria-label="Collapse sidebar"] {{
        background-color: {card_bg} !important;
        border: 1px solid {border_color} !important;
    }}
    
    [data-testid="stSidebarCollapseButton"] svg, 
    [data-testid="collapsedControl"] svg,
    [data-testid="stSidebarCollapsedControl"] svg,
    button[aria-label="Expand sidebar"] svg,
    button[aria-label="Collapse sidebar"] svg {{
        color: {text_color} !important;
        fill: {text_color} !important;
        stroke: {text_color} !important;
    }}
</style>
"""
st.markdown(theme_override, unsafe_allow_html=True)

# 4. Top Navigation Bar (Space left on top-left for sidebar button)
top_space, top_left, top_right = st.columns([0.05, 0.65, 0.30])

with top_left:
    st.markdown("### 🌾 **AgriAssist AI** | Farmer Scheme Advisor")

with top_right:
    c_empty, c1, c2 = st.columns([0.1, 0.45, 0.45])
    
    with c1:
        selected_lang = st.selectbox(
            "🌐 Language",
            options=["English", "Tamil", "Tanglish"],
            index=["English", "Tamil", "Tanglish"].index(st.session_state.language),
            label_visibility="collapsed"
        )
        if selected_lang != st.session_state.language:
            st.session_state.language = selected_lang
            st.rerun()

    with c2:
        selected_theme = st.selectbox(
            "🎨 Theme",
            options=["🌙 Dark", "☀️ Light"],
            index=0 if st.session_state.theme == "dark" else 1,
            label_visibility="collapsed"
        )
        new_theme = "dark" if "Dark" in selected_theme else "light"
        if new_theme != st.session_state.theme:
            st.session_state.theme = new_theme
            st.rerun()

# 5. Sidebar Configuration
if st.session_state.sidebar_open:
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/2823/2823440.png", width=60)
        st.markdown("### **AgriAssist AI**")
        st.caption("Powered by LangChain, LangSmith & GPT-4o-mini")
        st.markdown("---")
        
        st.markdown("#### 💡 Capabilities")
        st.markdown(f"""
        * **LangSmith Active** 🔍
        * **Streaming Tokens** ⚡
        * **Active Mode**: `{st.session_state.theme.upper()}`
        * **Language**: `{st.session_state.language}`
        """)
        st.markdown("---")
        
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

# 6. Complete Multilingual Interface Dictionary
translations = {
    "English": {
        "sub": "Get precise information on subsidies, schemes, and contacts across Tamil Nadu Agriculture.",
        "welcome": "Hello! 👋 I am your Agricultural Welfare Advisor. Ask me anything in English, Tamil, or Tanglish!",
        "prompt_label": "Quick Prompts:",
        "input_placeholder": "Ask a question about farmer schemes...",
        "q1": "🌾 Paddy Seed Subsidy",
        "q2": "🚜 Drip Irrigation Support",
        "q3": "🧪 Soil Health Card Fees",
        "val1": "What is the subsidy for Paddy seeds in Seed Village Scheme?",
        "val2": "What assistance is provided for Drip Irrigation in Oilpalm?",
        "val3": "What is the fee for soil testing and getting a Soil Health Card?",
        "sources_title": "📚 Verified Source Documents",
        "page_prefix": "Page"
    },
    "Tamil": {
        "sub": "தமிழ்நாடு வேளாண் திட்டங்கள் பற்றிய மானியம், தகுதி விவரங்களை உடனுக்குடன் பெறுக.",
        "welcome": "வணக்கம்! 👋 நான் உங்கள் வேளாண் உதவி AI. விதைகள், மானியம் பற்றித் தமிழில் கேட்கலாம்!",
        "prompt_label": "விரைவு வினாக்கள்:",
        "input_placeholder": "வேளாண் திட்டங்கள் குறித்து கேள்வி கேட்கவும்...",
        "q1": "🌾 நெல் விதை மானியம்",
        "q2": "🚜 சொட்டு நீர் பாசன உதவி",
        "q3": "🧪 மண் வள அட்டை கட்டணம்",
        "val1": "விதை கிராம திட்டத்தில் நெல் விதைகளுக்கு எவ்வளவு மானியம் வழங்கப்படுகிறது?",
        "val2": "எண்ணெய் பனை பயிரில் சொட்டு நீர் பாசனத்திற்கு என்ன உதவி வழங்கப்படுகிறது?",
        "val3": "மண் பரிசோதனை செய்து மண் வள அட்டை பெற என்ன கட்டணம்?",
        "sources_title": "📚 சரிபார்க்கப்பட்ட மூல ஆவணங்கள்",
        "page_prefix": "பக்கம்"
    },
    "Tanglish": {
        "sub": "Tamil Nadu Agri schemes oda subsidy & eligibility details ah easy ah therinjukonga.",
        "welcome": "Vanakkam! 👋 Naan unga Agri AI Advisor. Tanglish la edhavadhu kelvi kepoma?",
        "prompt_label": "Quick Prompts:",
        "input_placeholder": "Scheme pathi kelvi kelunga...",
        "q1": "🌾 Paddy Seed Subsidy",
        "q2": "🚜 Drip Irrigation Support",
        "q3": "🧪 Soil Health Card Fees",
        "val1": "Seed Village Scheme la Paddy seeds ku evlo subsidy tharanga?",
        "val2": "Oilpalm drip irrigation ku enna support kidaikkum?",
        "val3": "Soil testing panni Soil Health Card vangara fee evlo?",
        "sources_title": "📚 Verified Reference Documents",
        "page_prefix": "Page"
    }
}

lang_dict = translations.get(st.session_state.language, translations["English"])

st.caption(lang_dict["sub"])

# 7. History Initialization
if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    st.session_state.messages = [
        {"role": "assistant", "content": lang_dict["welcome"]}
    ]

# 8. Render Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message and message["sources"]:
            with st.expander(lang_dict["sources_title"]):
                for src in message["sources"]:
                    st.markdown(
                        f"<span class='source-badge'>{lang_dict['page_prefix']} {src['page']}</span> {src['preview']}", 
                        unsafe_allow_html=True
                    )

# 9. Quick Prompts
st.markdown(f"**{lang_dict['prompt_label']}**")
col1, col2, col3 = st.columns(3)
suggested_query = None

if col1.button(lang_dict["q1"], use_container_width=True):
    suggested_query = lang_dict["val1"]
if col2.button(lang_dict["q2"], use_container_width=True):
    suggested_query = lang_dict["val2"]
if col3.button(lang_dict["q3"], use_container_width=True):
    suggested_query = lang_dict["val3"]

user_query = st.chat_input(lang_dict["input_placeholder"]) or suggested_query

# 10. Streaming API Call Execution
if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        extracted_sources = []

        try:
            res = requests.post(
                "http://127.0.0.1:8000/api/chat/stream",
                json={"query": user_query, "language": st.session_state.language},
                stream=True,
                timeout=60
            )

            for line in res.iter_lines():
                if line:
                    chunk_data = json.loads(line.decode("utf-8"))
                    if chunk_data["type"] == "sources":
                        extracted_sources = chunk_data["data"]
                    elif chunk_data["type"] == "token":
                        full_response += chunk_data["data"]
                        response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)

            if extracted_sources:
                with st.expander(lang_dict["sources_title"]):
                    for src in extracted_sources:
                        st.markdown(
                            f"<span class='source-badge'>{lang_dict['page_prefix']} {src['page']}</span> {src['preview']}", 
                            unsafe_allow_html=True
                        )

            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response,
                "sources": extracted_sources
            })

        except Exception as e:
            st.error(f"⚠️ Connection error: {str(e)}")