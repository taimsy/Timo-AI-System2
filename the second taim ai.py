import streamlit as st
import requests
import json
import time

# --- إعدادات شركة تيم حواصلي ---
st.set_page_config(page_title="Timo AI Platinum V100", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #020202; color: #00f2ff; }
    .main-title { 
        text-align: center; font-size: 3rem; color: #00f2ff;
        text-shadow: 0 0 20px #00f2ff; font-family: 'Orbitron', sans-serif;
    }
    [data-testid="stChatMessage"] { 
        background-color: #0a0a0a !important; 
        border: 1px solid #00f2ff; border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# الـ API الصحيح من صورتك الأولى
API_KEY = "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"

def ask_deepseek(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "deepseek/deepseek-r1:free",
        "messages": [{"role": "user", "content": prompt}]
    }
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=60)
        return response.json()['choices'][0]['message']['content']
    except:
        return "⚠️ يا بشمهندس، تأكد من تشغيل الـ VPN في سوريا للوصول للسيرفر."

st.markdown("<h1 class='main-title'>💎 TIMO AI PLATINUM V100</h1>", unsafe_allow_html=True)
st.sidebar.write(f"**المهندس المطور:** تيم حواصلي")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("تحدث مع نظامك..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ask_deepseek(prompt)
        
        # تأثير الكتابة
        current = ""
        for char in full_response:
            current += char
            placeholder.markdown(current + "▌")
            time.sleep(0.005)
        placeholder.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})