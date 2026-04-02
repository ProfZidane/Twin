import pyaudio
import keyboard

from config import PTT_KEY, SAMPLE_RATE, CHANNELS, CHUNK


def detect_best_mic():
    pa = pyaudio.PyAudio()
    try:
        priority_keywords = ["nortec", "usb", "headset", "casque", "external", "microphone"]

        devices = []
        for i in range(pa.get_device_count()):
            info = pa.get_device_info_by_index(i)
            if info["maxInputChannels"] > 0:
                devices.append((i, info["name"].lower(), info))

        if not devices:
            raise RuntimeError("Aucun micro détecté.")

        best_idx = None
        best_name = ""
        for idx, name, info in devices:
            for kw in priority_keywords:
                if kw in name:
                    best_idx = idx
                    best_name = info["name"]
                    break
            if best_idx is not None:
                break

        if best_idx is None:
            best_idx, _, info = devices[0]
            best_name = info["name"]

        print(f"[MIC] {best_name} (index {best_idx})")
        return best_idx
    finally:
        pa.terminate()


def record_while_pressed(mic_index):
    pa = pyaudio.PyAudio()
    try:
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            input_device_index=mic_index,
            frames_per_buffer=CHUNK,
        )
        frames = []
        print(f"[REC] Enregistrement... (relâche {PTT_KEY} pour envoyer)")
        try:
            while keyboard.is_pressed(PTT_KEY):
                data = stream.read(CHUNK, exception_on_overflow=False)
                frames.append(data)
        finally:
            stream.stop_stream()
            stream.close()
    finally:
        pa.terminate()

    print("[REC] Terminé.")
    return b"".join(frames)
