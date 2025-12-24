import streamlit as st
import os
from mistralai import Mistral

# Page config
st.set_page_config(
    page_title="Tourism Bot",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title
st.title("✈️ Tourism Bot")
st.markdown("Your AI-powered travel assistant powered by **Mistral AI**")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input(
        "Mistral API Key",
        value="mgTue4kdJpLYyp4D8jiCb0P6NBEQktfO",
        type="password"
    )
    st.info("Tourism Bot helps you discover destinations and plan amazing trips!")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# System prompt
SYSTEM_PROMPT = """You are a helpful tourism assistant. Provide information about:
- Tourist destinations worldwide
- Travel tips and recommendations  
- Best times to visit locations
- Local attractions and activities
- Budget travel advice
- Safety tips for travelers"""

def get_response(user_msg, api_key):
    """Get response from Mistral AI"""
    try:
        client = Mistral(api_key=api_key)
        
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(st.session_state.messages)
        messages.append({"role": "user", "content": user_msg})
        
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# Main chat
st.subheader("💬 Chat")

# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
user_input = st.chat_input("Ask about travel and tourism...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    
    # Get bot response
    with st.spinner("Thinking..."):
        response = get_response(user_input, api_key)
    
    # Add bot message
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)

# Examples
st.markdown("---")
st.subheader("💡 Example Questions")

st.write("Click on an example or type your own question:")
col1, col2, col3 = st.columns(3)

examples = [
    ("Paris", "What are the best attractions in Paris?"),
    ("Beaches", "Best beach destinations in the world?"),
    ("Budget", "How to travel on a tight budget?")
]

for idx, (label, question) in enumerate(examples):
    col = [col1, col2, col3][idx]
    with col:
        if st.button(f"🌍 {label}"):
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)
            
            with st.spinner("Getting info..."):
                response = get_response(question, api_key)
            
            st.session_state.messages.append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.write(response)

# Clear button
if st.button("🔄 Clear Chat"):
    st.session_state.messages = []

st.markdown("---")
st.caption("Made with ❤️ using Mistral AI & Streamlit")
