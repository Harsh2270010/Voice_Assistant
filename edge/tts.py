import torch


def tts_text_to_audio(model_tacotron, model_vocoder, text, speaker_embedding=None):

    mel = model_tacotron.infer(text, speaker_embedding)
    wav = model_vocoder.inverse(mel)
    return wav