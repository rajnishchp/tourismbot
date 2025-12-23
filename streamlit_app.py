"""
Tourism Bot - Streamlit Web Application
A beautiful web interface for the Tourism Bot powered by Mistral AI
"""

import streamlit as st
import os
from mistralai import Mistral

# Set page config first
st.set_page_config(
    page_title="Tourism Bot",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main { padding-top: 1rem; }
    .stChatMessage { padding: 1rem; border-radius: 0.5rem; margin-bottom: 1rem; }
    h1 { color: #FF6B6B; }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("✈️ Tourism Bot")
st.markdown("Your AI-powered travel assistant powered by **Mistral AI**")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input(
        "Mistral AI API Key",
        value=os.getenv("MISTRAL_API_KEY", "mgTue4kdJpLYyp4D8jiCb0P6NBEQktfO"),
        type="password"
    )
    
    st.markdown("---")
    st.subheader("About This Bot")
    st.info("""
    Tourism Bot helps you with:
    - 🌍 Destination recommendations
    - 🗓️ Best times to visit
    - 💡 Travel tips & advice
    - 🏨 Accommodation suggestions
    - 💰 Budget planning
    """)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# System prompt
SYSTEM_PROMPT = """You are an expert tourism assistant. Provide helpful information about:
- Tourist destinations worldwide
- Travel tips and recommendations
- Best times to visit
- Local attractions and activities
- Budget travel advice
- Safety tips
- Accommodation and transportation

Be friendly, informative, and encouraging."""

def get_bot_response(user_message, api_key):
    """Get response from Mistral AI"""
    try:
        if not api_key or api_key.strip() == "":
            return "Please enter your Mistral AI API key in the sidebar.", st.session_state.conversation_history
        
        client = Mistral(api_key=api_key.strip())
        
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *st.session_state.conversation_history
        ]
        
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages
        )
        
        bot_message = response.choices[0].message.content
        
        st.session_state.conversation_history.append({"role": "user", "content": user_message})
        st.session_state.conversation_history.append({"role": "assistant", "content": bot_message})
        
        return bot_message, st.session_state.conversation_history
    
    except Exception as e:
        return f"Error: {str(e)}", st.session_state.conversation_history

# Display chat messages
st.subheader("💬 Chat")
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me about travel and tourism...")

if user_input:
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Get bot response
    with st.spinner("Thinking..."):
        bot_response, _ = get_bot_response(user_input, api_key)
    
    # Display bot response
    with st.chat_message("assistant"):
        st.markdown(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})

# Example queries
st.markdown("---")
st.subheader("💡 Try These Queries")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🗼 Tokyo Attractions"):
        user_input = "What are the top attractions in Tokyo?"
        st.chat_message("user").markdown(user_input)
        st.session_state.messages.append({"role": "user", "content": user_input})
        bot_response, _ = get_bot_response(user_input, api_key)
        st.chat_message("assistant").markdown(bot_response)
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        st.rerun()

with col2:
    if st.button("🏖️ Beach Destinations"):
        user_input = "What are the best beach destinations in the world?"
        st.chat_message("user").markdown(user_input)
        st.session_state.messages.append({"role": "user", "content": user_input})
        bot_response, _ = get_bot_response(user_input, api_key)
        st.chat_message("assistant").markdown(bot_response)
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        st.rerun()

with col3:
    if st.button("💰 Budget Travel"):
        user_input = "How can I travel on a tight budget?"
        st.chat_message("user").markdown(user_input)
        st.session_state.messages.append({"role": "user", "content": user_input})
        bot_response, _ = get_bot_response(user_input, api_key)
        st.chat_message("assistant").markdown(bot_response)
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        st.rerun()

# Clear chat button
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    if st.button("🔄 Clear Chat"):
        st.session_state.messages = []
        st.session_state.conversation_history = []
        st.rerun()
