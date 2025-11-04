import asyncio
import sounddevice as sd
import numpy as np
import opuslib

SAMPLE_RATE = 16000
CHANNELS = 1
FRAME_SIZE = 320  # 20 ms @ 16kHz

class StreamingOpusPlayer:
    def __init__(self):
        self.decoder = opuslib.Decoder(SAMPLE_RATE, CHANNELS)
        self.playing = False

    async def play_stream(self, queue: asyncio.Queue):
        """ Continuously play frames from async queue """
        self.playing = True
        print("🔊 Streaming audio playback started...")
        while self.playing:
            opus_bytes = await queue.get()
            if opus_bytes is None:
                break
            pcm = self.decoder.decode(opus_bytes, FRAME_SIZE, decode_fec=False)
            samples = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
            sd.play(samples, samplerate=SAMPLE_RATE)
            await asyncio.sleep(0.02)  # match 20ms frame duration
        print("🛑 Playback stopped.")

async def test_player():
    # simulate incoming packets
    from pathlib import Path
    player = StreamingOpusPlayer()
    queue = asyncio.Queue()

    async def fake_edge_source():
        if not Path("response.opus").exists():
            print("⚠️ response.opus not found — add a test file")
            await queue.put(None)
            return
        data = open("response.opus", "rb").read()
        await queue.put(data)
        await asyncio.sleep(0.02)
        await queue.put(None)

    await asyncio.gather(player.play_stream(queue), fake_edge_source())

if __name__ == "__main__":
    asyncio.run(test_player())
