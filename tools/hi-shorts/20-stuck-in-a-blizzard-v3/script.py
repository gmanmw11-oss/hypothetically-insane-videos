RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [
 [("Your car is stuck in a blizzard.", .05), ("Your friend says: let's walk for help!", .6)],
 [("Walk for help, stay in the car, or run the heat all night?", .05), ("Pick one. Now!", .15)],
 [("If you picked walk, big mistake.", .05), ("In a whiteout, you can get lost just steps from your car.", .08)],
 [("And running the heat all night? Snow can block your tailpipe.", .05), ("Then carbon monoxide fills the car. You can't see it, or smell it.", .1)],
 [("The right answer? Stay in the car!", .05), ("Run the engine about ten minutes every hour,", .02), ("keep the tailpipe clear, and crack a window away from the wind.", .08)],
 [("Hours go by. Keep moving your arms and legs. It keeps your blood flowing.", .05), ("And tie something bright to your antenna, so rescuers spot you. Safe!", .8)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one stuck in the snow.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
