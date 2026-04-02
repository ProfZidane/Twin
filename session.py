import subprocess

from config import VOICE_SYSTEM_PROMPT

conversation_history = []


def build_prompt(history):
    lines = [VOICE_SYSTEM_PROMPT, ""]
    for msg in history:
        role = "Moi" if msg["role"] == "user" else "Claude"
        lines.append(f"{role}: {msg['content']}")
    lines.append("Claude:")
    return "\n".join(lines)


def send_to_claude(user_text):
    conversation_history.append({"role": "user", "content": user_text})

    print(f"\n[→ CLAUDE CODE] {user_text}\n")
    try:
        result = subprocess.run(
            ["claude", "-p", build_prompt(conversation_history)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        response = result.stdout.strip()
        if result.returncode != 0 and result.stderr:
            print(f"[ERR] {result.stderr[:200]}")

        if response:
            conversation_history.append({"role": "assistant", "content": response})

        return response
    except FileNotFoundError:
        return "Erreur : Claude Code n'est pas dans le PATH."
    except subprocess.TimeoutExpired:
        return "Timeout — Claude Code n'a pas répondu."


def reset_conversation():
    global conversation_history
    conversation_history = []
    print("[MEM] Conversation réinitialisée.")
