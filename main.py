from agent import app
from config import *
from elevenlabs.client import ElevenLabs
from voice import record_voice
from transcribe import transcribe

client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

print("Welcome! I'm Sarah.")

while True:
    record_voice()
    msg = transcribe()
    print("Patient:", msg)

    if msg.lower() == "bye":
        break

    result = app.invoke({
        "message": msg,
        "reply": ""
    })

    reply = result["reply"]
    print("Sarah:", reply)

    audio = client.text_to_speech.convert(
        text=reply,
        voice_id="EXAVITQu4vr4xnSDxMaL",
        model_id="eleven_multilingual_v2"
    )

    with open("sarah.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)