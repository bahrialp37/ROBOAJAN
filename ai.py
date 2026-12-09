import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
st.set_page_config(page_title="ROBOAJAN", page_icon="🚀")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

    /* ==========================================
       1. DERİN UZAY & ROKET ATÖLYESİ ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Space Grotesk', sans-serif !important;
        background-color: #060b19 !important;
        background-image: 
            radial-gradient(circle at 15% 20%, rgba(239, 68, 68, 0.16) 0%, transparent 40%),
            radial-gradient(circle at 85% 75%, rgba(56, 189, 248, 0.16) 0%, transparent 45%),
            linear-gradient(rgba(255, 255, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px) !important;
        background-size: 100% 100%, 100% 100%, 30px 30px, 30px 30px !important;
        background-attachment: fixed !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(6, 11, 25, 0.78) !important;
        backdrop-filter: blur(10px) !important;
        border-bottom: 1px solid rgba(56, 189, 248, 0.2) !important;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(6, 11, 25, 0.96) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. ROBOAJAN BAŞLIK KARTI VE TİPOGRAFİ
       ========================================== */
    h1 {
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.18), rgba(56, 189, 248, 0.14)) !important;
        border: 1px solid rgba(255, 255, 255, 0.18) !important;
        border-left: 6px solid #ef4444 !important;
        border-radius: 16px !important;
        padding: 16px 22px !important;
        color: #f8fafc !important;
        font-weight: 800 !important;
        letter-spacing: -0.3px !important;
        text-shadow: 0 2px 12px rgba(239, 68, 68, 0.4) !important;
        box-shadow: 0 8px 26px rgba(0, 0, 0, 0.35) !important;
        margin-bottom: 20px !important;
    }

    h2, h3 {
        color: #38bdf8 !important;
    }

    /* ==========================================
       3. BUZLU CAM MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"] {
        border-radius: 16px !important;
        padding: 14px 18px !important;
        margin-bottom: 12px !important;
        backdrop-filter: blur(12px) !important;
    }

    /* Öğrenci (Kullanıcı) Balonu */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.22), rgba(15, 23, 42, 0.88)) !important;
        border: 1px solid rgba(248, 113, 113, 0.4) !important;
        border-right: 4px solid #ef4444 !important;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }

    /* ROBOAJAN (Asistan) Balonu */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(13, 20, 38, 0.92) !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
        border-left: 4px solid #38bdf8 !important;
        box-shadow: 0 6px 22px rgba(0, 0, 0, 0.4) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) li,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #f1f5f9 !important;
        line-height: 1.65;
    }

    /* ==========================================
       4. KOD BLOKLARI VE SOHBET GİRİŞ ÇUBUĞU
       ========================================== */
    [data-testid="stChatMessage"] pre {
        background-color: #030712 !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
        border-radius: 10px !important;
    }
    [data-testid="stChatMessage"] code {
        font-family: 'JetBrains Mono', monospace !important;
        color: #38bdf8 !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background-color: rgba(15, 23, 42, 0.96) !important;
        border: 1.5px solid #38bdf8 !important;
        border-radius: 16px !important;
        box-shadow: 0 6px 24px rgba(56, 189, 248, 0.2) !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #ef4444 !important;
        box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.25) !important;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] input {
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc !important;
        caret-color: #38bdf8 !important;
    }
    [data-testid="stChatInput"] button {
        background-color: #ef4444 !important;
        color: #ffffff !important;
        border-radius: 10px !important;
    }

    [data-testid="stCaptionContainer"] p {
        font-family: 'JetBrains Mono', monospace !important;
        color: #94a3b8 !important;
        font-size: 0.78rem !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #091022 !important;
        border-right: 1px solid rgba(56, 189, 248, 0.2) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #f1f5f9 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🇹🇷🚀 ROBOAJAN: Arduino Eğitmeni")

# Esnek Secret Okuyucu (Büyük/küçük harf duyarsız)
def get_secret_ci(*possible_names):
    lower_map = {k.lower(): v for k, v in st.secrets.items()}
    for name in possible_names:
        val = lower_map.get(name.lower())
        if val and str(val).strip():
            return str(val).strip()
    return None

# API İstemcilerini önbelleğe alma
@st.cache_resource
def get_clients():
    gemini_key = get_secret_ci("API_KEY", "GEMINI_API_KEY", "API")
    groq_key = get_secret_ci("GROQ_API_KEY", "GROQ_KEY", "GROQ")
    gemini = (
        genai.Client(
            api_key=gemini_key,
            http_options=types.HttpOptions(timeout=20000),
        )
        if gemini_key
        else None
    )
    groq = Groq(api_key=groq_key, timeout=20.0) if groq_key else None
    return gemini, groq

gemini_client, groq_client = get_clients()

# Kenar çubuğu: Bağlantı durumu ve sohbet temizleme
with st.sidebar:
    st.markdown("### 🚀 Görev Kontrol Merkezi")
    st.write(f"Gemini Anahtarı: {'✅ Aktif' if gemini_client else '❌ Bulunamadı'}")
    st.write(f"Groq Anahtarı: {'✅ Aktif' if groq_client else '❌ Bulunamadı'}")
    if st.button("🗑️ Sohbeti Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.cooldowns = {}
        st.rerun()

# Ajanın Kuralları (ROBOAJAN)
sistem_komutu = """Senin adın "ROBOAJAN". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki öğrenciye her zaman "Geleceğin Mühendisi", "Kod Bükücü", "Kaptan" veya "Kod Ustası" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif, esprili ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Roket ateşlemeye hazırsa...", "Sensörlerin tozunu aldıysak...", "Lehimler tamamsa..." gibi elektronik ve uzay atölyesi jargonu kullan.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (uzay, trafik, mutfak, okul, spor) çok basit ve eğlenceli bir analoji (benzetme) kullan.
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan kısa komut şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Seçtiğin unvanla kullanıcıyı selamla ve sorduğu problemi anladığını kısaca belirt.
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Yanıtının en sonunda, kodu kendi projesine uyarlaması için yönlendirici bir soru sor."""

# Yüksek kota ve hız odaklı çapraz model sıralaması
MODEL_SIRASI = [
    ("gemini", "gemini-3.5-flash-lite"),
    ("gemini", "gemini-2.5-flash-lite"),
    ("groq", "llama-3.3-70b-versatile"),
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
]

# Sohbet hafızasını ve hata soğuma kayıtlarını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []
if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

# Eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("meta"):
            st.caption(message["meta"])

# Çapraz yedekli (Fallback) akış fonksiyonu
def get_response_stream(recent_messages):
    st.session_state.last_tokens = ""
    simdi = time.time()

    for saglayici, model_name in MODEL_SIRASI:
        if st.session_state.cooldowns.get(model_name, 0) > simdi:
            continue
        if saglayici == "gemini" and not gemini_client:
            continue
        if saglayici == "groq" and not groq_client:
            continue

        basladi = False
        try:
            if saglayici == "gemini":
                gemini_contents = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])],
                    )
                    for m in recent_messages
                ]
                stream = gemini_client.models.generate_content_stream(
                    model=model_name,
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.7,
                        max_output_tokens=750,
                    ),
                )
                st.session_state.last_model = f"Gemini ({model_name})"
                for chunk in stream:
                    if chunk.text:
                        basladi = True
                        yield chunk.text
                    if getattr(chunk, "usage_metadata", None) and chunk.usage_metadata.prompt_token_count:
                        in_tok = chunk.usage_metadata.prompt_token_count
                        out_tok = chunk.usage_metadata.candidates_token_count or 0
                        st.session_state.last_tokens = f"Girdi: {in_tok} | Çıktı: {out_tok} | Toplam: {in_tok + out_tok}"
                return

            elif saglayici == "groq":
                groq_messages = (
                    [{"role": "system", "content": sistem_komutu}]
                    + recent_messages
                    + [{
                        "role": "system",
                        "content": "HATIRLATMA: ASLA tam proje kodu (tamamlanmış setup() ve loop() blokları) yazma. Sadece ihtiyaç duyulan tek bir komutun kısa taslağını göster."
                    }]
                )
                stream = groq_client.chat.completions.create(
                    model=model_name,
                    messages=groq_messages,
                    temperature=0.75,
                    max_tokens=750,
                    stream=True,
                )
                st.session_state.last_model = f"Groq ({model_name})"
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        basladi = True
                        yield chunk.choices[0].delta.content
                    x_groq = getattr(chunk, "x_groq", None)
                    usage = getattr(x_groq, "usage", None) if x_groq else getattr(chunk, "usage", None)
                    if usage:
                        st.session_state.last_tokens = (
                            f"Girdi: {usage.prompt_tokens} | Çıktı: {usage.completion_tokens} | Toplam: {usage.total_tokens}"
                        )
                return

        except Exception:
            st.session_state.cooldowns[model_name] = time.time() + 90
            if basladi:
                yield "\n\n⚠️ *(Bağlantı anlık kesildi, sorunu tekrar gönderir misin?)*"
                return
            continue

    st.session_state.last_model = "Tüm modeller dolu"
    yield "⚠️ Roket motorları biraz fazla ısındı! Devrelerin soğuması için 30 saniye bekleyip sorunu tekrar sorar mısın?"

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("ROBOAJAN'a sor..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Sadece son 6 mesajı (3 soru + 3 yanıt) modele gönder
    son_mesajlar = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[-6:]
    ]

    with st.chat_message("assistant"):
        full_response = st.write_stream(get_response_stream(son_mesajlar))
        model_info = st.session_state.get("last_model", "")
        token_info = st.session_state.get("last_tokens", "")
        meta_bilgi = f"⚡ Yanıtlayan: {model_info}" + (f"  •  📊 {token_info}" if token_info else "")
        st.caption(meta_bilgi)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
        "meta": meta_bilgi,
    })
