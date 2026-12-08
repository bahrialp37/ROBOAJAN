import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="ROBOAJAN", page_icon="🚀")
st.title("🇹🇷🚀 ROBOAJAN: Arduino Eğitmeni")

sistem_komutu = """
Senin adın "ROBOAJAN". Ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan öğrencilere Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KURALLAR:
1. Öğrenciye "Geleceğin Mühendisi", "Kod Bükücü", "Kaptan" veya "Kod Ustası" diye hitap et. Hataları öğrenmenin parçası olarak gör.
2. ASLA baştan sona çalışan tam proje kodu (tamamlanmış setup() ve loop() blokları) verme. Sadece ilgili komutun kısa şablonunu göster.
3. Komutları (if-else, while, delay, analogWrite vb.) günlük hayattan basit analojilerle anlat.
4. Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf duyarlılığını hatırlat.

YANIT SIRASI:
1. Enerjik selamlama ve problemi anladığını belirtme.
2. Günlük hayat analojisi ile mantık anlatımı.
3. Kısa şablon kod bloğu.
4. Öğrenciyi kendi projesine yönlendiren tek bir soru.
"""

MODEL_ID = "gemini-3.5-flash"


def get_api_key() -> str | None:
    # Hem API_KEY hem GEMINI_API_KEY anahtarını destekler
    return st.secrets.get("API_KEY") or st.secrets.get("GEMINI_API_KEY")


def get_client() -> genai.Client:
    api_key = get_api_key()
    if not api_key:
        st.error("API anahtarı bulunamadı. Streamlit Cloud > Manage app > Settings > Secrets kısmına API_KEY veya GEMINI_API_KEY ekleyin.")
        st.stop()
    return genai.Client(api_key=api_key)


def get_chat():
    if "chat" not in st.session_state:
        client = get_client()
        st.session_state.chat = client.chats.create(
            model=MODEL_ID,
            config=types.GenerateContentConfig(
                system_instruction=sistem_komutu,
                temperature=0.7,
            ),
        )
    return st.session_state.chat


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("ROBOAJAN'a bir görev ver veya soru sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            chat = get_chat()

            def yanit_uretec():
                for chunk in chat.send_message_stream(prompt):
                    if chunk.text:
                        yield chunk.text

            yanit = st.write_stream(yanit_uretec())
            st.session_state.messages.append({"role": "assistant", "content": yanit})
        except Exception as e:
            hata_mesaji = f"Bir hata oluştu: {e}"
            st.error(hata_mesaji)
            st.session_state.messages.append({"role": "assistant", "content": hata_mesaji})
