TEEN = dict(voice="en-US-AndrewNeural", rate="+36%", pitch="+66Hz")   # livelier stock voice at teen pitch
SHOUT = dict(voice="en-US-AndrewNeural", rate="+28%", pitch="+105Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-JennyNeural", rate="+44%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+17%", pitch="-4Hz")
# Part 2: Noah saves Mom by out-climbing the rule, and finds the town above the clouds. n = Noah narrating, theo = Noah talking in the scene
LINES = [
("n","The claw takes the tallest. Tonight, it's my mom.",.15),None,
("mom","Run, Noah!",.12),None,
("n","Nope. I climbed the town sign, and stood right on top.",.25),None,
("mach","New tallest found.",.25),None,
("n","It let go of my mom, and grabbed me.",.15),None,
("mom","Noah! No!",.12),None,
("n","Up past the rooftops. Up past the clouds.",.15),("n","This claw took my dad, too. He never came back.",.2),("n","But it set me down, really gently.",.2),None,
("n","There was a whole other town up here.",.15),("n","With everybody the claw ever took. Even the mayor!",.2),None,
("n","But they were all acting weird. Stilts. Six hats. Giant hair.",.2),None,
("n","Because up here, it's illegal to be the shortest.",.2),("n","Every night, the shortest one falls through the clouds, and never stops falling.",.25),None,
("n","And everybody was looking down at me.",.3),None,
("mach","Shortest found.",.25),None,
("n","The clouds opened right under my feet.",.12),("n","Then somebody grabbed my hand.",.3),None,
("n","He had my hair. He had my hoodie.",.3),None,
("dad","Hey, kiddo. You got tall.",.2),None,
("theo","Dad?",.25),None,
("n","He lost his stilts catching me.",.15),("n","And with me on his shoulders, we were tall enough.",.2),("n","But the claw goes back down once, and only holds one.",.2),None,
("dad","Go home to your mom.",.15),None,
("n","But without me, he's the shortest.",.15),("n","And if I stay, Mom thinks we're both gone forever.",.25),None,
("n","So who would you pick? Mom, or Dad?",.15),("n","Comment, and follow for part three.",.3),
]
