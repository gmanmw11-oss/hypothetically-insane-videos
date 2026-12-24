TEEN = dict(voice="en-US-AndrewNeural", rate="+2%", pitch="+95Hz")   # livelier stock voice at teen pitch
SHOUT = dict(voice="en-US-AndrewNeural", rate="+0%", pitch="+120Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-JennyNeural", rate="+22%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+4%", pitch="-4Hz")
MAYA = dict(voice="en-US-EmmaNeural", rate="-6%", pitch="+14Hz")
# New story: "The Last Unicorn Box". n = Leo narrating, theo = Leo talking in the scene, dad = the mailman
LINES = [
("n","In this town, everybody has a unicorn.",.2),("n","Everybody. Except me.",.3),None,
("n","Every kid gets one when they turn seven. It comes in a big pink box.",.2),("n","I turned seven four years ago.",.3),None,
("n","Kids ride them to school. I ride the bus. Alone.",.2),None,
("n","My teacher has one. My grandma has one. Even my dog has one!",.2),None,
("n","So every day, I wait for the mailman.",.2),None,
("theo","Is it here?!",.2),None,
("dad","Sorry, kid. Just bills.",.2),None,
("n","One time, I even made my own.",.2),("n","The horn fell off.",.2),None,
("mom","Maybe yours is just running late!",.2),None,
("n","Four years late.",.3),None,
("n","Then last night, at midnight, the doorbell rang.",.3),None,
("n","And there was a box on my porch, with my name on it.",.2),None,
("n","But it wasn't pink.",.3),("n","It was black. With chains.",.3),None,
("n","The note said, sorry for the wait. This one kept escaping.",.3),None,
("n","And then, it knocked.",.6),None,
("n","So, what's inside? Comment your guess, and follow for part two, when I open it.",.3),
]
