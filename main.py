"""CLI: python main.py <audio-file>  ->  transcript, reply text, and spoken reply (mp3)."""
from __future__ import annotations

import sys

from dotenv import load_dotenv

load_dotenv()

from assistant import VoiceAssistant  # noqa: E402


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <audio.mp3|.wav|.m4a>")
        raise SystemExit(1)

    assistant = VoiceAssistant()
    turn = assistant.handle_turn(sys.argv[1])
    print(f"you said : {turn['transcript']}")
    print(f"assistant: {turn['reply']}")
    print(f"audio out: {turn['audio']}")


if __name__ == "__main__":
    main()
