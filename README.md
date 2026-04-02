# Twin_voice 

Interface vocale push-to-talk pour interagir avec Claude Code à la voix.

## Ce que ça fait

- Détecte automatiquement le meilleur micro disponible (Nortec > USB > intégré)
- Enregistre ta voix pendant que tu maintiens **F9**
- Transcrit avec **Whisper** (`small`, local, offline)
- Envoie à **Claude Code** avec mémoire de session
- Répond à l'oral via **gTTS + pygame** (voix française, accélérée)
- Switch oral/écrit à la volée avec **F10**

## Raccourcis

| Touche | Action |
|--------|--------|
| `F9` maintenu | Enregistrer |
| `F10` | Switch oral / écrit |
| `F11` | Reset mémoire de session |
| `F12` | Quitter |

## Installation

```bash
pip install openai-whisper pyaudio gtts pygame pydub keyboard numpy
```

> Si `pyaudio` échoue : `pip install pipwin && pipwin install pyaudio`  
> `ffmpeg` requis pour `pydub` : `winget install ffmpeg`

## Lancement

```bash
python twin_voice.py
```

## Configuration

Toutes les options sont en haut du fichier :

```python
PTT_KEY        = "F9"      # Touche push-to-talk
TOGGLE_TTS_KEY = "F10"     # Switch oral/écrit
WHISPER_MODEL  = "small"   # tiny | base | small | medium
SPEECH_SPEED   = 1.35      # Vitesse de lecture TTS
```

## Stack

- **STT** : openai-whisper (local, offline)
- **TTS** : gTTS (Google, online) + pydub pour la vitesse
- **Audio** : pyaudio + pygame
- **Hotkeys** : keyboard

## Dettes connues

| Statut | Description |
|--------|-------------|
| 🟢 | Mode `-p` non-interactif — chaque message est une session indépendante. Contourné par historique injecté dans chaque prompt. |
| 🟢 | gTTS nécessite une connexion internet. Pas de fallback offline pour l'instant. |
| 🔴 | Wake word non implémenté — push-to-talk uniquement. |

## Roadmap

- [ ] Wake word "Hey Claude" (Porcupine)
- [ ] Session Claude Code continue (pipe stdin)
- [ ] Lancement depuis n'importe où sur le PC