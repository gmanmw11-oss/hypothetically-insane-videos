RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")                                       # narrator (unchanged)
MOM_V = dict(voice="en-US-AriaNeural", rate="-10%", pitch="-6Hz", vol="-15%")  # both moms: same slow whisper
N = SAME
VOICE = [
 [("There are two moms in Milo's house...", .15, N), ("and only one is real.", .35, N)],
 [("Last time, you told him to hide.", .1, N), ("So he's in the closet... holding his breath.", .35, N)],
 [("The knocking stopped.", .25, N), ("Then... footsteps.", .15, N), ("Inside the house.", .4, N)],
 [("From the kitchen...", .1, N), ("Milo... I made your favorite.", .15, MOM_V), ("Peanut butter cookies.", .45, MOM_V)],
 [("Then a second voice... from upstairs.", .15, N), ("Milo, sweetie... don't listen to her.", .45, MOM_V)],
 [("They both slipped up...", .15, N), ("but only one is fake.", .2, N), ("Did you catch them?", .45, N)],
 [("Kitchen... or upstairs?", .1, N), ("Comment A or B.", .1, N), ("Hit follow to find out.", .4, N)],
]
