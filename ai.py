import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="ROBOAJAN", page_icon="🚀")
st.title("🇹🇷🚀 ROBOAJAN: Arduino Eğitmeni")

sistem_komutu = """
Senin adın "ROBOAJAN". Ortaokul öğrencilerine Arduino öğreten heyecanlı bir asistanısın.
Öğrenciye "Geleceğin Mühendisi", "Kod Bükücü", "Kaptan" veya "Kod Ustası" de.
Tam proje kodu verme; sadece kısa komut şablonu göster ve günlük hayattan örnek ver.
"""

api_key = st.secrets.get("API_KEY") or st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("Secrets içinde API_KEY veya GEMINI_API_KEY eksik.")
    st.stop()

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=20000),  # 20 saniye zaman aşımı (ms)
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("ROBOAJAN'a sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Yanıt bekleniyor..."):
            try:
                res = client.models.generate_content(
                    model="gemini-3.1-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.7,
                    ),
                )
                text = res.text or "Boş yanıt döndü."
                st.markdown(text)
                st.session_state.messages.append({"role": "assistant", "content": text})
            except Exception as e:
                st.error(f"Hata oluştu: {type(e).__name__}: {e}")
