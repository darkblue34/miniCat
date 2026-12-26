#!/usr/bin/env python3
"""Turkish voice takes with edge-tts, with exact word times (no whisper needed).

  usage: python tools/ses_tr.py <piece dir> [--ayar ses_ayar.json] [--okunus okunus.json]

Reads <piece>/voice/script.json (one line per beat; a line may hold several sentences), writes for every line
voice/<id>.mp3 and voice/<id>.words.json, and sets "file" on the line. Then: node tools/voice.mjs <piece>.
Voice settings: --ayar {"ses","hiz","perde","ses_seviyesi","isleme"}; pronunciation list: --okunus {"written": "spoken"}.
"""
import argparse
import asyncio
import json
import os
import subprocess

import edge_tts

DEFAULTS = {"ses": "tr-TR-AhmetNeural", "hiz": "+4%", "perde": "+0Hz", "ses_seviyesi": "+0%", "isleme": False}
PLAIN = str.maketrans({"â": "a", "Â": "A", "î": "i", "Î": "İ", "û": "u", "Û": "U", "'": "", "’": ""})
WARMTH = ("highpass=f=75,equalizer=f=160:t=q:w=1:g=2.5,equalizer=f=3800:t=q:w=1.2:g=1.5,"
          "acompressor=threshold=0.14:ratio=2.5:attack=5:release=90:makeup=2,aecho=0.85:0.9:18|41:0.09|0.05")


def load(path, fallback):
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return fallback


def spoken(text, names):
    for written, said in names.items():
        if written != "Not":
            text = text.replace(written, said)
    return text.translate(PLAIN)


async def take(text, settings):
    for attempt in range(5):
        try:
            com = edge_tts.Communicate(text, settings["ses"], rate=settings["hiz"], pitch=settings["perde"],
                                       volume=settings["ses_seviyesi"], boundary="WordBoundary")
            audio, words = b"", []
            async for chunk in com.stream():
                if chunk["type"] == "audio":
                    audio += chunk["data"]
                elif chunk["type"] == "WordBoundary":
                    t0 = chunk["offset"] / 1e7
                    words.append({"w": chunk["text"], "t0": round(t0, 3), "t1": round(t0 + chunk["duration"] / 1e7, 3)})
            return audio, words
        except Exception:
            if attempt == 4:
                raise
            await asyncio.sleep(2 + 2 * attempt)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piece")
    ap.add_argument("--ayar", default=None)
    ap.add_argument("--okunus", default=None)
    args = ap.parse_args()
    voice_dir = os.path.join(args.piece, "voice")
    script_path = os.path.join(voice_dir, "script.json")
    script = load(script_path, None)
    if script is None:
        raise SystemExit(f"yok: {script_path}")
    settings = {**DEFAULTS, **load(args.ayar, {})}
    names = load(args.okunus, {})
    for i, line in enumerate(script["lines"]):
        line_id = line.get("id") or f"l{i + 1}"
        audio, words = asyncio.run(take(spoken(line["text"], names), settings))
        if not words:
            raise SystemExit(f"kelime zamanı gelmedi: {line_id}")
        # keep the script's own spelling for the words when the counts agree (the voice hears the phonetic one)
        written = line["text"].split()
        if len(written) == len(words):
            for word, original in zip(words, written):
                word["w"] = original
        mp3 = os.path.join(voice_dir, f"{line_id}.mp3")
        raw = mp3 + ".raw.mp3" if settings.get("isleme") else mp3
        with open(raw, "wb") as f:
            f.write(audio)
        if settings.get("isleme"):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", WARMTH, mp3], check=True)
            os.remove(raw)
        with open(os.path.join(voice_dir, f"{line_id}.words.json"), "w", encoding="utf-8") as f:
            json.dump(words, f, ensure_ascii=False)
        line["id"], line["file"] = line_id, f"{line_id}.mp3"
        print(f"{line_id}: {len(words)} kelime, {words[-1]['t1']:.2f} sn")
    with open(script_path, "w", encoding="utf-8") as f:
        json.dump(script, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
