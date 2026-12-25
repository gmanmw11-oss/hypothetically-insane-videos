# Same voices as Part 2, the episode that did best. Noah is ONE Andrew setting for every line, narrating or talking, all in one take.
NOAH = dict(voice="en-US-AndrewNeural", rate="+36%", pitch="+66Hz")
MOM = dict(voice="en-US-JennyNeural", rate="+44%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+17%", pitch="-4Hz")
V = dict(n=NOAH, theo=NOAH, mom=MOM, mach=MACH, dad=DAD); SAY = {}; SOFT = {}
# Part 3: the viewers voted MOM, so Noah lets go of Dad. The new vote (the plug) costs something either way.
LINES = [   # makes sense without Part 2: every rule is said right when it matters
("n","It's illegal to be the shortest. Tonight, that's my dad.",.15),None,
("dad","Let go, Noah!",.15),None,
("n","Up here, above the clouds, the shortest person gets dropped every night.",.2),None,
("n","This claw is the only way home. And it only holds one.",.25),None,
("n","You voted for me to go home to my mom. So I let go.",.45),None,
("n","The clouds closed, and he was gone.",.5),None,
("n","The claw took me home.",.35),None,
("mom","Noah! You came back!",.2),None,
("n","I told her I found Dad, up where the claw takes everybody. But he fell through the clouds.",.15),("n","And they say you never stop falling.",.45),None,
("mom","Noah, what's under the clouds?",.5),None,
("n","I looked up. I looked down.",.3),("n","We are.",.55),None,
("n","And something yellow was falling right at us.",.2),("n","Nobody was tall enough to reach him.",.2),
("n","Except my mom. But down here, it's illegal to be the tallest. So she'd been bending her knees my whole life.",.25),("n","Tonight, she stood all the way up.",.2),None,
("mom","I got you!",.35),None,
("dad","Am I late for dinner?",.6),None,
("n","For one second, I had both of them.",.4),("n","Then the light came on.",.25),None,
("mach","Tallest found.",.2),None,
("n","The claw grabbed my mom, just like it took my dad. But this time, I saw the plug.",.25),("n","If I pull it, it never takes anybody again. But everybody it already took is stuck up there forever.",.2),("n","If I leave it, it takes my mom.",.3),("n","Pull it, or leave it? You decide.",.15),("n","Comment, and follow for part four.",.55),
]
