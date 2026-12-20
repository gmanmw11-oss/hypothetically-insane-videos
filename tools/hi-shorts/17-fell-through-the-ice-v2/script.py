RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [
 [("You just fell through the ice.", .05), ("Your friend screams: ditch your coat!", .1)],
 [("Stand up on the edge, belly slide out flat, or rip off your coat?", .05), ("Pick one. Now!", .15)],
 [("If you stood up, big mistake.", .05), ("All your weight on one spot, and the ice breaks again.", .08)],
 [("And that coat? Keep it on.", .05), ("It traps air, and helps you float.", .08)],
 [("Now remember: one, ten, one.", .05), ("One minute of gasping. Slow your breathing.", .03), ("Ten minutes before your arms stop working.", .03), ("About an hour before you pass out.", .08)],
 [("Too weak to climb? Arms on the ice, and yell for help.", .08)],
 [("Got strength? Turn back the way you came. That ice held you.", .05), ("Arms flat on the ice, kick to get flat, and slide out.", .05), ("Then roll away. Safe!", .08)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one falling through the ice.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
