import streamlit as st
from groq import Groq

# --- VICTOR AESTHETICS ---
st.set_page_config(page_title="VICTOR OS", page_icon="📟")

# Injecting "Retro-Future" CSS
st.markdown("""
    <style>
    .stApp { background-color: #000000; color: #00FF00; font-family: 'Courier New', Courier, monospace; }
    .stTextInput>div>div>input { background-color: #000000; color: #00FF00; border: 2px solid #00FF00; }
    .stMarkdown { color: #00FF00; }
    .stChatFloatingInputContainer { background-color: #000000; }
    </style>
    """, unsafe_allow_html=True)

st.title("📟 VICTOR OS v1.0")
st.write("---")

# Initialize the "Straw" (API)
# You will put your API key in the Streamlit "Secrets" later
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("TYPE TO VICTOR..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # This talks to the powerful server
        chat_completion = client.chat.completions.create(
            messages=[{"role": "system", "content": "You are VICTOR, a retro-future AI assistant. You are brilliant, concise, and slightly mysterious."}] + 
                     [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            model="llama3-8b-8192",
        )
        response = chat_completion.choices[0].message.content
        st.markdown(f"**VICTOR:** {response}")
    
    st.session_state.messages.append({"role": "assistant", "content": response})