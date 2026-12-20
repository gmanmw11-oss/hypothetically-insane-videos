import asyncio, json, os, subprocess, edge_tts
VOICE_NAME = "en-US-AndrewMultilingualNeural"; RATE = "+8%"
exec(open("script.py").read())   # defines VOICE
async def one(path, text, o=None):
    o = o or {}
    for attempt in range(12):
        try:
            c = edge_tts.Communicate(text, o.get("voice", VOICE_NAME), rate=o.get("rate", RATE), pitch=o.get("pitch", "+0Hz"), volume=o.get("vol", "+0%"), boundary="WordBoundary", proxy=os.environ["HTTPS_PROXY"])
            audio = bytearray(); words = []
            async for ch in c.stream():
                if ch["type"] == "audio": audio += ch["data"]
                elif ch["type"] == "WordBoundary": words.append({"w": ch["text"], "s": ch["offset"]/1e7, "e": (ch["offset"]+ch["duration"])/1e7})
            if audio and words: break
            raise RuntimeError("empty audio")
        except Exception as e:
            print("retry", attempt, str(e)[:60]); await asyncio.sleep(2 + attempt * 2)
    if not audio or not words: raise SystemExit("TTS failed: " + text)
    open(path, "wb").write(audio)
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))
    return words, dur
async def main():
    os.makedirs("audio", exist_ok=True)
    out = []
    for i, sc in enumerate(VOICE):
        lines = []
        for j, ent in enumerate(sc):
            text, pause = ent[0], ent[1]; o = ent[2] if len(ent) > 2 else {}
            p = f"audio/s{i}_{j}.mp3"; cj = p[:-4] + ".json"
            key = [text, VOICE_NAME, RATE] + ([o] if o else [])
            if os.path.exists(cj) and json.load(open(cj))["key"] == key:
                c_ = json.load(open(cj)); words, dur = c_["words"], c_["dur"]
            else:
                words, dur = await one(p, text, o)
                json.dump({"key": key, "words": words, "dur": dur}, open(cj, "w"))
            eff = min(dur, words[-1]["e"] + 0.1) if words else dur
            lines.append({"text": text, "file": p, "words": words, "dur": eff, "pause": pause})
        out.append(lines)
    json.dump(out, open("audio/lines.json", "w"), indent=1)
    t = float(__import__("os").environ.get("HI_LEAD","0.3"))
    for sc in out:
        for l in sc: t += l["dur"] + l["pause"]
    print("total ~", round(t + 0.3, 1), "s")
asyncio.run(main())
