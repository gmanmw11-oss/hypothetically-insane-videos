RATE = "+12%"
PUNCH = dict(rate="+8%", pitch="+12Hz", vol="+10%")
HYPE = dict(rate="+20%", pitch="+8Hz", vol="+5%")
FAST = dict(rate="+22%", pitch="+4Hz")
DRAMA = dict(rate="+0%", pitch="-8Hz")
VOICE = [
 [("One million dollars.", .1, PUNCH), ("Sixty days, alone, in a cave.", .08, DRAMA), ("No phone. No clock. No sunlight.", .08, FAST), ("Would you do it?", .15, PUNCH)],
 [("Okay, here's the crazy part.", .05, HYPE), ("A scientist actually did this!", .1, HYPE), ("In nineteen sixty-two, Michel Siffre spent two months alone, deep inside a freezing cave.", .12)],
 [("No sun. No clocks.", .1, DRAMA), ("His body clock started drifting, and his days stretched longer than twenty-four hours.", .12)],
 [("Then his team called down.", .08, DRAMA), ("Time's up!", .1, PUNCH), ("He thought it was August twentieth.", .1), ("It was actually September fourteenth!", .1, PUNCH), ("He'd lost almost a whole month!", .15, HYPE)],
 [("So... sixty days in a cave, for a million dollars?", .08, DRAMA), ("Tag the friend who'd last!", .4, HYPE)],
]
