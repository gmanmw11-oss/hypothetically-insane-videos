TEEN = dict(voice="en-US-AndrewNeural", rate="+18%", pitch="+38Hz")   # calmer, sadder read for this story
SAD = dict(voice="en-US-AndrewNeural", rate="+11%", pitch="+30Hz")    # from the moment Grandpa forgets him
SHOUT = dict(voice="en-US-AndrewNeural", rate="+35%", pitch="+105Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-JennyNeural", rate="+50%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
DAD = dict(voice="en-US-RogerNeural", rate="-2%", pitch="-14Hz")   # Grandpa
MAYA = dict(voice="en-US-EmmaMultilingualNeural", rate="-2%", pitch="+0Hz")   # the nurse
# "One Memory": one complete story, no parts. n = Noah narrating, dad = Grandpa, maya = the nurse
LINES = [
("n","In this town, you only get to keep one memory.",.35),
("n","Everybody gets one glass jar. You pick one day, you close the lid, and it glows forever.",.25),
("n","But when you get old, every other day you ever lived goes dark.",.45),None,
("n","So people save the big stuff.",.12),
("n","My teacher kept her wedding. My neighbor kept the day he won a million dollars.",.25),
("n","My grandpa closed his jar years ago. But he'd never tell anybody what was in it.",.2),None,
("dad","You'll see it one day, Noah.",.35),None,
("n","Every day, he walked me home from school. And every day, he hummed the same silly song.",1.6),
("n","Then one day, he got lost on the way home.",.5),
("n","First, he forgot our street. Then, he forgot the song. Then, he forgot my grandma's name.",.4),
("n","And on my thirteenth birthday, I ran up to hug him. And he looked at me, and said.",.3),None,
("dad","I'm sorry, son. Do I know you?",1.1),None,
("n","I cried so hard, I couldn't breathe.",.35),
("n","Because he got to keep one memory. One. And I knew it wasn't me.",.45),
("n","So I stopped visiting. One week. Then two. Then the whole winter.",.5),None,
("n","Until one night, his nurse called.",.2),None,
("maya","He opens his jar every single night. You need to see this.",.25),None,
("n","So I ran there, in the snow. And I looked inside.",.7),
("n","It wasn't his wedding. It wasn't the day he met my grandma.",.35),
("n","It was just some random Tuesday.",.35),
("n","I was six. I fell off my bike. And he carried me home on his back, humming that silly song.",1.5),
("n","That's it. That's the whole memory.",.4),
("n","Out of his entire life, he kept me.",1.0),
("n","The nurse said, every night she points at that little boy, and asks him who it is.",.3),None,
("dad","I don't know his name. But I sure do love him.",1.2),None,
("n","So now, I walk him home, every single day.",.35),
("n","He still doesn't know my name.",.5),
("n","But yesterday, he grabbed my hand, and he started humming.",1.7),
("n","And that night, I finally closed my jar.",1.2),
]

# Noah: ONE steady voice, same pace and loudness for every line. The voice drifts up and down from line to line by itself,
# so EVEN is the small pitch setting (Hz) that brings each line back to the same note.
NOAH = "en-US-AndrewMultilingualNeural"; NOAH_RATE = "+14%"
EVEN = {0: 13, 1: 17, 2: 13, 3: -8, 4: 19, 5: 4, 7: -3, 8: 7, 9: -5, 10: 0, 12: -2, 13: 13, 14: -5, 15: 6, 17: -8, 18: 14, 19: -3, 20: -3, 21: 5, 22: 10, 23: 14, 25: 4, 26: 5, 27: 16, 28: 20}
SAY = {11:"I'm sorry, son... Do I know you?",24:"I don't know his name... But I sure do love him."}
