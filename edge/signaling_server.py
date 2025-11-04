import asyncio
import json
from aiohttp import web
from aiortc import RTCPeerConnection, RTCSessionDescription

pcs = set()

async def index(request):
    return web.Response(content_type="text/html", text="✅ Signaling server running")

async def offer(request):
    params = await request.json()
    offer = RTCSessionDescription(sdp=params["sdp"], type=params["type"])

    pc = RTCPeerConnection()
    pcs.add(pc)

    @pc.on("iceconnectionstatechange")
    async def on_iceconnectionstatechange():
        print("ICE connection state:", pc.iceConnectionState)
        if pc.iceConnectionState == "failed":
            await pc.close()
            pcs.discard(pc)

    # audio track
    @pc.on("track")
    def on_track(track):
        print(f"🎤 Received track: {track.kind}")
        if track.kind == "audio":
            asyncio.ensure_future(save_audio(track))

    await pc.setRemoteDescription(offer)
    answer = await pc.createAnswer()
    await pc.setLocalDescription(answer)

    return web.Response(
        content_type="application/json",
        text=json.dumps(
            {"sdp": pc.localDescription.sdp, "type": pc.localDescription.type}
        ),
    )

async def save_audio(track):
    """Save incoming audio packets to file"""
    print("🎧 Saving incoming audio to 'received_audio.raw'")
    with open("received_audio.raw", "wb") as f:
        while True:
            frame = await track.recv()
            f.write(frame.to_ndarray().tobytes())

async def on_shutdown(app):
    coros = [pc.close() for pc in pcs]
    await asyncio.gather(*coros)
    pcs.clear()

def main():
    app = web.Application()
    app.on_shutdown.append(on_shutdown)
    app.router.add_get("/", index)
    app.router.add_post("/offer", offer)

    web.run_app(app, access_log=None, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
