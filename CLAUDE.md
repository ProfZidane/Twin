# twin_voice — Project Context

Ce projet est l'interface vocale du digital twin. Il permet de parler à Claude Code via micro, avec transcription Whisper, réponse orale gTTS, et mémoire de session.

---

## Règles de code (non négociables)

### Architecture
- **Orient before execute** — clarifier les requirements avant d'écrire quoi que ce soit
- **Pas de classe si une fonction suffit** — préférer les fonctions pures et les dictionnaires de fonctions
- **Pas de dette structurelle** — mauvais nommage, mauvais patterns, architecture cassée = à corriger immédiatement
- Toute décision technique doit être documentée dans un ADR inline ou en commentaire

### Nommage
- Noms explicites, en anglais, qui décrivent l'intention — pas l'implémentation
- Pas d'abbréviations sauf conventions universelles (`tmp`, `idx`, `err`)
- Les fonctions sont des verbes : `detect_mic()`, `clean_for_speech()`, `send_to_claude()`

### Patterns préférés
- Dictionnaire de fonctions plutôt que `if/elif` chains
- Early return — pas de nesting profond
- Config en constantes en haut de fichier, jamais hardcodée dans le code
- Gestion d'erreur explicite avec messages clairs — pas de `except: pass`

### Stack autorisée
- Python 3.10
- `openai-whisper`, `pyaudio`, `gtts`, `pygame`, `pydub`, `keyboard`, `numpy`
- Pas de nouvelles dépendances sans justification explicite

---

## MVP = skateboard

Une feature incomplète mais parfaite dans son périmètre > une feature complète mais bancale.  
Chaque ajout doit répondre à un besoin réel, pas à une anticipation.

---

## Refactoring

Progressif, jamais brutal. On améliore quand un bloquant apparaît, pas par perfectionnisme.  
Règles du livre *Refactoring* de Martin Fowler — petits pas, tests verts, pas de réécriture from scratch sauf si structurellement cassé.

---

## Dette technique

Toute dette acceptée doit être :
1. Documentée avec un commentaire `# DEBT:` + raison + date
2. Classifiée : 🔴 dangereuse (à résorber dès que possible) ou 🟢 acceptable (consciente, contrôlée)

Exemple :
```python
# DEBT 🟢 2026-03-26 — session non-interactive (-p), perd le contexte entre appels
# À remplacer par un pipe stdin vers session claude continue
```

---

## Gate d'approbation

Ne jamais exécuter sans confirmation explicite :
- Toute modification de fichier de config
- Tout appel réseau non prévu
- Toute suppression de fichier

---

## Correction of Error (CoE)

Quand une erreur est résolue, la documenter ainsi :
```
## [DATE] — [Titre court]
**Symptôme** : ce qui s'est passé
**Cause** : pourquoi
**Fix** : ce qui a été fait
**Prévention** : comment éviter à l'avenir
```

---

## Réponses attendues de Claude

- Clarifier avant de coder si les specs sont floues
- Annoncer le plan avant d'agir (quoi, pourquoi, risques)
- Livrer un rapport après chaque tâche : résultat, dettes créées, points à review