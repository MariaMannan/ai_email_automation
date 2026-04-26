# Quick Start Guide - AI Customer Support Assistant

## 🚀 Get Running in 5 Minutes

### Step 1: Install Dependencies (2 min)
```bash
cd /Users/a1234/projects/ai_email_assistant
pip install -r requirements.txt
```

### Step 2: Add Your Gemini API Key (1 min)
1. Get API key from: https://ai.google.dev/
2. Sign in with Google (free account)
3. Create a new API key
4. Open `.env` file in the project
5. Set: `GEMINI_API_KEY=your_key_here`
6. Save the file

### Step 3: Run the App (1 min)
```bash
streamlit run app.py
```

The app opens automatically at: `http://localhost:8501`

### Step 4: Test It Out (1 min)
1. Click "Load Example Email" to load a test email
2. The UI shows which AI provider(s) are available
3. Select tone and email type
4. Click "Generate AI Response"
5. Copy the response!

---

## 📋 What You Get

✅ Full working Streamlit UI
✅ OpenAI API integration  
✅ 3 tone options (Professional, Friendly, Formal)
✅ 3 email type options (Complaint, Inquiry, Refund)
✅ Copy-to-clipboard functionality
✅ Download responses as .txt
✅ Professional styling
✅ Error handling
✅ Statistics & analytics
✅ Example email for testing

---

## 💡 Features to Try

1. **Load Example Email**: Click button to see it in action
2. **Change Tone**: Try "Friendly" vs "Professional"
3. **Change Type**: See how "Complaint" vs "Inquiry" changes response
4. **Copy to Clipboard**: One-click copy
5. **Download Response**: Save to your computer

---

## 🎓 Understanding the Code

### app.py
- Streamlit UI and layout
- Input handling
- Response display
- Professional styling

### ai_engine.py
- OpenAI API calls
- Prompt engineering
- Tone/type customization
- Error handling

### utils.py
- Helper functions
- Text processing
- Clipboard operations
- Example data

---

## ⚠️ Important Notes

1. **API Key**: Keep `.env` secret! Already added to `.gitignore`
2. **Gemini Free Tier**: Get started for free at https://ai.google.dev/
3. **Internet Required**: For API calls
4. **Rate Limits**: Gemini free tier has daily quotas; upgrade for more

---
## 🤖 AI Model

**Google Gemini 1.5 Flash**
- Free tier available for testing
- Fast and efficient AI
- Advanced capabilities
- No credit card required to start

Get your free API key here: https://ai.google.dev/
## 🔧 Troubleshooting

### "No API keys configured!"
- AddGemini API not configured"
- Add `GEMINI_API_KEY` to `.env` file
- Restart the Streamlit app after updating `.env`

### "Error generating response"
- Check API key is correct and active
- Verify internet connection
- Check Gemini API status at https://status.ai.google.dev

### "Invalid API key"
- Copy the full key from https://ai.google.dev/ (no extra spaces)
- Make sure `.env` has correct format: `GEMINI_API_KEY=your_key_here`
- Restart app after saving `.env`

### "Rate limit exceeded"
- You've hit the free tier daily quota
- Upgrade to a paid plan or wait until next day
- Paid tiers offer higher quotas
### "streamlit: command not found"
```bash
pip install streamlit
```

### Still having issues?
- Check terminal for error messages
- Verify Python 3.8+: `python --version`
- Try: `pip install -r requirements.txt --upgrade`

---

## 🌟 Next Steps

1. **Customize**: Edit system prompts in `ai_engine.py`
2. **Style**: Modify CSS in `app.py` for your brand colors
3. **Deploy**: Push to GitHub then deploy to Streamlit Cloud
4. **Extend**: Add new features like email templates or history

---

## 📚 Resources

- Streamlit Docs: https://docs.streamlit.io
- OpenAI Docs: https://platform.openai.com/docs
- Python Guide: https://www.python.org/doc

---

## ✨ You're All Set!

Your production-ready AI email assistant is ready to wow clients. Good luck! 🚀
