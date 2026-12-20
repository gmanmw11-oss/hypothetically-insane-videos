RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [
 [("Milo woke up this morning,", .05), ("and everyone in his town was gone.", .3)],
 [("His mom's coffee was still warm.", .1), ("The TV was on, but the house was silent.", .25)],
 [("Outside, cars were left running in the road, doors wide open.", .25)],
 [("And every clock in town had stopped at the same time.", .4), ("Three. Thirty. Three.", .35)],
 [("Then the TV flickered, and a message appeared.", .25), ("Don't let them in.", .5)],
 [("Then someone knocked on the door.", .4), ("Milo looked through the peephole.", .1), ("It was his mom.", .5), ("But she wasn't blinking.", 1.0)],
 [("Milo, the TV is lying,", .1), ("she whispered.", .15), ("Let me in, before they get here.", .45), ("Then, behind him, the back door creaked open.", 1.5)],
 [("Should Milo let her in, or hide?", .1), ("Comment A or B. Most liked decides episode two.", .05), ("Follow to find out what happens to Milo.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
