import asyncio, json, os, subprocess, edge_tts
# each scene = list of (line, pause_after_seconds)
SCENES = [
 [("You're falling into an active volcano.", .4), ("The lava below is over a thousand degrees.", .4), ("And the lava isn't even the deadliest thing here.", .7)],
 [("Stay till the end, because what happens when you hit the lava is nothing like the movies.", .6)],
 [("This is Mount Nyiragongo, in the Congo.", .3), ("It holds one of the largest lava lakes on Earth.", .35), ("In 1977, its lava raced downhill at up to sixty kilometers an hour.", .6)],
 [("First, the heat.", .25), ("Even near the edge, the air feels like an open oven.", .4), ("Then, the gas.", .25), ("Volcanoes release carbon dioxide, and it's heavier than air, so it can pool inside the crater.", .35), ("You can't smell it.", .25), ("You'd just...", .3), ("pass out.", .6)],
 [("Now, the fall.", .3), ("Movies show people sinking slowly into lava.", .3), ("But lava is about three times denser than water.", .35), ("So you wouldn't sink.", .3), ("You'd hit the surface...", .3), ("and stay there.", .6)],
 [("And that surface can reach around twelve hundred degrees Celsius.", .35), ("Almost twice the melting point of aluminum.", .6)],
 [("And if the volcano erupts?", .35), ("A pyroclastic flow, an avalanche of scorching gas and rock, can race downhill at over a hundred kilometers an hour.", .35), ("That's what destroyed Pompeii.", .6)],
 [("But here's the twist.", .35), ("Lava is rarely what kills people.", .35), ("Most volcano deaths come from pyroclastic flows, mudflows, and toxic gas.", .6)],
 [("So you wouldn't sink.", .2), ("You wouldn't slowly melt.", .3), ("The volcano would get you long before the lava did.", .5), ("Would you look over the edge?", .3), ("Comment yes or no, and follow Hypothetically Insane for more.", 1.2)],
]
async def one(path, text):
    c = edge_tts.Communicate(text, "en-US-ChristopherNeural", rate="-3%", boundary="WordBoundary", proxy=os.environ["HTTPS_PROXY"])
    audio = bytearray(); words = []
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary": words.append({"w": ch["text"], "s": ch["offset"]/1e7, "e": (ch["offset"]+ch["duration"])/1e7})
    open(path, "wb").write(audio)
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))
    return words, dur
async def main():
    out = []
    for i, sc in enumerate(SCENES):
        lines = []
        for j, (text, pause) in enumerate(sc):
            p = f"audio/s{i}_{j}.mp3"
            words, dur = await one(p, text)
            # trim tail silence estimate: use last word end + 0.12 as effective duration
            eff = min(dur, words[-1]["e"] + 0.15) if words else dur
            lines.append({"text": text, "file": p, "words": words, "dur": eff, "pause": pause})
        out.append(lines)
    json.dump(out, open("audio/lines.json", "w"), indent=1)
    t = 0.3
    for sc in out:
        for l in sc: t += l["dur"] + l["pause"]
    print("total ~", round(t + 1.0, 1), "s")
asyncio.run(main())
