"""Wrong Century narration: one edge-tts clip per beat, with word timings. Run inside an episode folder."""
import asyncio, json, os, subprocess, edge_tts

ns = {}
exec(open("script.py").read(), ns)
VOICE, NAME, RATE, PITCH = ns["VOICE"], ns["VOICE_NAME"], ns["RATE"], ns["PITCH"]


async def one(path, text):
    for attempt in range(10):
        try:
            c = edge_tts.Communicate(text, NAME, rate=RATE, pitch=PITCH, boundary="WordBoundary",
                                     proxy=os.environ.get("HTTPS_PROXY"))
            audio, words = bytearray(), []
            async for ch in c.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append({"w": ch["text"], "s": ch["offset"] / 1e7, "e": (ch["offset"] + ch["duration"]) / 1e7})
            if audio and words:
                open(path, "wb").write(audio)
                dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
                return words, dur
            raise RuntimeError("empty")
        except Exception as e:
            print("retry", attempt, str(e)[:80])
            await asyncio.sleep(2 + 2 * attempt)
    raise SystemExit("TTS failed: " + text)


async def main():
    os.makedirs("audio", exist_ok=True)
    out, t = [], 0.15
    for i, (text, pause) in enumerate(VOICE):
        p, cj = f"audio/b{i:02d}.mp3", f"audio/b{i:02d}.json"
        key = [text, NAME, RATE, PITCH]
        if os.path.exists(cj) and json.load(open(cj))["key"] == key:
            c = json.load(open(cj)); words, dur = c["words"], c["dur"]
        else:
            words, dur = await one(p, text)
            json.dump({"key": key, "words": words, "dur": dur}, open(cj, "w"))
        eff = min(dur, words[-1]["e"] + 0.08)
        out.append({"text": text, "file": p, "words": words, "dur": eff, "pause": pause, "start": t})
        t += eff + pause
    json.dump({"beats": out, "total": t + 0.6}, open("audio/timeline.json", "w"), indent=1)
    print("total", round(t + 0.6, 2), "s")

asyncio.run(main())
