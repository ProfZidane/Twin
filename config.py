PTT_KEY        = "F9"
TOGGLE_TTS_KEY = "F10"
RESET_KEY      = "F11"
QUIT_KEY       = "F12"

WHISPER_MODEL  = "small"
SAMPLE_RATE    = 16000
CHANNELS       = 1
CHUNK          = 1024
SPEECH_SPEED   = 1.35  # 1.0 = normal, augmente pour accélérer

VOICE_SYSTEM_PROMPT = """Tu réponds uniquement à l'oral — comme si tu parlais à quelqu'un en face de toi.
Règles strictes :
- Pas de Markdown : zéro astérisque, tiret, dièse, backtick, tableau
- Pas de listes numérotées ou à puces — formule tout en phrases naturelles
- Si tu dois citer du code, dis juste ce que ça fait, pas le code lui-même
- Parle de façon conversationnelle, directe, comme un collègue senior qui explique
- Tu peux dire "premièrement... ensuite... enfin..." mais jamais de bullet points
- Garde tes réponses concises à l'oral — pas de pavés
"""
