import streamlit as st
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

# Load DialoGPT model (trained for conversations)
@st.cache_resource
def load_model():
    model_name = "microsoft/DialoGPT-medium"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    return tokenizer, model

try:
    tokenizer, model = load_model()
except Exception as e:
    st.error(f"❌ Error loading model: {str(e)}")
    st.stop()

def query(prompt):
    """Generate conversational response using DialoGPT"""
    try:
        # Encode the input
        input_ids = tokenizer.encode(prompt + tokenizer.eos_token, return_tensors='pt')
        
        # Generate response
        chat_history_ids = model.generate(
            input_ids,
            max_length=100,
            do_sample=True,
            top_p=0.95,
            top_k=50,
            temperature=0.7,
            pad_token_id=tokenizer.eos_token_id
        )
        
        # Decode the response
        response = tokenizer.decode(chat_history_ids[:, input_ids.shape[-1]:][0], skip_special_tokens=True)
        return response if response.strip() else "That's interesting! Tell me more."
    except Exception as e:
        return f"I'm thinking about that..."

# UI Title
st.title("💬 AI Chat App")

# Show model status
with st.expander("Model Status"):
    st.markdown(f"✅ **DialoGPT Conversational Model**")
    st.markdown(f"📊 **Model:** `microsoft/DialoGPT-medium`")

# Session memory
if "chat" not in st.session_state:
    st.session_state.chat = []

# User input
user_input = st.text_input("You:")

if user_input:
    st.session_state.chat.append(f"You: {user_input}")

    full_prompt = "\n".join(st.session_state.chat)

    response = query(full_prompt)

    st.session_state.chat.append(f"AI: {response}")

# Display chat
for msg in st.session_state.chat:
    st.write(msg)




