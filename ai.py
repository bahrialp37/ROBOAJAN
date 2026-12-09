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
        border-left: 6px solid #ef4444
