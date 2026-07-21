"""Voice assistant pipeline: Whisper STT -> LLM -> TTS.

Processes one conversational turn end to end: an audio file in, a spoken reply out.
For low-latency streaming or telephony, see the production notes in the README
(OpenAI Realtime API, Retell AI, ElevenLabs).
"""
from __future__ import annotations

import os

from openai import OpenAI

STT_MODEL = os.getenv("STT_MODEL", "whisper-1")
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o-mini")
TTS_MODEL = os.getenv("TTS_MODEL", "gpt-4o-mini-tts")
TTS_VOICE = os.getenv("TTS_VOICE", "alloy")

SYSTEM = "You are a friendly voice assistant. Keep replies short, natural, and easy to speak aloud."


class VoiceAssistant:
    def __init__(self) -> None:
        self.client = OpenAI()
        self.history: list[dict] = [{"role": "system", "content": SYSTEM}]

    def transcribe(self, audio_path: str) -> str:
        with open(audio_path, "rb") as audio:
            result = self.client.audio.transcriptions.create(model=STT_MODEL, file=audio)
        return result.text

    def respond(self, user_text: str) -> str:
        self.history.append({"role": "user", "content": user_text})
        response = self.client.chat.completions.create(
            model=CHAT_MODEL, messages=self.history, temperature=0.6
        )
        reply = response.choices[0].message.content or ""
        self.history.append({"role": "assistant", "content": reply})
        return reply

    def synthesize(self, text: str, out_path: str = "reply.mp3") -> str:
        with self.client.audio.speech.with_streaming_response.create(
            model=TTS_MODEL, voice=TTS_VOICE, input=text
        ) as response:
            response.stream_to_file(out_path)
        return out_path

    def handle_turn(self, audio_path: str, out_path: str = "reply.mp3") -> dict:
        transcript = self.transcribe(audio_path)
        reply = self.respond(transcript)
        audio = self.synthesize(reply, out_path)
        return {"transcript": transcript, "reply": reply, "audio": audio}
