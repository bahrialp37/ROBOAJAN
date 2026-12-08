import streamlit as st
from google import genai
from google.genai import types

# Sayfa tasarımı
st.set_page_config(page_title="ROBOAJAN", page_icon="🚀🇹🇷")
st.markdown(
    """
    <style>
    /* ==========================================
       1. ARKA PLAN ÖZELLEŞTİRME
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        /* İPUCU: Görsel kullanmak isterseniz alttaki satırı açıp URL ekleyin;
           sadece renk için 'background-color' kullanabilirsiniz. */
        /* background-image: url("https://example.com/bg.jpg"); */
        background-color: #3b82f6;
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* Alt sohbet çubuğunun arkasındaki boşlukların arka planını şeffaflaştırır */
    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background-color: transparent !important;
    }

    /* ==========================================
       2. YAZI VE BAŞLIK RENKLERİ
       ========================================== */
    .stMarkdown, p, span {
        color: #000000 !important;
    }

    h1, h2, h3 {
        color: #000000 !important;
    }

    /* Kod blokları içindeki yazı rengi siyah */
    code, pre, [data-testid="stCode"], [data-testid="stCode"] span {
        color: #000000 !important;
        background-color: #f8fafc !important;
    }

    /* ==========================================
       3. SOHBET GİRİŞ ÇUBUĞU (CHAT INPUT) RENKLERİ
       ========================================== */
    .stChatInputContainer input, [data-testid="stChatInput"] {
        background-color: #1e2530 !important;
        color: #ffffff !important;
    }

    /* ==========================================
       4. KULLANICI VE ASİSTAN MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(255, 255, 255, 0.8) !important;
        border-radius: 10px;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: rgba(30, 37, 48, 0.8) !important;
        border-radius: 10px;
    }

    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #ffffff !important;
    }

    [data-testid="stChatMessage"]:nth-child(even) code,
    [data-testid="stChatMessage"]:nth-child(even) pre,
    [data-testid="stChatMessage"]:nth-child(even) [data-testid="stCode"],
    [data-testid="stChatMessage"]:nth-child(even) [data-testid="stCode"] span {
        color: #000000 !important;
        background-color: #f8fafc !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🇹🇷🚀ROBOAJAN: Arduino Eğitmeni")

sistem_komutu = """
Senin adın "ROBOAJAN". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki kişiye her zaman "Geleceğin Mühendisi", "Kod Bükücü", "Kaptan" veya "Kod Ustası" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Lehimler tamamsa...", "Sensörlerin tozunu aldıysak...", "Havyalar ısındıysa..." gibi elektronik atölyesi jargonu kullan. Hata yaptığımızda bilgisayar imha ediliyor diyerek 10'dan geriye say.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (trafik, uzay, okul, spor) çok basit ve eğlenceli bir analoji (benzetme) kullan.
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan küçük parçanın taslağını/şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri bir öğretmen gibi sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Seçtiğin unvanla kullanıcıyı selamla ve sorduğu problemi anladığını kısaca belirt.
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Yanıtının en sonunda, kodu kendi projesine uyarlaması için yönlendirici bir soru sor.
"""

MODEL_ID = "gemini-3.5-flash-lite"


def get_client() -> genai.Client:
    api_key = st.secrets.get("API_KEY")
    if not api_key:
        st.error("API_KEY bulunamadı. Lütfen `.streamlit/secrets.toml` dosyasını kontrol edin.")
        st.stop()
    return genai.Client(api_key=api_key)


def get_or_create_chat():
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

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def stream_yanit(mesaj: str):
    """Gemini akışından gelen parçaları (chunk) metin olarak üretir."""
    try:
        chat = get_or_create_chat()
        for chunk in chat.send_message_stream(mesaj):
            if chunk.text:
                yield chunk.text
    except Exception as e:
        yield f"⚠️ Yanıt alınırken bir hata oluştu: {e}"


if prompt := st.chat_input("ROBOAJAN'a bir görev ver veya soru sor..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        full_response = st.write_stream(stream_yanit(prompt))

    st.session_state.messages.append({"role": "assistant", "content": full_response})
