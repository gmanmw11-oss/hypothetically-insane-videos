RATE = "+12%"
PUNCH = dict(rate="+8%", pitch="+12Hz", vol="+10%")
HYPE = dict(rate="+20%", pitch="+8Hz", vol="+5%")
DRAMA = dict(rate="+2%", pitch="-8Hz")
VOICE = [
 [("If an earthquake hits while you're at school,", .02, DRAMA), ("never run outside.", .1, PUNCH), ("Here's what to do instead.", .12, HYPE)],
 [("The ground starts shaking.", .08, DRAMA), ("Everyone's first instinct?", .05), ("Run for the door!", .08, HYPE), ("But most earthquake injuries come from falling and flying objects, and moving while it shakes makes it worse.", .12)],
 [("And outside isn't safer.", .08, PUNCH), ("Right next to the building, glass and bricks can come crashing down.", .12)],
 [("So where do you go?", .08, DRAMA), ("A lot of you are thinking, the doorway.", .15)],
 [("Wrong!", .08, PUNCH), ("In modern buildings, doorways aren't any stronger.", .05), ("And the door can swing and slam right into you.", .12)],
 [("Here's the real move.", .08, HYPE), ("Drop to your hands and knees.", .1, PUNCH), ("Cover your head and neck under a sturdy desk.", .1, PUNCH), ("And hold on, until the shaking stops.", .12, PUNCH)],
 [("The shaking usually stops within a minute.", .08), ("Then follow your teacher out, carefully, because aftershocks can hit next.", .12)],
 [("So be honest.", .05, DRAMA), ("Would you have run, picked the doorway, or dropped under the desk?", .05), ("Comment below!", .4, HYPE)],
]
