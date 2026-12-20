RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")                                  # narrator (unchanged)
MILO_V = dict(voice="en-US-AnaNeural", rate="+10%", pitch="+0Hz")          # kid voice
MOM_V = dict(voice="en-US-AriaNeural", rate="-10%", pitch="-6Hz", vol="-15%")  # slow creepy whisper
TV_V = dict(voice="en-US-GuyNeural", rate="-12%", pitch="-14Hz")          # deep broadcast voice
N = SAME
VOICE = [
 [("Milo woke up this morning, and everyone in his town was gone.", .4, N)],
 [("Mom? Dad?", .25, MILO_V), ("His mom's coffee was still warm.", .35, N)],
 [("Outside, cars were left running. Doors wide open.", .3, N)],
 [("And every clock in town had stopped at...", .35, N), ("three. Thirty. Three.", .5, N)],
 [("Then the TV flickered...", .25, N), ("and a message appeared.", .3, N), ("Don't let them in.", .5, TV_V)],
 [("Then someone knocked on the door.", .45, N), ("Milo looked through the peephole.", .15, N), ("It was his mom.", .5, N), ("But she wasn't...", .3, N), ("blinking.", .9, N)],
 [("Milo... the TV is lying.", .3, MOM_V), ("Let me in... before they get here.", .45, MOM_V), ("Then, behind him...", .3, N), ("the back door creaked open.", 1.3, N)],
 [("Should Milo let her in...", .2, N), ("or hide?", .3, N), ("Comment A or B.", .15, N), ("Whichever answer gets the most votes...", .2, N), ("is what Milo does next.", .35, N), ("Hit follow to find out what happens.", .3, N)],
]
