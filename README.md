# 🛡️ AdvocateAI: Your Personal Consumer Rights Agent
**Empowering Consumers through AI-Powered Professional Negotiation**

AdvocateAI is a high-impact, professional application built for the CALL-E Hackathon. It transforms the stressful experience of fighting corporate disputes (like damaged products from Flipkart or billing errors) into a streamlined, automated process. 

By combining **Verified Caller ID**, **Multilingual Intelligence**, and **Strategic Negotiation**, AdvocateAI ensures that every user—regardless of their language or confidence level—can get a fair resolution from big companies.

## 🌟 Key Features

### 1. 🌍 Multimodal Multilingual Engine
AdvocateAI doesn't just translate; it understands nuance. It supports **10+ languages**, including:
*   **Indian Regional Languages:** Telugu, Hindi, Malayalam, Tamil, Kannada.
*   **Global Languages:** English, German, Japanese, French, Spanish.

**How it works:** It takes a user's request in their native language, transforms it into a professional English negotiation strategy, and then instructs CALL-E to execute the call in the recipient's native tongue.

### 2. 📞 Verified Caller ID
To ensure legitimacy and trust, AdvocateAI uses a verification flow. The AI doesn't call from a random bot number; it originates the call from the **user's own verified phone number**, making the company more likely to treat the call as a legitimate customer request.

### 3. ⚖️ Professional Negotiator Strategy
Instead of simple scripts, the AI acts as a **Consumer Rights Advocate**. It is programmed to:
*   Use a firm, confident, and professional tone.
*   Reference Order IDs and specific company failures.
*   Push for specific outcomes (e.g., Cash Refund over Vouchers).
*   Escalate to supervisors when necessary.

### 4. 🛡️ Financial Shielding & Privacy
Safety is paramount. The app includes a redaction layer that automatically masks sensitive data (Credit Cards, OTPs, Passwords) before any information is sent to the AI models or API.

### 5. 📊 Live "Battle Log"
Users can watch their dispute unfold in real-time through a professional dashboard, seeing every event from "Dialing" to "Connected" to "Resolved."

---

## 🚀 Technical Architecture

*   **Backend:** FastAPI, Python 3.x, SQLite (for persistent user and dispute tracking).
*   **AI Engine:** Anthropic Claude 3.5 Sonnet (for negotiation strategy and translation).
*   **Voice Infrastructure:** CALL-E API (for autonomous phone call execution).
*   **Frontend:** High-fidelity Responsive Dashboard (HTML5/CSS3/JS).

---

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd AdvocateAI
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Create a `.env` file in the root directory (use `.env.example` as a template):
```text
CALLE_API_KEY=your_key_here
CALLE_BASE_URL=https://api.calle.ai
ANTHROPIC_API_KEY=your_key_here
PUBLIC_WEBHOOK_URL=your_webhook_url
CALLE_MOCK=true
```

### 4. Run the Application
```bash
uvicorn app.main:app --reload
```

---

## 📈 Impact
AdvocateAI democratizes access to justice. It allows a person speaking only Telugu in a small village to effectively negotiate a refund from a global corporation in Germany or the US, ensuring that language and confidence are no longer barriers to consumer rights.
