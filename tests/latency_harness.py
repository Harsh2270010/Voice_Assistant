import time
import numpy as np
import soundfile as sf
import requests

def now_ms():
    return int(time.time()*1000)

class DummyNetwork:
    def send(self, frames):
        time.sleep(0.04) # simulate 40ms network


class DummyASR:
    def transcribe(self, frames):
        time.sleep(0.04) # 40ms
        return "what is the weather"


class DummyNLU:
    def query(self, text):
        time.sleep(0.04)
        return ["doc1 content", "doc2 content"]


class DummyLLM:
    def generate(self, text, contexts):
        time.sleep(0.06)
        return "Short answer about weather"


class DummyTTS:
    def synth(self, text):
        time.sleep(0.03)
        return np.zeros(16000, dtype=np.float32)

def run_once(wavfile):
    data, sr = sf.read(wavfile)
# assume user utterance already captured; we measure from end-of-speech start
    t0 = now_ms()


# encode
    t1 = now_ms()
# simulate frame encoding
    time.sleep(0.02)
    t2 = now_ms()


    net = DummyNetwork(); net.send(None)
    t3 = now_ms()


    asr = DummyASR(); text = asr.transcribe(None)
    t4 = now_ms()


    nlu = DummyNLU(); ctx = nlu.query(text)
    t5 = now_ms()


    llm = DummyLLM(); ans = llm.generate(text, ctx)
    t6 = now_ms()


    tts = DummyTTS(); audio = tts.synth(ans)
    t7 = now_ms()


# network back
    time.sleep(0.01)
    t8 = now_ms()


    timings = {
        'encode': t2-t1,
        'uplink_net': t3-t2,
        'asr': t4-t3,
        'nlu': t5-t4,
        'llm': t6-t5,
        'tts': t7-t6,
        'downlink_net': t8-t7,
        'total': t8-t0
    }
    return timings


if __name__ == '__main__':
    import sys
    wav = sys.argv[1] if len(sys.argv)>1 else 'tests/sample_utterance.wav'
    runs = 20
    all_t = []
    for i in range(runs):
        t = run_once(wav)
        print(i, t)
        all_t.append(t['total'])
    arr = np.array(all_t)
    print('P50', np.percentile(arr,50), 'P95', np.percentile(arr,95), 'P99', np.percentile(arr,99))