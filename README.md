# 🎙️ Voice AI Assistant

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/Whisper-412991?style=flat&logo=openai&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

A clean **speech-to-speech** pipeline: transcribe an audio turn with **Whisper**, generate a reply with an LLM, and speak it back with **text-to-speech**. The core of a voice agent, in three small, swappable stages.

## Pipeline

```mermaid
flowchart LR
    A[Audio in] --> S[Whisper STT]
    S --> L[LLM reply]
    L --> T[TTS]
    T --> O[Audio out]
```

## Features

- **Whisper** speech-to-text
- **LLM reply** with conversation history, tuned to be short and speakable
- **Text-to-speech** reply written to an audio file
- One method — `handle_turn(audio)` — runs the whole turn and returns transcript + reply + audio path
- Stages are independent, so you can swap any of them (e.g. **ElevenLabs** for premium voices)

## Quickstart

```bash
pip install -r requirements.txt
cp .env.example .env          # add your OPENAI_API_KEY
python main.py your_question.mp3
```

```
you said : What's the capital of France?
assistant: It's Paris.
audio out: reply.mp3
```

*(Record a short `.mp3`/`.wav`/`.m4a` on your phone or with any audio tool to try it.)*

## Taking it to production

| Need | Use |
|---|---|
| Low-latency, barge-in streaming | **OpenAI Realtime API** |
| Phone / telephony voice agents | **Retell AI** |
| High-quality / cloned voices | **ElevenLabs** |

This repo is the batch (turn-by-turn) version — the clearest way to see the STT → LLM → TTS flow before wiring up streaming.

## Project layout

| File | Responsibility |
|---|---|
| `assistant.py` | `VoiceAssistant`: transcribe → respond → synthesize |
| `main.py` | CLI for a single audio turn |

---

> Reference implementation / demo — bring your own API key. Released under the MIT License.
