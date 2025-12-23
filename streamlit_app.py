"""
Tourism Bot Streamlit Web Application
A beautiful web interface for the Tourism Bot powered by Mistral AI
"""

import streamlit as st
from mistralai import Mistral
import os

# Page configuration
st.set_page_config(
    page_title="Tourism Bot",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("✈️ Tourism Bot")
st.markdown("**Your AI-powered travel assistant powered by Mistral AI**")
st.markdown("---")

# Sidebar configuration
with st.sidebar:
    st.header("Settings")
    
    # API Key input
    api_key = st.text_input(
        "Mistral AI API Key",
        value=os.getenv("MISTRAL_API_KEY", ""),
        type="password",
        help="Enter your Mistral AI API key. Get one at https://console.mistral.ai"
    )
    
    st.markdown("---")
    st.subheader("About")
    st.markdown("""
    Tourism Bot is an intelligent travel assistant that helps you:
    - Discover amazing destinations
    - Plan your perfect trip
    - Get travel tips and recommendations
    - Learn about local attractions
    - Budget your travels smartly
    """)
    
    st.markdown("---")
    st.markdown("Made with ❤️ using Mistral AI & Streamlit")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# System prompt
SYSTEM_PROMPT = """You are an expert tourism assistant bot. You provide helpful, accurate, and engaging information about:
- Popular tourist destinations worldwide
- Travel tips and recommendations
- Best times to visit locations
- Local attractions and activities
- Cultural information about destinations
- Budget travel advice
- Safety tips for travelers
- Accommodation recommendations
- Transportation options
- Visa and travel documentation

Be friendly, informative, and encouraging. Provide practical advice and help travelers plan amazing trips.
Always prioritize accuracy and safety in your recommendations."""


def get_bot_response(user_message, api_key):
    """
    Get response from Mistral AI
    """
    try:
        if not api_key:
            return "⚠️ Please enter your Mistral AI API key in the sidebar to continue.", st.session_state.conversation_history
        
        client = Mistral(api_key=api_key)
        
        # Build messages with system prompt
        messages_with_system = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *st.session_state.conversation_history
        ]
        
        # Get response
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages_with_system
        )
        
        bot_message = response.choices[0].message.content
        
        # Update conversation history
        st.session_state.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        st.session_state.conversation_history.append({
            "role": "assistant",
            "content": bot_message
        })
        
        return bot_message, st.session_state.conversation_history
    
    except Exception as e:
        error_msg = f"❌ Error: {str(e)}"
        return error_msg, st.session_state.conversation_history


# Display chat history
st.subheader("💬 Chat")

# Create container for messages
messages_container = st.container()

with messages_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything about travel and tourism...")

if user_input:
    # Add user message to display
    with messages_container:
        with st.chat_message("user"):
            st.markdown(user_input)
    
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Get bot response
    with st.spinner("🤔 Thinking..."):
        bot_response, _ = get_bot_response(user_input, api_key)
    
    # Add bot response to display
    with messages_container:
        with st.chat_message("assistant"):
            st.markdown(bot_response)
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response
    })

# Example queries section
st.markdown("---")
st.subheader("💡 Example Queries")

col1, col2, col3 = st.columns(3)

example_queries = [
    "What are the best places to visit in Paris?",
    "Best budget destinations in Southeast Asia?",
    "Top 5 must-see attractions in Tokyo?"
]

if col1.button("📍 Paris Travel Tips"):
    st.session_state.input = example_queries[0]
    st.rerun()

if col2.button("💰 Budget Destinations"):
    st.session_state.input = example_queries[1]
    st.rerun()

if col3.button("🗼 Tokyo Attractions"):
    st.session_state.input = example_queries[2]
    st.rerun()

# Clear chat button
if st.button("🔄 Clear Chat"):
    st.session_state.messages = []
    st.session_state.conversation_history = []
    st.rerun()
