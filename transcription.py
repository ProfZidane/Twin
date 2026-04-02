import numpy as np


def transcribe(audio_bytes, model):
    audio_np = np.frombuffer(audio_bytes, dtype=np.int16).astype(np.float32) / 32768.0
    result = model.transcribe(audio_np, language="fr", fp16=False)
    text = result["text"].strip()
    print(f"[STT] {text}")
    return text
