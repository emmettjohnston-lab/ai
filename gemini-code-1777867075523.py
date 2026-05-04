import streamlit as st
from groq import Groq
import json

# --- VICTOR AESTHETICS ---
st.set_page_config(page_title="VICTOR OS", page_icon="📟")

st.markdown("""
    <style>
    .stApp { background-color: #000000; color: #00FF00; font-family: 'Courier New', Courier, monospace; }
    .stChatFloatingInputContainer { background-color: #000000; }
    /* Making Victor's responses look like a terminal */
    .stChatMessage { border: 1px solid #003300; border-radius: 5px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("📟 VICTOR OS v1.1")
st.caption("CLOUD INFRASTRUCTURE ONLINE | 2026 CORE")

# Initialize Client
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except Exception as e:
    st.error("API KEY MISSING: Go to App Settings -> Secrets and add GROQ_API_KEY")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("TRANSMIT MESSAGE..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            # UPDATED MODEL ID FOR 2026
            # Use "llama-3.1-8b-instant" for speed or "meta-llama/llama-4-scout-17b-16e-instruct" for power
            chat_completion = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are VICTOR, a retro-future AI. Be brief, brilliant, and slightly mysterious."}
                ] + [
                    {"role": m["role"], "content": m["content"]} for m in st.session_state.messages
                ],
                model="llama-3.1-8b-instant", 
            )
            response = chat_completion.choices[0].message.content
            st.markdown(f"**VICTOR:** {response}")
            st.session_state.messages.append({"role": "assistant", "content": response})

        except Exception as e:
            # This "Debug Shield" un-redacts the error for you
            st.error("VICTOR CRITICAL ERROR")
            with st.expander("VIEW SYSTEM LOGS"):
                st.code(str(e))
                st.write("Tip: Check if your API key is valid at console.groq.com")
