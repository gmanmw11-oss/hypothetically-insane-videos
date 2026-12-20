RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("Game show. Three doors. One car, two goats.", .05), ("You pick door one. The host, who knows where the car is, opens door three. A goat.", .05), ("Your friend yells: it's fifty fifty, just stay!", .3)],
 [("Stay, switch, or does it not matter?", .05), ("Pick one. Now!", .05)],
 [("Staying? Big mistake.", .05), ("Your first pick only had a one in three chance. That doesn't change.", .08)],
 [("And it's not fifty fifty.", .05), ("The host always opens a goat door, so the other two in three chances move to door two.", .08)],
 [("The right answer? Switch!", .05), ("Switching wins two out of three times.", .08)],
 [("Still not sure? Imagine a hundred doors. You pick one, and the host opens ninety eight goats.", .05), ("Would you stay? Switch! Car!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one driving home a goat.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
