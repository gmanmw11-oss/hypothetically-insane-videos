RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("One million dollars right now, or one penny, doubled every day for thirty days?", .05), ("Your friend yells: take the million!", .3)],
 [("The million, the penny, or is it about the same?", .05), ("Pick one. Now!", .05)],
 [("Took the million? Big mistake.", .05), ("Yes, on day ten the penny is only five dollars and twelve cents. But keep watching.", .08)],
 [("About the same? Not even close.", .05), ("Day twenty: over five thousand dollars. And it keeps doubling.", .08)],
 [("The right answer? The penny! But here's the scary part.", .05), ("On day twenty seven, it's only six hundred seventy one thousand. The million is still winning!", .08)],
 [("Then it doubles. Day twenty eight: one point three million.", .02), ("Day thirty? Over five point three million! The penny wins by four million. Rich!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one who takes the wrong deal.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
