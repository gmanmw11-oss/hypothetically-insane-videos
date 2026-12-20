RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")                                       # narrator (unchanged)
MOM_V = dict(voice="en-US-AriaNeural", rate="-10%", pitch="-6Hz", vol="-15%")  # mom voice (same as Ep 2)
FAKE_V = dict(voice="en-US-MichelleNeural", rate="-15%", pitch="-45Hz", vol="-10%") # the fake one: different voice, much deeper + slower, echo added after
MILO_V = dict(voice="en-US-AnaNeural", rate="+10%")
N = SAME
VOICE = [
 [("Mom's here... so who's at the door?", .05, N), ("Milo, let Mommy in.", .15, FAKE_V)],
 [("You voted Upstairs Mom... you were right.", .1, N), ("Kitchen Mom was the fake.", .5, N)],
 [("That yellow glint? My night-light.", .45, MOM_V)],
 [("Out the window? Look who's waiting.", .1, MOM_V), ("The attic? Something's already up there.", .1, MOM_V)],
 [("Window or attic? Comment A or B, and why.", .05, N), ("Pick wrong... and she gets in.", .4, N)],
]
