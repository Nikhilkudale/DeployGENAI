# 🚀 Hugging Face Streamlit Chatbot - Step-by-Step Guide

## Step 1: Install Required Packages
```bash
pip install streamlit requests
```

## Step 2: Create Hugging Face API Token
1. Go to https://huggingface.co/settings/tokens
2. Click "New token"
3. Choose **"Read" access** (for inference)
4. Copy and save your token: `hf_xxxxx`

## Step 3: Choose a Model
Popular models for chatbots:
- `mistralai/Mistral-7B-Instruct-v0.2` - Fast & accurate (Best!)
- `facebook/blenderbot-400M-distill` - Lightweight conversation
- `gpt2` - Simple text generation
- `meta-llama/Llama-2-7b-chat-hf` - Powerful (needs access request)

## Step 4: Build the Streamlit App
The app flow:
```
1. User enters text → Input box
2. Send to Hugging Face API → Processing
3. Get response → Display in chat
4. Store in session memory → Context
```

## Step 5: Run the App
```bash
streamlit run hf_chatbot_app.py
```

Then open: http://localhost:8501

---

## 📝 App Features Included

✅ **Real-time chat interface**
✅ **Conversation history saved in session**
✅ **Clear history button**
✅ **Error handling**
✅ **Model stats display**
✅ **Response time tracking**

---

## 🔧 API Endpoint Structure
```
URL: https://api-inference.huggingface.co/models/{model_name}
Headers: Authorization: Bearer {token}
Payload: {"inputs": "your message"}
Response: [{"generated_text": "response here"}]
```

---

## ⚠️ Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| 404 Error | Model name is wrong |
| 403 Error | Token is invalid/expired |
| 503 Error | Model is loading (wait 30s) |
| Timeout | Model too large (reduce waittime) |

---

## 💡 Customization Tips

**Change temperature (creativity):**
```python
"parameters": {"temperature": 0.7}  # 0-1, higher = more creative
```

**Change response length:**
```python
"parameters": {"max_new_tokens": 300}  # More tokens = longer response
```

**Use custom system prompt:**
```python
prompt = f"Act as a helpful assistant.\nUser: {user_input}"
```
