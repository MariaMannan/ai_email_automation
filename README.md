# ⚡ SupportAI — Smart Email Replies

A premium, production-ready AI email response generator designed for modern customer support teams. Powered by **Google Gemini**, this application transforms raw customer inquiries into polished, professional replies in seconds.

---

## 🛑 The Problem: Support Bottlenecks

In modern business, customer support teams are often overwhelmed by:
- **High Volume**: Thousands of emails daily leading to response delays.
- **Inconsistency**: Varying quality and tone across different agents.
- **Burnout**: Repetitive drafting of similar responses is mentally taxing.
- **Scaling Costs**: Hiring more staff is expensive and slow to implement.

**SupportAI** solves these issues by acting as an "AI co-pilot" that handles the heavy lifting of drafting, allowing agents to focus on complex problem-solving rather than repetitive typing.

---

## 🚀 What It Does

SupportAI provides an intuitive interface where support agents can:
- **Instant Drafting**: Generate complete email replies based on a customer's message.
- **Tone Control**: Tailor responses to be **Professional**, **Friendly**, or **Formal**.
- **Category Intelligence**: Context-aware replies for **Inquiries**, **Complaints**, or **Refunds**.
- **Efficiency Tools**: One-click copy to clipboard, file uploads/downloads, and real-time statistics (word/character counts).

---

## ⚙️ How It Works

The system is built on a robust Python backend with a high-performance AI engine:

### 1. Intelligent Prompt Engineering
SupportAI doesn't just "ask" the AI to reply. It uses a **Dynamic System Prompting** architecture. Depending on the selected tone and category, the engine injects specific behavioral guidelines into the AI model, ensuring the output matches your brand's voice perfectly.

### 2. The AI Engine (`ai_engine.py`)
- **Primary Model**: Uses **Google Gemini 3.1 Flash Lite** via the `google-genai` SDK for lightning-fast, high-reasoning responses.

- **Context Awareness**: The engine processes the customer's email content, extracts intent, and applies the designated "System Role" before generation.

### 3. Premium Frontend (`app.py`)
- Built with **Streamlit** but enhanced with a custom **Glassmorphism CSS UI**.
- Uses an asynchronous-like flow for responsiveness.
- Integrated utility functions for text processing and clipboard management.

---

## ✨ Key Features

- 📧 **Multi-source Input**: Paste text or upload `.txt` files directly.
- 🎨 **Adaptive Tone**: Switch between business-formal and empathetic-friendly styles instantly.
- 📊 **Live Stats**: Monitor input/output word counts and token usage.
- 📥 **Export Ready**: Download generated responses as `.txt` files for your records.
- 🔒 **Privacy First**: API keys are managed locally via environment variables; no data is stored on external servers.

---

## 🛠️ Tech Stack

- **Core**: Python 3.9+
- **Frontend**: Streamlit + Custom CSS (Inter font, Dark mode)
- **AI**: Google Gemini API (Primary), OpenAI API (Optional)
- **Environment**: python-dotenv
- **Styling**: Vanilla CSS with Glassmorphism effects

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-repo/ai_email_assistant.git
cd ai_email_assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_google_gemini_api_key
# Optional: OPENAI_API_KEY=your_openai_api_key
```

### 4. Run the App
```bash
streamlit run app.py
```

---

## 📖 Usage Guide

1. **Paste** the customer's email into the input area.
2. **Select** the desired Tone and Category.
3. **Click** "Generate Response".
4. **Copy** the AI-generated text to your email client or **Download** it for later use.

---

**Built with ❤️ for support teams who want to scale faster.**
