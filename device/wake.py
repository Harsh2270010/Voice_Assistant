import sounddevice as sd
import numpy as np
import time
import os

from openwakeword import Model

MODEL_NAME = "hey_jarvis_v0.1"
model = Model(wakeword_models=[MODEL_NAME])

# Warm-up to avoid shape mismatch
_ = model.predict(np.zeros(16000, dtype=np.float32))

print(f"✅ Wake word model loaded: {MODEL_NAME}")
print("🎧 Listening... Say 'Hey Computer'")

SAMPLERATE = 16000
BLOCKSIZE = 512

def audio_callback(indata, frames, time_info, status):
    if status:
        print("⚠️", status)

    audio = indata[:, 0].astype(np.float32).flatten()
    preds = model.predict(audio)

    for name, prob in preds.items():
        if prob > 0.6:
            print(f"🎤 Wake word detected: {name} ({prob:.2f})")
            os.system("python device/capture_opus.py")
            time.sleep(2)

with sd.InputStream(channels=1, samplerate=SAMPLERATE, blocksize=BLOCKSIZE, callback=audio_callback):
    while True:
        time.sleep(0.1)
