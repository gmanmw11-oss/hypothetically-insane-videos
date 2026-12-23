TEEN = dict(voice="en-US-AndrewNeural", rate="+44%", pitch="+66Hz")   # livelier stock voice at teen pitch
SHOUT = dict(voice="en-US-AndrewNeural", rate="+35%", pitch="+105Hz")  # lines Noah says out loud in the scene
MOM = dict(voice="en-US-JennyNeural", rate="+50%", pitch="+22Hz")
MACH = dict(voice="en-US-ChristopherNeural", rate="+5%", pitch="-22Hz")
MAYOR = dict(voice="en-US-GuyNeural", rate="+25%", pitch="+6Hz")
DAD = dict(voice="en-US-BrianNeural", rate="+17%", pitch="-4Hz")
MAYA = dict(voice="en-US-EmmaNeural", rate="+30%", pitch="+14Hz")
# New story: "Don't Look Back". n = Eli narrating, theo = Eli talking in the scene, maya = his forgotten sister
LINES = [
("n","In this town, it's illegal to look behind you.",.15),("n","Look back once, and you disappear.",.2),("n","And everybody forgets you. Even your own mom.",.3),None,
("n","My teacher hasn't seen our class in nine years.",.25),("n","Even mirrors are illegal. Nobody says why.",.3),None,
("n","But every night, my mom sets three plates. There's only two of us.",.25),None,
("theo","Mom? Who's that for?",.15),None,
("mom","You know what? I have no idea!",.45),None,
("n","And everywhere I go, I hear footsteps behind me.",.12),("n","When I stop, they stop.",.45),None,
("n","Then I found an old metal spoon.",.3),("n","And somebody was standing right behind me.",.5),None,
("maya","Eli? You can see me?",.8),None,
("theo","Who are you?",.3),None,
("maya","I'm Maya. I'm your sister.",.6),None,
("n","Three plates.",.9),None,
("maya","You fell off your bike, and I looked back.",.45),None,
("n","So I took the spoon outside.",.25),("n","And everybody had somebody behind them.",.5),None,
("n","Everyone we ever forgot. Still walking us home.",.6),None,
("maya","If you turn around and say my name, we trade places.",.5),None,
("n","Mom would get her back. But she'd forget me.",.4),None,
("maya","Now you've seen me. I only have until morning.",.5),None,
("n","So, would you turn around?",.3),("n","Comment, and follow for part two. Because...",.03),
]
