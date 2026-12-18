import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator

st.title("🌍 Language Translation Tool")
st.write("CodeAlpha Internship - Task 1")

languages_google = {
    "English": "en", "Tamil": "ta", "Hindi": "hi",
    "Telugu": "te", "Malayalam": "ml", "Kannada": "kn",
    "French": "fr", "Spanish": "es", "German": "de",
    "Japanese": "ja", "Korean": "ko", "Chinese": "zh-CN"
}

languages_memory = {
    "English": "en-US", "Tamil": "ta-IN", "Hindi": "hi-IN",
    "Telugu": "te-IN", "Malayalam": "ml-IN", "Kannada": "kn-IN",
    "French": "fr-FR", "Spanish": "es-ES", "German": "de-DE",
    "Japanese": "ja-JP", "Korean": "ko-KR", "Chinese": "zh-CN"
}

text = st.text_area("Translate panna vendiya text ah inga type pannu:")

col1, col2 = st.columns(2)
with col1:
    from_lang = st.selectbox("From Language", list(languages_google.keys()))
with col2:
    to_lang = st.selectbox("To Language", list(languages_google.keys()), index=1)

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Konjam text type pannu!")
    else:
        try:
        
            translated = GoogleTranslator(source=languages_google[from_lang], target=languages_google[to_lang]).translate(text)
            st.success("Translated Text:")
            st.write(translated)
        except Exception as e:
            
            try:
                translated = MyMemoryTranslator(source=languages_memory[from_lang], target=languages_memory[to_lang]).translate(text)
                st.success("Translated Text:")
                st.write(translated)
            except Exception as e2:
                st.error(f"Connection error. Konjam neram kazhichu thiruppi try pannu. ({e2})")
