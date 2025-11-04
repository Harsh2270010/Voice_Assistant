import asyncio
import sounddevice as sd
import numpy as np
import opuslib

FRAME_MS = 20
SAMPLE_RATE = 16000
CHANNELS = 1
FRAME_SAMPLES = SAMPLE_RATE * FRAME_MS // 1000

class MicrophoneCapture:
    def __init__(self):
        self.stream = sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            blocksize=FRAME_SAMPLES,
            dtype="float32"
        )
        self.stream.start()
        self.encoder = opuslib.Encoder(SAMPLE_RATE, CHANNELS, opuslib.APPLICATION_AUDIO)

    async def capture_and_encode(self):
        print("🎙️ Starting microphone capture and Opus encoding...")
        while True:
            frame, _ = self.stream.read(FRAME_SAMPLES)
            pcm = (frame.flatten() * 32767).astype(np.int16).tobytes()
            packet = self.encoder.encode(pcm, FRAME_SAMPLES)

            # For demo, just print packet size
            print(f"📦 Encoded Opus frame: {len(packet)} bytes")
            await asyncio.sleep(FRAME_MS / 1000)


async def main():
    mic = MicrophoneCapture()
    await mic.capture_and_encode()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Capture stopped by user.")
