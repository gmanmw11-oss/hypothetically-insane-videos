RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [
 [("You just fell through the ice.", .05), ("Your friend screams: ditch your coat!", .1)],
 [("Climb out standing up, belly slide out flat, or rip off your coat?", .05), ("Pick one. Now!", .15)],
 [("If you stood up, big mistake.", .05), ("All your weight on one spot, and the ice breaks again.", .08)],
 [("And that coat? Keep it on.", .05), ("It traps air, and helps you float.", .08)],
 [("First, the icy water makes you gasp.", .05), ("Give it one minute. Slow your breathing.", .08)],
 [("Then you've got about ten minutes before your arms stop working.", .08)],
 [("So turn back the way you came. That ice held you.", .05), ("Arms on the ice, kick your legs, and slide out flat.", .05), ("Then roll away. Safe!", .08)],
 [("Can't get out? Keep your arms on the ice, and yell for help.", .08)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one falling through the ice.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
