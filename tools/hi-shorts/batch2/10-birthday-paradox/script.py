RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("There are 23 kids in your class.", .05), ("Your friend says: no way two share a birthday. There are 365 days!", .3)],
 [("What are the odds two kids match? Under ten percent, about fifty percent, or ninety nine percent?", .05), ("Pick one. Now!", .05)],
 [("Under ten percent? Big mistake.", .05), ("It's not just about YOUR birthday. Any two kids can match.", .08)],
 [("Ninety nine percent? Too high, for now.", .05), ("You'd need about fifty seven kids for that.", .08)],
 [("The right answer? About fifty percent!", .05), ("Twenty three kids make two hundred fifty three pairs. That's a lot of chances to match.", .08)],
 [("With fifty kids? Ninety seven percent.", .05), ("With seventy, it's over ninety nine point nine percent. Match!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("and tell us if YOU share a birthday with someone!", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
