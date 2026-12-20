RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("You're in an open field, and thunder is rumbling.", .05), ("Your friend yells: hide under that tree!", .3)],
 [("Hide under the tree, lie flat on the ground, or run to the car?", .05), ("Pick one. Now!", .05)],
 [("The tree? Big mistake.", .05), ("Lightning hits tall things, and it can jump from the tree to you.", .08)],
 [("Lying flat? Also bad.", .05), ("Lightning spreads through the ground, and lying down gives it more of you.", .08)],
 [("The right answer? Get in the car! A building is even better.", .05), ("But it's not the rubber tires that protect you. It's the metal shell around you.", .08)],
 [("If you can hear thunder, you're close enough to be struck. Lightning can hit ten miles away.", .05), ("So stay inside until thirty minutes after the last thunder. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one stuck in the storm.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
