RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("Your phone just fell in the water.", .05), ("Your friend says: put it in rice!", .3)],
 [("Rice, a hair dryer, or turn it off and let it air dry?", .05), ("Pick one. Now!", .05)],
 [("Rice? Big mistake.", .05), ("Even a major phone maker warns against it. Tiny bits of rice can get stuck inside.", .08)],
 [("A hair dryer? Also bad.", .05), ("Heat can damage the battery and the parts inside.", .08)],
 [("The right answer? Turn it off.", .05), ("Gently tap it with the charging port facing down, then let it air dry where there's a breeze.", .08)],
 [("And don't charge it until it's fully dry.", .05), ("That can take up to a day. Then try it. That's its best chance!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOUR phone is the one that drowns.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
