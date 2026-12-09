import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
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
            radial-gradient(circle at 50% 42%, #000000 0%, #000000 11%, rgba(251, 146, 60, 0.32) 14%, rgba(168, 85, 247, 0.22) 19%, transparent 36%),
            radial-gradient(circle at 12% 18%, rgba(99, 102, 241, 0.22) 0%, transparent 45%),
            radial-gradient(circle at 88% 82%, rgba(236, 72, 153, 0.16) 0%, transparent 48%),
            radial-gradient(1.5px 1.5px at 14% 22%, #ffffff 60%, transparent 100%),
            radial-gradient(1px 1px at 28% 68%, #bae6fd 60%, transparent 100%),
            radial-gradient(2px 2px at 42% 14%, #fde68a 60%, transparent 100%),
            radial-gradient(1px 1px at 67% 29%, #ffffff 60%, transparent 100%),
            radial-gradient(1.5px 1.5px at 81% 19%, #e9d5ff 60%, transparent 100%),
            radial-gradient(1px 1px at 74% 76%, #ffffff 60%, transparent 100%),
            radial-gradient(2px 2px at 19% 84%, #93c5fd 60%, transparent 100%),
            radial-gradient(1.5px 1.5px at 91% 52%, #ffffff 60%, transparent 100%) !important;
        background-size: 100% 100%, 100% 100%, 100% 100%, 260px 260px, 310px 310px, 380px
