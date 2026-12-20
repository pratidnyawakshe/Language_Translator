
import streamlit as st
import base64
from pathlib import Path

from config import APP_NAME, APP_TAGLINE, LANGUAGES
from translator import translate_text
from install_languages import setup_languages

setup_languages()
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# BACKGROUND IMAGE
# --------------------------------------------------

def get_background():
    image_path = Path("assets/translator_background.png")

    if image_path.exists():
        with open(image_path, "rb") as image:
            encoded = base64.b64encode(image.read()).decode()

        return f"""
        background-image:
        linear-gradient(rgba(5, 12, 28, 0.82),
                        rgba(5, 12, 28, 0.88)),
        url("data:image/png;base64,{encoded}");
        """

    return "background: #080D18;"


background_css = get_background()


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(f"""
<style>

.stApp {{
    {background_css}
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

.block-container {{
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

.hero {{
    text-align: center;
    padding: 35px 15px 25px;
    background: rgba(8, 20, 40, 0.75);
    border: 1px solid rgba(0, 217, 255, 0.25);
    border-radius: 20px;
    margin-bottom: 25px;
    box-shadow: 0 0 30px rgba(0, 217, 255, 0.08);
}}

.logo {{
    color: #00D9FF;
    font-size: 42px;
    font-weight: 900;
    letter-spacing: 5px;
    margin-bottom: 5px;
}}

.tagline {{
    color: #C2D5EA;
    font-size: 16px;
}}

.section-title {{
    color: #00D9FF;
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 12px;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: rgba(9, 23, 43, 0.90);
    border: 1px solid rgba(0, 217, 255, 0.25);
    border-radius: 16px;
    padding: 15px;
}}

.stTextArea textarea {{
    background: rgba(5, 15, 30, 0.95) !important;
    color: #EAF4FF !important;
    border: 1px solid #176080 !important;
    border-radius: 12px !important;
    font-size: 16px !important;
}}

.stSelectbox div[data-baseweb="select"] > div {{
    background: #10243B;
    color: white;
    border-color: #176080;
    border-radius: 10px;
}}

.stButton > button {{
    background: linear-gradient(90deg, #007FAD, #00D9FF);
    color: #031522;
    font-weight: 800;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    transition: 0.25s;
}}

.stButton > button:hover {{
    box-shadow: 0 0 18px rgba(0, 217, 255, 0.55);
    transform: translateY(-2px);
}}

.footer {{
    text-align: center;
    color: #91A9C1;
    font-size: 12px;
    padding: 25px 0 5px;
}}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "source_lang" not in st.session_state:
    st.session_state.source_lang = "English"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "Hindi"

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "translation_history" not in st.session_state:
    st.session_state.translation_history = []


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="logo">🌐 LINGUA AI</div>
    <div class="tagline">
        Break Language Barriers. Connect the World.
    </div>
    <p style="color:#00D9FF; font-size:12px; letter-spacing:2px;">
        INTELLIGENT MULTILINGUAL TRANSLATION PLATFORM
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LANGUAGE SELECTION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🌍 SELECT LANGUAGES</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns([5, 1, 5])

with col1:
    st.selectbox(
        "Translate From",
        list(LANGUAGES.keys()),
        key="source_lang"
    )

with col2:
    st.write("")
    st.write("")
    if st.button("⇄", use_container_width=True):
        if st.session_state.source_lang == "Auto Detect":
            st.warning("Choose a source language before swapping.")
        else:
            old_source = st.session_state.source_lang
            st.session_state.source_lang = st.session_state.target_lang
            st.session_state.target_lang = old_source
            st.session_state.translated_text = ""
            st.rerun()

with col3:
    target_languages = [
        language for language in LANGUAGES
        if language != "Auto Detect"
    ]

    st.selectbox(
        "Translate To",
        target_languages,
        key="target_lang"
    )


# --------------------------------------------------
# TRANSLATION INPUT AND OUTPUT
# --------------------------------------------------

left, right = st.columns(2, gap="large")

with left:
    with st.container(border=True):
        st.markdown(
            '<div class="section-title">✍️ YOUR TEXT</div>',
            unsafe_allow_html=True
        )

        input_text = st.text_area(
            "Enter text",
            height=230,
            placeholder="Type or paste the text you want to translate...",
            label_visibility="collapsed",
            key="input_text"
        )

        st.caption(f"Characters: {len(input_text)}")

with right:
    with st.container(border=True):
        st.markdown(
            '<div class="section-title">✨ TRANSLATED TEXT</div>',
            unsafe_allow_html=True
        )

        st.text_area(
            "Translation result",
            value=st.session_state.translated_text,
            height=230,
            placeholder="Your translated text will appear here...",
            disabled=True,
            label_visibility="collapsed"
        )

        st.caption("Your translation appears here.")


# --------------------------------------------------
# TRANSLATE BUTTON
# --------------------------------------------------

st.write("")

button_col1, button_col2, button_col3 = st.columns([1, 2, 1])

with button_col2:
    translate_button = st.button(
        "🚀 TRANSLATE NOW",
        use_container_width=True
    )

if translate_button:

    if not input_text.strip():
        st.warning("Please enter some text first.")

    else:
        source_code = LANGUAGES[st.session_state.source_lang]
        target_code = LANGUAGES[st.session_state.target_lang]

        with st.spinner("Translating your text..."):

            result = translate_text(
                input_text,
                source_code,
                target_code
            )

        if result.startswith("Translation failed:"):
            st.error(result)

        elif result.startswith("Please enter") or result.startswith("Source and target"):
            st.warning(result)

        else:
            st.session_state.translated_text = result

            st.session_state.translation_history.insert(
                0,
                {
                    "source": input_text,
                    "translation": result,
                    "from": st.session_state.source_lang,
                    "to": st.session_state.target_lang
                }
            )

            st.success("Translation completed successfully!")
            st.rerun()


# --------------------------------------------------
# TRANSLATION HISTORY
# --------------------------------------------------

st.write("")

with st.expander("📚 TRANSLATION HISTORY"):

    if st.session_state.translation_history:

        for index, item in enumerate(
            st.session_state.translation_history,
            start=1
        ):

            st.markdown(
                f"**{index}. {item['from']} → {item['to']}**"
            )

            st.write("Original:", item["source"])
            st.write("Translated:", item["translation"])
            st.divider()

    else:
        st.info("Your translation history will appear here.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    LINGUA AI | MULTILINGUAL TRANSLATION PLATFORM
    <br><br>
    DEVELOPED WITH ❤️ BY PRATIDNYA WAKSHE
</div>
""", unsafe_allow_html=True)
