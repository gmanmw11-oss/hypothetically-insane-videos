RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [
 [("You're being dragged out to sea.", .05), ("Your friend screams: swim back!", .1)],
 [("Swim to shore, swim sideways, or dive under?", .05), ("Comment your pick. Now!", .15)],
 [("If you picked shore, big mistake.", .05), ("This is a rip current, rushing out to sea.", .08)],
 [("It can hit eight feet per second.", .05), ("Faster than an Olympic swimmer!", .08)],
 [("Fight it, and your energy drains fast.", .05), ("Diving under? It still carries you out.", .08)],
 [("That's why rips cause over eighty percent of surf beach rescues.", .08)],
 [("Swim sideways, parallel to the shore!", .05), ("Rips are narrow, so you slip right out,", .02), ("then angle back in. Safe!", .08)],
 [("Too tired? Float, and wave for help.", .08)],
 [("Spot the gap where waves aren't breaking.", .08)],
 [("So, what did YOU pick? Comment it below!", .4)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
