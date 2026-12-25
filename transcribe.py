import speech_recognition as sr

def transcribe():
    r = sr.Recognizer()

    with sr.AudioFile("patient.wav") as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.record(source)

    try:
        return r.recognize_google(audio, language="en-US")
    except:
        return "Please repeat."

print(transcribe())