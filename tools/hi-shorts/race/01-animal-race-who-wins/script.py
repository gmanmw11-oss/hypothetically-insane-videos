RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
# race-scene line starts are aligned to sim events by fit_pauses.py (EV = race seconds)
EV = [0.0, 0.9, 3.2, 6.8, 9.9, 11.0, 12.9, 14.0]
PAUSES = [0.48, 1.32, 1.86, 2.05, 0.34, 0.74, 0.43, 1.0]
_race = ["Go!", "Penguin jumps ahead!", "Elephant is in last place!", "Crow takes the lead!", "Neck and neck!", "Penguin's back in front!", "Crow again!", "Photo finish!"]
VOICE = [
 [("Pick one, quick!", .35, SAME)],
 [(txt, PAUSES[k], SAME) for k, txt in enumerate(_race)],
 [("Crow wins by a beak!", .05, SAME), ("Did yours get robbed? Follow for the rematch!", .3, SAME)],
]
