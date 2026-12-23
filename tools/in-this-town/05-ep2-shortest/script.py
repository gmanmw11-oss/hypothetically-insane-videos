TEEN = dict(voice="en-US-AndrewNeural", rate="+36%", pitch="+66Hz")   # livelier stock voice at teen pitch
SHOUT = dict(voice="en-US-AndrewNeural", rate="+28%", pitch="+105Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-JennyNeural", rate="+44%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+17%", pitch="-4Hz")
# Part 2: Noah saves Mom by out-climbing the rule, and finds the town above the clouds. n = Noah narrating, theo = Noah talking in the scene
LINES = [
("n","The claw was coming for my mom.",.1),("n","Just like it took my dad.",.2),None,
("mom","Run, Noah!",.12),None,
("n","But I didn't run. The claw only takes the tallest.",.12),("n","So I climbed the town sign, and stood right on top.",.25),None,
("mach","New tallest found.",.25),None,
("n","It let go of my mom, and grabbed me.",.15),None,
("mom","Noah! No!",.12),None,
("n","Up past the rooftops. Up past the clouds.",.15),("n","I thought it was over. Then it set me down, really gently.",.3),None,
("n","There was a whole other town up here.",.15),("n","With everybody the claw ever took. Even the mayor!",.2),None,
("n","But something was weird. They were all on stilts.",.12),("n","This lady had on six hats.",.12),("n","And this guy made his hair even taller.",.25),None,
("n","Then I saw their sign.",.2),("n","Up here, it's illegal to be the shortest.",.2),("n","Every night, the ground opens up, and the shortest one falls.",.25),None,
("n","And everybody was looking down at me.",.3),None,
("mach","Shortest found.",.25),None,
("n","The clouds opened right under my feet.",.12),("n","Then somebody grabbed my hand.",.3),None,
("n","He had my hair. He had my hoodie.",.3),None,
("dad","Hey, kiddo. You got tall.",.25),None,
("theo","Dad?",.3),None,
("n","He put me on his shoulders, so I wasn't the shortest anymore.",.2),("n","But the claw was going back down, and it only holds one.",.25),None,
("dad","Go home to your mom.",.2),None,
("n","But if I leave, he's the shortest.",.3),None,
("n","Would you go home to Mom, or stay with Dad?",.15),("n","Comment mom or dad, and follow for part three.",.4),
]
