RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("Your nose suddenly starts bleeding. A lot.", .05), ("Your friend says: tilt your head back!", .3)],
 [("Head back, lean forward and pinch, or lie down?", .05), ("Pick one. Now!", .05)],
 [("Head back? Big mistake.", .05), ("The blood runs down your throat, and swallowing it can make you throw up.", .08)],
 [("Lying down? Same problem.", .05), ("The blood still drains into your throat.", .08)],
 [("The right answer? Sit up, and lean forward.", .05), ("Pinch the soft part of your nose, and breathe through your mouth.", .08)],
 [("Hold it for ten to fifteen minutes, and don't let go to check.", .05), ("Still bleeding after twenty minutes? Get medical help. Stopped!", 1.6)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one with the nosebleed.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
