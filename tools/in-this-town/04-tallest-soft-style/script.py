TEEN = dict(voice="en-US-AndrewNeural", rate="+44%", pitch="+66Hz")   # livelier stock voice at teen pitch
SHOUT = dict(voice="en-US-AndrewNeural", rate="+35%", pitch="+105Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-EmmaMultilingualNeural", rate="+10%", pitch="-4Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
# (who, text, pause); scenes separated by None. n = Noah narrating, theo = Noah talking in the scene
LINES = [("n","In this town, it's illegal to be the tallest person.",.08),("n","Every night at eight, the tallest one gets taken.",.25),None,
("n","First, a siren.",.5),("n","Then a light scans every single person on Main Street.",.1),("mach","Tallest found.",.12),("n","And a claw comes down from the sky.",.15),("n","Nobody has ever come back.",.35),None,
("n","So everybody cheats.",.08),("n","They shave their heads flat.",.08),("n","They walk around on their knees.",.08),("n","The basketball team? Yeah, they just lie down.",.35),None,
("n","But me? I never worried. I was the shortest kid in town.",.12),("n","Until the morning I turned thirteen.",.3),("theo","Mom? Why is my bed so small?",.25),None,
("n","I grew two feet in one night.",.12),("n","So my mom dug me a hole, right in the middle of Main Street.",.12),("mom","Stay low, baby. And whatever you do, don't stand up.",.3),None,
("n","Eight o'clock. The light passed right over me.",.3),("n","Then I had to sneeze.",.15),("theo","Achoo!",.25),("mach","Tallest found.",.15),None,
("n","But as the claw came down, I noticed something.",.1),("n","The mayor never gets scanned. And his robe always touches the ground.",.12),("n","So I grabbed it, and pulled.",.55),("n","The mayor was on his knees.",.85),("mach","Tallest found.",.1),("mayor","Wait! No! I made that rule!",.45),None,
("n","The whole town cheered. For the first time ever, everybody stood up straight.",.15),("n","Everybody, except my mom.",.5),None,
("n","Because the next night, the siren went off again.",.35),("n","The light went right past me, and stopped on her.",.3),("n","She'd been bending her knees my whole life.",.8),("mom","Run, Noah.",.35),None,
("n","Would you run, or save her?",.12),("n","Comment your answer, and follow for part two.",.5)]
