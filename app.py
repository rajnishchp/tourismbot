#!/usr/bin/env python3
"""
Tourism Bot - Streamlit Web Application
Main entry point for Streamlit Cloud
"""

import streamlit as st
import os

# Must be first Streamlit command
st.set_page_config(
    page_title="Tourism Bot",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Tourism Bot")
st.markdown("Your AI-powered travel assistant powered by **Mistral AI**")

# Import after page config
try:
    from mistralai import Mistral
except ImportError:
    st.error("❌ Mistral AI package not installed. Please check requirements.txt")
    st.stop()

st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input(
        "Enter Mistral API Key",
        value=os.getenv("MISTRAL_API_KEY", ""),
        type="password",
        placeholder="mgTue4kdJpLYyp4D8jiCb0P6NBEQktfO"
    )
    
    if not api_key:
        api_key = "mgTue4kdJpLYyp4D8jiCb0P6NBEQktfO"
    
    st.info("""
    **About Tourism Bot:**
    - 🌍 Destination recommendations
    - 🗓️ Best times to visit
    - 💡 Travel tips
    - 🏨 Accommodation ideas
    - 💰 Budget planning
    """)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# System prompt
SYSTEM_PROMPT = """You are an expert tourism assistant. Provide helpful information about:
- Tourist destinations worldwide
- Travel tips and recommendations
- Best times to visit
- Local attractions
- Budget travel advice
- Safety tips

Be friendly, informative, and encouraging."""

def chat_with_mistral(user_message, api_key):
    """Send message to Mistral AI and get response"""
    try:
        client = Mistral(api_key=api_key.strip())
        
        # Build conversation history
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        for msg in st.session_state.messages:
            messages.append(msg)
        
        messages.append({"role": "user", "content": user_message})
        
        # Call Mistral API
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Display chat messages
st.subheader("💬 Chat with Tourism Bot")

# Show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Ask me about travel and tourism...")

if user_input:
    # Add user message to history and display
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    
    # Get bot response
    with st.spinner("🤔 Thinking..."):
        bot_response = chat_with_mistral(user_input, api_key)
    
    # Add bot response to history and display
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.write(bot_response)

# Example queries
st.markdown("---")
st.subheader("💡 Quick Examples")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🗼 Tokyo Guide"):
        test_query = "What are the top 5 attractions in Tokyo?"
        st.session_state.messages.append({"role": "user", "content": test_query})
        with st.chat_message("user"):
            st.write(test_query)
        
        with st.spinner("Getting info..."):
            response = chat_with_mistral(test_query, api_key)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)

with col2:
    if st.button("🏖️ Beach Destinations"):
        test_query = "Best beach destinations for families?"
        st.session_state.messages.append({"role": "user", "content": test_query})
        with st.chat_message("user"):
            st.write(test_query)
        
        with st.spinner("Getting info..."):
            response = chat_with_mistral(test_query, api_key)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)

with col3:
    if st.button("💰 Budget Travel"):
        test_query = "Tips for traveling on a tight budget?"
        st.session_state.messages.append({"role": "user", "content": test_query})
        with st.chat_message("user"):
            st.write(test_query)
        
        with st.spinner("Getting info..."):
            response = chat_with_mistral(test_query, api_key)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)

# Clear button
if st.button("🔄 Clear Chat History"):
    st.session_state.messages = []
    st.rerun()

st.markdown("---")
st.caption("Made with ❤️ using Mistral AI & Streamlit")
