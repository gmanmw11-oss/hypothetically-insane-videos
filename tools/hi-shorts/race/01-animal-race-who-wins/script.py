RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
RACE_SECS = 18.73 + 1.1   # silent race: "Go!" then nothing until the finish
VOICE = [
 [("Pick one, quick!", .35, SAME)],
 [("Go!", RACE_SECS, SAME)],
 [("Octopus wins by a tentacle!", .05, SAME), ("Did yours get robbed? Follow for the rematch!", .3, SAME)],
]
