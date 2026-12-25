import sounddevice as sd
from scipy.io.wavfile import write

def record_voice():
    fs = 16000
    print("Speak now...")

    audio = sd.rec(
        5 * fs,
        samplerate=fs,
        channels=1,
        dtype="int16",
        device=5
    )

    sd.wait()
    write("patient.wav", fs, audio)
    print("Recording saved!")
  