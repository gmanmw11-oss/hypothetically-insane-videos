RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")                                       # narrator (unchanged)
MOM_V = dict(voice="en-US-AriaNeural", rate="-10%", pitch="-6Hz", vol="-15%")  # mom voice (same as Ep 2)
FAKE_V = dict(voice="en-US-MichelleNeural", rate="-35%", pitch="-45Hz", vol="-10%") # the fake one: different voice, much deeper + slower, echo added after
MILO_V = dict(voice="en-US-AnaNeural", rate="+10%")
N = SAME
VOICE = [
 [("The fake? Kitchen Mom.", .1, N), ("You picked Upstairs Mom...", .05, N), ("and you were right.", .25, N)],
 [("So Milo ran.", .1, N), ("Mom?!", .1, MILO_V), ("In here. Lock the door.", .1, MOM_V)],
 [("It didn't know about your allergy.", .05, MOM_V), ("I do.", .15, MOM_V), ("And that yellow glint? Just my night-light.", .2, MOM_V)],
 [("Then... scratching.", .15, N), ("Milo... let Mommy in.", .35, FAKE_V)],
 [("We could jump out the window... but it's a long way down.", .1, MOM_V), ("Or hide in the attic... but something's already up there.", .3, MOM_V)],
 [("Window or attic? Comment A or B, and why.", .05, N), ("Pick wrong... and she gets in.", .4, N)],
]
