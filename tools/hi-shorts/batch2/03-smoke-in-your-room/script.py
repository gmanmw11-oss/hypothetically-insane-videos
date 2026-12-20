RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("You wake up, and your room is filling with smoke.", .05), ("Your brother yells: open the door and run!", .3)],
 [("Run out standing tall, crawl low, or hide under the bed?", .05), ("Pick one. Now!", .05)],
 [("Standing tall? Big mistake.", .05), ("Smoke and heat rise. The cleaner air is down low.", .08)],
 [("Hiding under the bed? Never.", .05), ("Firefighters can't find you, and you may have as little as two minutes to get out.", .08)],
 [("The right answer? Get low, and crawl.", .05), ("Before you open a door, touch it with the back of your hand.", .03), ("If it's hot, use another way out.", .08)],
 [("Get out, stay out, and call 911 from outside. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one waking up to smoke.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
