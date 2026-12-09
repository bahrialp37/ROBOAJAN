# Sayfa tasarımı (İkonları uzay & astronot temasına uyarlayabilirsiniz)
st.set_page_config(page_title="ROBOAJAN", page_icon="🧑‍🚀")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Plus+Jakarta+Sans:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    /* ==========================================
       1. DERİN UZAY, YILDIZLAR & KARA DELİK ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #02030a !important;
        background-image: 
            /* Merkezde Kara Delik (Olay Ufku + Turuncu-Mor Yığılma Diski) */
            radial-gradient(circle at 50% 42%, #000000 0%, #000000 11%, rgba(251, 146, 60, 0.32) 14%, rgba(168, 85, 247, 0.22) 19%, transparent 36%),
            /* Uzak Nebula Bulutsuları */
            radial-gradient(circle at 12% 18%, rgba(99, 102, 241, 0.22) 0%, transparent 45%),
            radial-gradient(circle at 88% 82%, rgba(236, 72, 153, 0.16) 0%, transparent 48%),
            /* Yıldız Tarlası (Farklı boyutlarda parlayan yıldızlar) */
            radial-gradient(1.5px 1.5px at 14% 22%, #ffffff 60%, transparent 100%),
            radial-gradient(1px 1px at 28% 68%, #bae6fd 60%, transparent 100%),
            radial-gradient(2px 2px at 42% 14%, #fde68a 60%, transparent 100%),
            radial-gradient(1px 1px at 67% 29%, #ffffff 60%, transparent 100%),
            radial-gradient(1.5px 1.5px at 81% 19%, #e9d5ff 60%, transparent 100%),
            radial-gradient(1px 1px at 74% 76%, #ffffff 60%, transparent 100%),
            radial-gradient(2px 2px at 19% 84%, #93c5fd 60%, transparent 100%),
            radial-gradient(1.5px 1.5px at 91% 52%, #ffffff 60%, transparent 100%) !important;
        background-size: 100% 100%, 100% 100%, 100% 100%, 260px 260px, 310px 310px, 380px 380px, 290px 290px, 350px 350px, 240px 240px, 330px 330px, 280px 280px !important;
        background-attachment: fixed !important;
    }

    /* Üst Header ve Alt Sohbet Alanı */
    header[data-testid="stHeader"] {
        background: rgba(2, 3, 10, 0.72) !important;
        backdrop-filter: blur(12px) !important;
        border-bottom: 1px solid rgba(168, 85, 247, 0.25) !important;
    }
    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(2, 3, 10, 0.96) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. KOZMİK BAŞLIK KARTI (Orbitron Uzay Tipografisi)
       ========================================== */
    h1 {
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(90deg, rgba(15, 10, 31, 0.88), rgba(49, 16, 82, 0.65), rgba(15, 10, 31, 0.88)) !important;
        backdrop-filter: blur(14px) !important;
        border: 1px solid rgba(251, 146, 60, 0.45) !important;
        border-left: 6px solid #fb923c !important;
        border-radius: 16px !important;
        padding: 16px 22px !important;
        color: #f8fafc !important;
        font-weight: 800 !important;
        letter-spacing: 0.8px !important;
        text-shadow: 0 0 18px rgba(251, 146, 60, 0.6), 0 0 32px rgba(168, 85, 247, 0.45) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.65), inset 0 0 18px rgba(168, 85, 247, 0.18) !important;
        margin-bottom: 22px !important;
    }

    h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #c084fc !important;
    }

    /* ==========================================
       3. YERÇEKİMSİZ BUZLU CAM MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"] {
        border-radius: 18px !important;
        padding: 15px 18px !important;
        margin-bottom: 12px !important;
        backdrop-filter: blur(14px) !important;
    }

    /* Astronot / Öğrenci Balonu (Kozmik Mor-Altın Kenar) */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: linear-gradient(135deg, rgba(88, 28, 135, 0.34), rgba(15, 23, 42, 0.86)) !important;
        border: 1px solid rgba(192, 132, 252, 0.42) !important;
        border-right: 4px solid #fb923c !important;
        box-shadow: 0 6px 22px rgba(0, 0, 0, 0.45) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #faf5ff !important;
        font-weight: 500 !important;
    }

    /* ROBOAJAN (Asistan) Balonu (Olay Ufku Turuncu-Turkuaz Parıltı) */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(7, 10, 24, 0.90) !important;
        border: 1px solid rgba(56, 189, 248, 0.35) !important;
        border-left: 4px solid #fb923c !important;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.6), 0 0 18px rgba(251, 146, 60, 0.08) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) li,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #f1f5f9 !important;
        line-height: 1.65;
    }

    /* ==========================================
       4. UZAY GEMİSİ KOD KONSOLU & GİRİŞ ÇUBUĞU
       ========================================== */
    [data-testid="stChatMessage"] pre {
        background-color: #03040c !important;
        border: 1px solid rgba(251, 146, 60, 0.4) !important;
        border-radius: 12px !important;
        box-shadow: inset 0 0 16px rgba(168, 85, 247, 0.14) !important;
    }
    [data-testid="stChatMessage"] code {
        font-family: 'JetBrains Mono', monospace !important;
        color: #fdba74 !important;
    }

    /* Uzay Kapsülü Sohbet Giriş Çubuğu */
    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background: rgba(11, 15, 34, 0.96) !important;
        border: 1.5px solid #a855f7 !important;
        border-radius: 18px !important;
        box-shadow: 0 0 24px rgba(168, 85, 247, 0.28) !important;
        transition: all 0.25s ease !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #fb923c !important;
        box-shadow: 0 0 0 3px rgba(251, 146, 60, 0.28), 0 0 28px rgba(251, 146, 60, 0.35) !important;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] input {
        color: #fef3c7 !important;
        -webkit-text-fill-color: #fef3c7 !important;
        caret-color: #fb923c !important;
        font-weight: 500 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder,
    [data-testid="stChatInput"] input::placeholder {
        color: #94a3b8 !important;
        -webkit-text-fill-color: #94a3b8 !important;
    }
    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #fb923c, #a855f7) !important;
        color: #ffffff !important;
        border-radius: 12px !important;
    }

    /* Telemetri ve Model Bilgisi */
    [data-testid="stCaptionContainer"] p {
        font-family: 'JetBrains Mono', monospace !important;
        color: #c084fc !important;
        font-size: 0.78rem !important;
    }

    /* Uzay İstasyonu Yan Menü (Sidebar) */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #040612 0%, #140b29 100%) !important;
        border-right: 1px solid rgba(168, 85, 247, 0.28) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #f3e8ff !important;
    }
    section[data-testid="stSidebar"] button {
        background: linear-gradient(90deg, rgba(251, 146, 60, 0.22), rgba(168, 85, 247, 0.25)) !important;
        border: 1px solid #fb923c !important;
        color: #ffedd5 !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🧑‍🚀🕳️ ROBOAJAN: Uzay & Arduino Üssü")
