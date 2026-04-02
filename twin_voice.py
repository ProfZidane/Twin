"""
twin_voice.py — Interface vocale pour ton Digital Twin (Claude Code)
Push-to-talk + détection auto du micro + TTS switchable + mémoire de session
"""

import time

import whisper
import keyboard
import pygame

from config import PTT_KEY, TOGGLE_TTS_KEY, RESET_KEY, QUIT_KEY, WHISPER_MODEL, CHUNK
from audio import detect_best_mic, record_while_pressed
from transcription import transcribe
from tts import speak
from session import send_to_claude, reset_conversation


def register_hotkeys(state):
    def toggle_tts():
        state["tts"] = not state["tts"]
        print(f"[TTS] Mode → {'ORAL' if state['tts'] else 'ÉCRIT'}")

    def quit_app():
        print("[EXIT] Arrêt.")
        state["running"] = False

    keyboard.add_hotkey(TOGGLE_TTS_KEY, toggle_tts)
    keyboard.add_hotkey(QUIT_KEY, quit_app)
    keyboard.add_hotkey(RESET_KEY, reset_conversation)


def main():
    print("=" * 50)
    print("  DIGITAL TWIN — Interface Vocale")
    print(f"  {PTT_KEY}  → Maintenir pour parler")
    print(f"  {TOGGLE_TTS_KEY} → Switch mode oral/écrit")
    print(f"  {RESET_KEY} → Reset mémoire de session")
    print(f"  {QUIT_KEY} → Quitter")
    print("=" * 50)

    pygame.mixer.init()
    mic_idx = detect_best_mic()

    print("[WHISPER] Chargement du modèle small...")
    model = whisper.load_model(WHISPER_MODEL)
    print("[WHISPER] Prêt.\n")

    state = {"tts": True, "running": True}
    register_hotkeys(state)

    print(f"[PRÊT] Maintiens {PTT_KEY} pour parler. {RESET_KEY} pour reset la mémoire.\n")

    while state["running"]:
        if keyboard.is_pressed(PTT_KEY):
            time.sleep(0.05)
            if not keyboard.is_pressed(PTT_KEY):
                continue

            audio = record_while_pressed(mic_idx)
            if len(audio) < CHUNK * 2:
                print("[WARN] Trop court, ignoré.")
                continue

            text = transcribe(audio, model)
            if not text:
                continue

            response = send_to_claude(text)
            if response:
                print(f"\n[← CLAUDE CODE]\n{response}\n")
                if state["tts"]:
                    speak(response)

        time.sleep(0.05)


if __name__ == "__main__":
    main()
