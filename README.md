# VAANIAI
use main.py and extract and run all the steps needed in it
## Quick run steps

**1. Save the code** as `main.py`

**2. Install dependencies**
```bash
pip install fastapi uvicorn requests python-multipart qdrant-client sentence-transformers openai
```

**3. Set your API keys**
```bash
export RIME_API_KEY="your_rime_key"
export OPENROUTER_API_KEY="your_openrouter_key"
```
(Windows PowerShell instead: `$env:RIME_API_KEY="your_key"` and `$env:OPENROUTER_API_KEY="your_key"`)

**4. Run the server**
```bash
uvicorn main:app --reload --port 8000
```

**5. In a NEW terminal, start ngrok**
```bash
ngrok http 8000
```
Copy the `https://xxxx.ngrok-free.app` URL it gives you.

**6. Update the code**
Open `main.py`, replace this line with your actual ngrok URL:
```python
NGROK_BASE_URL = "https://YOUR-ACTUAL-NGROK-URL.ngrok-free.app"
```
Save — `uvicorn --reload` will auto-restart.

**7. Set Twilio webhook**
Go to console.twilio.com → Phone Numbers → your number → Voice Configuration → "A call comes in" → paste:
```
https://YOUR-ACTUAL-NGROK-URL.ngrok-free.app/voice
```
Method: `HTTP POST` → Save.

**8. Call your Twilio number** from your phone and test it live.

⚠️ Every time you restart ngrok, the URL changes — repeat steps 5-7 with the new URL.
