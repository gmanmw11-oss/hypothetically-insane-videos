RATE = "+12%"
PUNCH = dict(rate="+8%", pitch="+12Hz", vol="+10%")
HYPE = dict(rate="+20%", pitch="+8Hz", vol="+5%")
DRAMA = dict(rate="+2%", pitch="-8Hz")
VOICE = [
 [("If the ocean ever starts pulling you away from the beach,", .02, DRAMA), ("do not swim back to shore.", .1, PUNCH), ("This could save your life.", .12, HYPE)],
 [("That pull is called a rip current.", .05), ("A narrow river of water, rushing straight out to sea.", .1, DRAMA)],
 [("Some move up to eight feet per second.", .08, PUNCH), ("That's faster than an Olympic swimmer!", .12, HYPE)],
 [("So when people panic and swim straight back, they get exhausted, fast.", .08), ("Rip currents cause over eighty percent of rescues by surf beach lifeguards.", .12, DRAMA)],
 [("Here's the trick.", .08, HYPE), ("Swim sideways, parallel to the shore.", .1, PUNCH), ("Rip currents are narrow, so you slip right out the side.", .08), ("Too tired? Float, stay calm, and wave for help.", .12)],
 [("And you can spot one before you even get in.", .05, HYPE), ("Look for a gap where waves aren't breaking, and darker water moving out.", .12)],
 [("Pop quiz!", .08, PUNCH), ("You're being pulled out. Do you swim to shore, swim sideways, or dive under?", .05), ("Comment your answer, and tag a friend who goes to the beach!", .4, HYPE)],
]
# one consistent voice for the whole video: the higher-pitched delivery
SAME = dict(rate="+12%", pitch="+12Hz")
VOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]
