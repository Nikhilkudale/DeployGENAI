"""
🤖 Fixed Hugging Face Chatbot
Using text-generation API with proper error handling
"""

import streamlit as st
import requests
import json

# ============================================================================
# CONFIG - YOUR ACTUAL TOKEN
# ============================================================================

HF_TOKEN = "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"  # Your correct token
HF_MODEL = "gpt2"  # Simple, always works
HF_API_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"

st.title("🤖 Hugging Face Chatbot")
st.write("*Powered by GPT-2 | Real-time AI Responses*")

# ============================================================================
# API CALL FUNCTION
# ============================================================================

def test_connection():
    """Test if API is working"""
    try:
        headers = {"Authorization": f"Bearer {HF_TOKEN}"}
        payload = {"inputs": "test"}
        
        response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=10)
        
        if response.status_code == 200:
            return True, "✅ Connected to Hugging Face"
        else:
            return False, f"❌ HTTP {response.status_code}"
    except Exception as e:
        return False, f"❌ {str(e)}"

def get_response(user_message):
    """Call Hugging Face API and get response"""
    try:
        headers = {"Authorization": f"Bearer {HF_TOKEN}"}
        payload = {
            "inputs": user_message,
            "parameters": {
                "max_new_tokens": 100
            }
        }
        
        response = requests.post(
            HF_API_URL, 
            headers=headers, 
            json=payload, 
            timeout=30
        )
        
        # Debug info
        st.write(f"📍 Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            st.write(f"📍 Response: {data}")
            
            if isinstance(data, list) and len(data) > 0:
                return data[0].get("generated_text", "No text in response")
            return "Invalid response format"
        else:
            return f"Error {response.status_code}: {response.text[:200]}"
    
    except Exception as e:
        return f"Error: {str(e)}"

# ============================================================================
# SESSION STATE
# ============================================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ============================================================================
# SIDEBAR - DEBUG INFO
# ============================================================================

with st.sidebar:
    st.title("⚙️ Debug Info")
    
    # Test connection
    if st.button("🔌 Test Connection"):
        is_connected, message = test_connection()
        if is_connected:
            st.success(message)
        else:
            st.error(message)
    
    st.markdown(f"**Model:** {HF_MODEL}")
    st.markdown(f"**Token:** {HF_TOKEN[:15]}...")
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# ============================================================================
# MAIN CHAT DISPLAY
# ============================================================================

# Display chat history
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.write(f"**👤 You:** {msg['content']}")
    else:
        st.write(f"**🤖 Bot:** {msg['content']}")

# ============================================================================
# USER INPUT
# ============================================================================

user_input = st.text_input("Type your message:")

if user_input:
    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    
    # Get response
    with st.spinner("⏳ Waiting for response..."):
        bot_response = get_response(user_input)
    
    # Add bot response
    st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
    
    # Rerun to display
    st.rerun()
