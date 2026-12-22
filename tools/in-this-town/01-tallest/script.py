RATE = "+12%"
N = dict(rate="+12%", pitch="+12Hz")                                  # channel narrator (unchanged)
THEO = dict(voice="en-US-AnaNeural", rate="+10%")
MOM = dict(voice="en-US-AriaNeural", rate="-6%", pitch="-4Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="-15%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+14%", pitch="+6Hz")
VOICE = [
 [("In this town, it's illegal to be the tallest person.", .12, N), ("Every night at eight, the tallest one gets taken.", .3, N)],
 [("First, a siren.", .55, N), ("Then a light scans every single person on Main Street.", .15, N), ("Tallest found.", .15, MACH),
  ("And a claw comes down from the sky.", .15, N), ("Nobody has ever come back.", .4, N)],
 [("So everybody cheats.", .1, N), ("They shave their heads flat.", .1, N), ("They walk around on their knees.", .1, N), ("The basketball team? They just lie down.", .4, N)],
 [("But Theo never worried. He was the shortest kid in town.", .15, N), ("Until the morning he turned twelve.", .35, N), ("Mom? Why is my bed so small?", .3, THEO)],
 [("He grew two feet in one night.", .15, N), ("So his mom dug him a hole, right in the middle of Main Street.", .15, N), ("Stay low, baby. And whatever you do, don't stand up.", .4, MOM)],
 [("Eight o'clock. The light passed right over him.", .3, N), ("Then Theo sneezed.", .15, N), ("Achoo!", .25, THEO), ("Tallest found.", .2, MACH)],
 [("But as the claw came down, Theo noticed something.", .12, N), ("The mayor never gets scanned. And his robe always touches the ground.", .15, N), ("So Theo grabbed it, and pulled.", .55, N),
  ("The mayor was on his knees.", .9, N), ("Tallest found.", .1, MACH), ("Wait! No! I made that rule!", .5, MAYOR)],
 [("The whole town cheered. For the first time ever, everybody stood up straight.", .2, N), ("Everybody, except his mom.", .5, N)],
 [("Because the next night, the siren went off again.", .4, N), ("The light went right past Theo, and stopped on her.", .35, N), ("She'd been bending her knees his whole life.", .8, N), ("Run, Theo.", .35, MOM)],
 [("Would you run, or save her?", .15, N), ("Comment your answer, and follow for part two.", .5, N)],
]
