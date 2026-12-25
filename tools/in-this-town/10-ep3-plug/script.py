# Same voices as Part 2, the episode that did best. Noah is ONE Andrew setting for every line, narrating or talking, all in one take.
NOAH = dict(voice="en-US-AndrewNeural", rate="+36%", pitch="+66Hz")
MOM = dict(voice="en-US-JennyNeural", rate="+44%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+17%", pitch="-4Hz")
V = dict(n=NOAH, theo=NOAH, mom=MOM, mach=MACH, dad=DAD); SAY = {}; SOFT = {}
# Part 3: the viewers voted MOM, so Noah lets go of Dad. The new vote (the plug) costs something either way.
LINES = [
("n","In this town, it's illegal to be the shortest. Tonight, that's my dad.",.15),None,
("dad","Let go, Noah!",.15),None,
("n","You picked my mom. So I let go.",.45),None,
("n","The clouds closed, and he was gone.",.55),None,
("n","The claw carried me back down. All the way home.",.2),None,
("mom","Noah! You came back!",.2),None,
("n","I told her everything. I found Dad. But he fell through the clouds.",.15),("n","And they say you never stop falling.",.5),None,
("mom","Noah, what's under the clouds?",.55),None,
("n","I looked up. I looked down.",.3),("n","We are.",.6),None,
("n","And something yellow was falling right at us.",.2),("n","Nobody was tall enough to reach him.",.2),("n","Except my mom. She'd been bending her knees my whole life. So she stood all the way up.",.2),None,
("mom","I got you!",.35),None,
("dad","Am I late for dinner?",.65),None,
("n","For one second, I had both of them.",.45),("n","But down here, it's illegal to be the tallest.",.2),None,
("mach","Tallest found.",.2),None,
("n","The claw grabbed my mom. But this time, I saw the plug.",.25),("n","If I pull it, it never takes anybody again. But everybody up there is stuck forever.",.2),("n","If I leave it, it takes my mom.",.3),("n","Pull it, or leave it? You decide.",.15),("n","Comment, and follow for part four.",.55),
]
