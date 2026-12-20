RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("You just burned your hand on the stove.", .05), ("Your friend says: put butter on it!", .3)],
 [("Butter, ice, or cool running water?", .05), ("Pick one. Now!", .05)],
 [("Butter? Big mistake.", .05), ("It traps the heat in your skin, and can raise the risk of infection.", .08)],
 [("Ice? Also bad.", .05), ("It's so cold it can damage your skin even more.", .08)],
 [("The right answer? Cool running water!", .05), ("Keep it under for twenty minutes, and take off any rings before it swells.", .08)],
 [("Big blisters, or a burn bigger than your hand? See a doctor.", .05), ("Small burn? Cool it, cover it loosely, and you're good. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one who gets burned.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
