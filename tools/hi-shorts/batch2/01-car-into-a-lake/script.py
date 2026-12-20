RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("Your car just rolled into a lake.", .05), ("Your friend screams: call 911!", .3)],
 [("Call 911, wait for it to sink, or open the window right now?", .05), ("Pick one. Now!", .05)],
 [("If you called first, big mistake.", .05), ("A floating car gives you only about thirty to sixty seconds.", .08)],
 [("And waiting for it to sink? That's a myth.", .05), ("Once water presses on the doors, they're almost impossible to open.", .08)],
 [("The right answer? Window, now!", .05), ("Seatbelt off. Window down. Kids out first. Then you.", .08)],
 [("Window stuck? Use a window-break tool on a side window, not the windshield. It's built not to shatter.", .05), ("Swim to shore, then call 911. Safe!", 1.6)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one in the lake.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
