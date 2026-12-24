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

# Direction for Noah, line by line: (rate %, pitch Hz, loudness dB). Newer Andrew voice, pitch left almost natural.
NOAH = "en-US-AndrewMultilingualNeural"
DIR = {0:(18,10,0),1:(20,12,0),2:(15,8,-1),3:(21,12,0),4:(21,12,0),5:(17,12,-.5),7:(19,14,0),8:(12,8,-1.5),9:(12,8,-1.5),10:(19,14,0),12:(10,10,-1.5),13:(8,6,-2.5),
 14:(8,6,-2.5),15:(16,8,-1),17:(23,14,1),18:(13,8,-1),19:(7,6,-2),20:(16,12,-.5),21:(7,6,-2.5),22:(7,6,-2.5),23:(15,8,-1),25:(15,10,-.5),26:(9,6,-2),27:(16,12,-.5),28:(8,8,-1.5)}
# What is spoken when it differs from the caption: "..." is a small catch in the voice
SAY = {2:"But when you get old... every other day you ever lived, goes dark.",9:"First, he forgot our street. Then, he forgot the song. Then... he forgot my grandma's name.",
 10:"And on my thirteenth birthday, I ran up to hug him! And he looked at me... and said.",11:"I'm sorry, son... Do I know you?",12:"I cried so hard... I couldn't breathe.",
 13:"Because he got to keep one memory. One. And I knew... it wasn't me.",14:"So, I stopped visiting. One week. Then two. Then... the whole winter.",
 21:"That's it. That's... the whole memory.",22:"Out of his entire life... he kept me.",24:"I don't know his name... But I sure do love him.",26:"He still... doesn't know my name.",28:"And that night... I finally closed my jar."}
