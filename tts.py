import re
import os
import tempfile
import time

import pygame
from gtts import gTTS
from pydub import AudioSegment

from config import SPEECH_SPEED


def clean_for_speech(text):
    text = re.sub(r"```[\s\S]*?```", "j'ai généré le code correspondant.", text)
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"#{1,6}\s*", "", text)
    text = re.sub(r"^\|.*\|.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*[-–—]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*\d+\.\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)
    text = re.sub(r"\n{2,}", ". ", text)
    text = re.sub(r"\n", ", ", text)
    text = re.sub(r"\s{2,}", " ", text)
    text = re.sub(r"\.\s*\.", ".", text)
    return text.strip()


def generate_tts_file(text):
    tts = gTTS(text=text, lang="fr")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        raw_path = f.name
    tts.save(raw_path)

    audio = AudioSegment.from_mp3(raw_path)
    fast = audio.speedup(playback_speed=SPEECH_SPEED)
    fast_path = raw_path.replace(".mp3", "_fast.mp3")
    fast.export(fast_path, format="mp3")
    os.remove(raw_path)
    return fast_path


def play_audio_file(path):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.05)
    pygame.mixer.music.unload()
    os.remove(path)


def speak(text):
    try:
        cleaned = clean_for_speech(text)
        fast_path = generate_tts_file(cleaned)
        try:
            play_audio_file(fast_path)
        except Exception:
            if os.path.exists(fast_path):
                os.remove(fast_path)
            raise
    except Exception as e:
        print(f"[TTS ERROR] {e}")
