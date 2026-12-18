import streamlit as st
from deep_translator import MyMemoryTranslator

st.title("🌍 Language Translation Tool")
st.write("CodeAlpha Internship - Task 1")

# MyMemory ku correct ah irukka codes
languages = {
    "English": "en-US",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN",
    "Telugu": "te-IN",
    "Malayalam": "ml-IN",
    "Kannada": "kn-IN",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE",
    "Japanese": "ja-JP",
    "Korean": "ko-KR",
    "Chinese": "zh-CN"
}

text = st.text_area("Translate panna vendiya text ah inga type pannu:")

col1, col2 = st.columns(2)
with col1:
    from_lang = st.selectbox("From Language", list(languages.keys()))
with col2:
    to_lang = st.selectbox("To Language", list(languages.keys()), index=1)

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Konjam text type pannu!")
    else:
        try:
            translated = MyMemoryTranslator(source=languages[from_lang], target=languages[to_lang]).translate(text)
            st.success("Translated Text:")
            st.write(translated)
        except Exception as e:
            st.error(f"Error: {e}")