# edge/receiver.py
import asyncio
import sounddevice as sd
import numpy as np
from aiortc import MediaStreamTrack, RTCPeerConnection
from aiortc.contrib.media import MediaPlayer, MediaRecorder
from aiortc.contrib.signaling import TcpSocketSignaling

AUDIO_SAMPLE_RATE = 16000

class AudioSink(MediaStreamTrack):
    kind = "audio"

    async def recv(self):
        frame = await super().recv()
        pcm = frame.to_ndarray().astype(np.int16)
        sd.play(pcm, samplerate=AUDIO_SAMPLE_RATE)
        return frame

async def main():
    signaling = TcpSocketSignaling("127.0.0.1", 1234)
    pc = RTCPeerConnection()

    @pc.on("track")
    def on_track(track):
        print(f"🎙️ Received {track.kind}")
        if track.kind == "audio":
            local_sink = AudioSink(track)
            asyncio.ensure_future(local_sink.recv())

    await signaling.connect()
    await signaling.run(pc)

if __name__ == "__main__":
    asyncio.run(main())
