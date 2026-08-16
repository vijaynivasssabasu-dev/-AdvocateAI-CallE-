# 🛡️ AdvocateAI: Your Personal Consumer Rights Agent
**Empowering Consumers through AI-Powered Professional Negotiation**

 The Problem: The "Corporate Wall"

We have all been there: you order a product online, it arrives damaged or not at all, and when you call customer support, you hit a wall.

The problem is three-fold:
1. The Language Barrier: Millions of users are fluent in their native languages (Telugu, Hindi, Malayalam, etc.) but struggle to negotiate a complex refund
or replacement in English.
2. The Confidence Gap: Most people don't know the "right words" to use. They are polite when they should be firm, and they accept vouchers when they deserve
a full refund.
3. The Emotional Drain: Spending hours on hold, dealing with scripted responses, and fighting for your own money is mentally exhausting.

In short: The power balance is tilted in favor of the corporation.

💡 How I Came Up with the Solution

I looked at the capabilities of CALL-E and realized that an AI agent doesn't just have to "make a call"—it can represent a person.

I asked myself: "What if the user didn't have to do the talking? What if they could simply tell an AI their problem in their native language, and the AI
could act as a professional, fearless advocate who knows exactly how to get a result?"

This led to the creation of AdvocateAI. I wanted to build a tool that turns a frustrated customer into a powerful consumer, using AI to handle the stress,
the language translation, and the negotiation strategy.

⚙️ How It Works (The Solution)

AdvocateAI is a specialized pipeline that converts a native-language complaint into a successful corporate resolution.

### 1. The Input (The Human Element)

The user enters their details in a dedicated Dispute Dashboard. They don't need to worry about professional English; they describe their problem in their
own native language (e.g., Telugu).

### 2. The Intelligence (The Strategist)

The app uses a Professional Negotiation Engine. It doesn't just translate word-for-word; it analyzes the intent and generates a Strategic Brief.
- Example: If the user says "My phone is broken," the AI transforms this into: "I am calling regarding Order #123. The product arrived defective. I am
requesting a full refund to the original payment method. If this is not possible, I would like to speak with a supervisor."

### 3. The Identity (The Legitimacy)

To ensure the company takes the call seriously, the app implements Verified Caller ID. The call originates from the user's own phone number, ensuring the
company sees the call as a legitimate customer request, not a bot.

### 4. The Execution (The Voice)

Using CALL-E, the AI executes the call. It handles the IVR menus, talks to the agent, and applies the negotiation strategy. It is programmed to be firm,
professional, and focused on the desired outcome.

### 5. The Resolution (The Result)

Once the call ends, the AI summarizes the outcome and translates it back into the user's native language. The user sees a "Battle Log" of the call and a
final confirmation of their refund or replacement.

### 🛡️ Layer 1: The Redaction Firewall (redact.py)

This is the first line of defense. Before any user text is sent to the AI (like Anthropic) or the calling API (CALL-E), it passes through a Redaction
Filter.
- How it works: It scans the text for patterns like Credit Card numbers, CVVs, and OTPs.
- The Protection: It automatically masks these secrets (e.g., replacing a card number with [REDACTED_CARD]). This ensures that sensitive financial data
never leaves your machine and is never stored in any AI's training data.

### 🛡️ Layer 2: Localized Data Isolation (SQLite)

I replaced all temporary memory with a local SQLite database (advocate_ai.db).
- How it works: Instead of storing data in a shared cloud or a public API, all user phone numbers and dispute details are stored in a local, encrypted-style
database file on the server.
- The Protection: Only the specific call_id associated with a user can access that user's data. There is no "global" list of numbers accessible to the
public.

### 🛡️ Layer 3: The .gitignore Shield (Publicity Firewall)

One of the biggest leaks in AI projects happens when developers accidentally upload their API keys or databases to GitHub.
- How it works: I created a custom .gitignore file that explicitly tells GitHub: "DO NOT UPLOAD the .env file and DO NOT UPLOAD the .db file."
- The Protection: This ensures that your secret keys and your users' private phone numbers stay on your private machine and are never made public on the
internet.

### 🛡️ Layer 4: Verified Identity Handshake

To prevent the system from being used for spam or harassment, I implemented a Verification Flow.
- How it works: A user cannot just enter any phone number and start calling. They must first go through the /api/verify-caller process.
- The Protection: This ensures that the person using the app actually owns the number they are using, preventing identity theft and protecting the system
from being abused.


🚀 Why This is Useful

AdvocateAI shifts the power back to the consumer. It provides:
- Equity: People who aren't fluent in English now have the same negotiating power as a native speaker.
- Efficiency: No more hours spent on hold; the AI handles the navigation and the negotiation.
- Stress Reduction: The user no longer has to deal with the anxiety of corporate conflict.

By combining multimodal AI and autonomous voice agents, AdvocateAI ensures that no customer is left unheard simply because of a language barrier or a lack
of confidence.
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
