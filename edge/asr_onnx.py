import onnxruntime as ort
import numpy as np


class ONNXRNNT:
    def __init__(self, model_path):
        self.sess = ort.InferenceSession(model_path, providers=['CPUExecutionProvider'])
        self.input_name = self.sess.get_inputs()[0].name


    def infer_chunk(self, audio_chunk):
        features = compute_mels(audio_chunk)
        outputs = self.sess.run(None, {self.input_name: features.astype(np.float32)})
        return greedy_decode(outputs)


def compute_mels(wave):

    return np.random.rand(1,100,80).astype(np.float32)


def greedy_decode(outputs):
    return "hello world"