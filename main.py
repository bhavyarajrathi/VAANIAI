import os
from fastapi import FastAPI, Request, Response
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Mount current directory to serve local .wav files
app.mount("/static", StaticFiles(directory="."), name="static")

# YOUR EXACT ACTIVE NGROK BASE URL (Change if ngrok restarts)
BASE_URL = "https://ninqc-2405-201-6807-8141-e59e-6506-1d8c-b309.free.pinggy.net"

@app.post("/voice")
async def voice_entry(request: Request):
    """Initial entry point: Welcomes user and gathers language selection."""
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Gather numDigits="1" action="{NGROK_BASE_URL}/process-language" method="POST" timeout="10">
            <Play>{NGROK_BASE_URL}/static/INTRO.wav</Play>
        </Gather>
        <Say>We did not receive any input. Goodbye.</Say>
    </Response>"""
    return Response(content=twiml, media_type="application/xml")

@app.post("/process-language")
async def process_language(request: Request):
    """Handles language selection: 1 for English, 2 for Hindi."""
    form_data = await request.form()
    digit = form_data.get("Digits")

    if digit == "1":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Gather numDigits="1" action="{NGROK_BASE_URL}/process-english-menu" method="POST" timeout="10">
                <Play>{NGROK_BASE_URL}/static/1%20ENG.wav</Play>
            </Gather>
        </Response>"""
    elif digit == "2":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Gather numDigits="1" action="{NGROK_BASE_URL}/process-hindi-menu" method="POST" timeout="10">
                <Play>{NGROK_BASE_URL}/static/1%20HIN.wav</Play>
            </Gather>
        </Response>"""
    else:
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/INVALID%20START.wav</Play>
            <Redirect>{NGROK_BASE_URL}/voice</Redirect>
        </Response>"""
        
    return Response(content=twiml, media_type="application/xml")

@app.post("/process-english-menu")
async def process_english_menu(request: Request):
    """Handles English menu selections."""
    form_data = await request.form()
    digit = form_data.get("Digits")

    if digit == "1":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/2%20ENG.wav</Play>
            <Hangup/>
        </Response>"""
    elif digit == "2":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/3%20ENG.wav</Play>
            <Hangup/>
        </Response>"""
    elif digit == "3":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/CC.wav</Play>
            <Dial>+918273495349</Dial>
        </Response>"""
    else:
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/INVALID%20START.wav</Play>
            <Redirect>{NGROK_BASE_URL}/voice</Redirect>
        </Response>"""

    return Response(content=twiml, media_type="application/xml")

@app.post("/process-hindi-menu")
async def process_hindi_menu(request: Request):
    """Handles Hindi menu selections."""
    form_data = await request.form()
    digit = form_data.get("Digits")

    if digit == "1":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/2%20HIN.wav</Play>
            <Hangup/>
        </Response>"""
    elif digit == "2":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/3%20HIN.wav</Play>
            <Hangup/>
        </Response>"""
    elif digit == "3":
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/CC.wav</Play>
            <Dial>+918273495349</Dial>
        </Response>"""
    else:
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Play>{NGROK_BASE_URL}/static/INVALID%20START.wav</Play>
            <Redirect>{NGROK_BASE_URL}/voice</Redirect>
        </Response>"""

    return Response(content=twiml, media_type="application/xml")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("test:app", host="127.0.0.1", port=5000, reload=True)
