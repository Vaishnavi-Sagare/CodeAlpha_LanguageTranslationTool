import streamlit as st
from googletrans import Translator
from gtts import gTTS
import pyperclip
import os
import tempfile

# Set up Streamlit page
st.set_page_config(page_title="Language Translator", layout="centered")
st.title("🌐🔠 Language Translation Tool")

# Language dictionary
languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "Gujarati": "gu",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-CN",
    "Korean": "ko",
    "Russian": "ru",
    "Arabic": "ar"
}

# Target languages (no auto-detect)
language_s = {k: v for k, v in languages.items() if k != "Auto Detect"}

# Text input
text = st.text_area("Enter text to translate:")
source_lang = st.selectbox("Select Source Language", list(languages.keys()))
target_lang = st.selectbox("Select Target Language", list(language_s.keys()))

# Initialize session state
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""
    st.session_state.target_lang_code = ""

# Translate button
if st.button("Translate"):
    if text.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        try:
            translator = Translator()
            translated = translator.translate(
                text,
                src=languages[source_lang],
                dest=language_s[target_lang]
            )

            st.session_state.translated_text = translated.text
            st.session_state.target_lang_code = language_s[target_lang]

            st.success("✅ Translated Text:")
            st.write(st.session_state.translated_text)

        except Exception as e:
            st.error(f"❌ Translation failed: {e}")

# Show actions after translation
if st.session_state.translated_text != "":
    
    # 🔊 Play Audio
    if st.button("🔊 Listen to Translation"):
        try:
            tts = gTTS(text=st.session_state.translated_text, lang=st.session_state.target_lang_code)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
                tts.save(tmp.name)
                with open(tmp.name, "rb") as audio_file:
                    st.audio(audio_file.read(), format="audio/mp3")
        except Exception as e:
            st.error(f"🔊 Audio playback failed: {e}")

    # 📋 Copy to Clipboard
    if st.button("📋 Copy Translation"):
        pyperclip.copy(st.session_state.translated_text)
        st.info("✅ Translation copied to clipboard!")
