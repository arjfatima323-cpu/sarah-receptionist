import streamlit as st
from agent import app
import streamlit as st
ELEVENLABS_API_KEY = st.secrets["ELEVENLABS_API_KEY"]
from elevenlabs.client import ElevenLabs

st.title("Sarah - Doctor Receptionist")

client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

msg = st.text_input("Ask Sarah")

if st.button("Send") and msg:
    result = app.invoke({
        "message": msg,
        "reply": ""
    })

    reply = result["reply"]
    st.write("Sarah:", reply)

    audio = client.text_to_speech.convert(
        text=reply,
        voice_id="EXAVITQu4vr4xnSDxMaL",
        model_id="eleven_multilingual_v2"
    )

    with open("sarah.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)

    st.audio("sarah.mp3")
