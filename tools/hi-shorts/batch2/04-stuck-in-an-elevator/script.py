RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [

 [("The elevator jolts, and stops between floors.", .05), ("Your friend says: let's pry the doors open!", .3)],
 [("Pry the doors, climb out the top, or press the alarm button?", .05), ("Pick one. Now!", .05)],
 [("Prying the doors? Big mistake.", .05), ("If the elevator suddenly moves, you could fall into the shaft.", .08)],
 [("Climbing out the top? That's movie stuff.", .05), ("The roof hatch usually only opens from outside, and the shaft is full of moving parts.", .08)],
 [("The right answer? Press the alarm, and wait.", .05), ("The alarm or phone connects you to help. Stay calm, and stay put.", .08)],
 [("And you won't run out of air. Elevators aren't airtight.", .05), ("Most elevators hang on several steel cables, and each one can hold the car on its own.", .05), ("Then help arrives, and the doors open. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one stuck in the elevator.", .3)],
]
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
