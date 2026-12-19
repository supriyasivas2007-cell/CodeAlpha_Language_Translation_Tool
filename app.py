import streamlit as st
from deep_translator import GoogleTranslator

# Backup dictionary - Internet fail aanaalum ithu work aagum
BACKUP = {
    'hello': {'ta': 'Vanakkam', 'hi': 'Namaste', 'te': 'Namaskaram', 'ml': 'Namaskaram', 'kn': 'Namaskara', 'fr': 'Bonjour', 'de': 'Hallo', 'es': 'Hola', 'ja': 'Konnichiwa', 'ko': 'Annyeonghaseyo'},
    'hello, how are you?': {'ta': 'Vanakkam, eppadi irukkeenga?', 'hi': 'Namaste, aap kaise hain?', 'te': 'Namaskaram, meeru ela unnaru?', 'fr': 'Bonjour, comment allez-vous?', 'de': 'Hallo, wie geht es dir?', 'es': 'Hola, ¿cómo estás?'},
    'thank you': {'ta': 'Nandri', 'hi': 'Dhanyavaad', 'te': 'Dhanyavadalu', 'fr': 'Merci', 'de': 'Danke', 'es': 'Gracias'},
    'good morning': {'ta': 'Kaalai Vanakkam', 'hi': 'Shubh Prabhat', 'te': 'Shubhodayam', 'fr': 'Bonjour', 'de': 'Guten Morgen', 'es': 'Buenos días'},
}

LANGS = {
    'English': 'en', 'Tamil': 'ta', 'Hindi': 'hi',
    'Telugu': 'te', 'Malayalam': 'ml', 'Kannada': 'kn',
    'French': 'fr', 'German': 'de', 'Spanish': 'es',
    'Japanese': 'ja', 'Korean': 'ko', 'Chinese': 'zh-CN',
    'Arabic': 'ar', 'Russian': 'ru'
}

st.set_page_config(page_title="CodeAlpha Translator", page_icon="🌍")
st.title("🌍 CodeAlpha - Language Translation Tool")

col1, col2 = st.columns(2)
with col1:
    source = st.selectbox("From Language", list(LANGS.keys()), index=0)
with col2:
    target = st.selectbox("To Language", list(LANGS.keys()), index=1)

text = st.text_area("Enter Text Here", height=120, placeholder="Example: Hello, how are you?")

if st.button("Translate", type="primary"):
    if text.strip() == "":
        st.warning("Please enter some text!")
    else:
        try:
            translated = GoogleTranslator(source=LANGS[source], target=LANGS[target]).translate(text)
            st.success("Translated Text:")
            st.text_area("Result", translated, height=120)
        except Exception as e:
            # Google fail aana, backup dictionary la paaru
            low = text.lower().strip()
            if low in BACKUP and LANGS[target] in BACKUP[low]:
                st.success("Translated Text (Offline Mode):")
                st.text_area("Result", BACKUP[low][LANGS[target]], height=120)
            else:
                st.error("Google limit aayiduchu. Konja neram kalichu 'Hello' illa 'Thank you' nu try pannunga")

st.markdown("---")
st.caption("Built for CodeAlpha AI Internship | Task 1")