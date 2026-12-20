import os, random, json
VIDS = {
 3: [("🍓","🍒","Find the cherries."),("🐭","🐹","Find the hamster."),("😃","😄","Find the face with happy closed eyes."),("😟","🙁","Find the face with no eyebrows.")],
 4: [("🍊","🍋","Find the lemon."),("🐯","🦁","Find the lion."),("😆","😝","Find the face sticking its tongue out."),("😗","😙","Find the kissing face with smiling eyes.")],
 5: [("🍪","🍩","Find the donut."),("🐮","🐷","Find the pig."),("😛","😜","Find the winking face."),("😀","😃","Find the face with bigger eyes.")],
 6: [("🌲","🌳","Find the round tree."),("🐸","🐢","Find the turtle."),("😠","😡","Find the red angry face."),("😒","😏","Find the smirking face.")],
 7: [("🌸","🌺","Find the red flower."),("🐟","🐠","Find the striped fish."),("😁","😆","Find the face with squeezed shut eyes."),("😶","😐","Find the face with a mouth.")],
 8: [("🍇","🫐","Find the blueberries."),("🐱","🦊","Find the fox."),("🙂","😊","Find the blushing face."),("😨","😰","Find the face with a sweat drop.")],
 9: [("📘","📗","Find the green book."),("🐻","🐨","Find the koala."),("🤭","🤫","Find the face saying shh."),("😬","😁","Find the face with happy eyes.")],
 10: [("⭐","🌟","Find the glowing star."),("🙊","🙉","Find the monkey covering its ears."),("😤","😠","Find the angry face with no steam."),("🌑","🌚","Find the moon with a face.")],
 11: [("🔴","🟠","Find the orange circle."),("🐶","🐺","Find the wolf."),("🤓","😎","Find the face with sunglasses."),("😪","😴","Find the sleeping face.")],
}
PAL = {3:("#0f2a4a","#1d4e89"),4:("#3a1a6e","#6a2c91"),5:("#0d3b2e","#1f6f50"),6:("#4a1d0f","#8a3b12"),7:("#1b1040","#3a1a6e"),
       8:("#103040","#1f6080"),9:("#3d0f3a","#7a1f6e"),10:("#14143a","#2c2c7a"),11:("#2a1f0a","#6b4a12")}
GRIDS = [(7, 8), (8, 9), (8, 10), (9, 11)]
SLUG = {3:"cherries",4:"lemon",5:"donut",6:"tree",7:"flower",8:"blueberries",9:"book",10:"star",11:"circle"}
answers = {}
for n, levels in VIDS.items():
    rnd = random.Random(100 + n)
    L = []; ans = []
    for j, (b, o, ph) in enumerate(levels):
        cols, rows = GRIDS[j]
        while True:
            pos = (rnd.randrange(1, rows - 1) if j < 2 else rnd.randrange(0, rows), rnd.randrange(0, cols))
            if pos != (6, 1): break
        L.append((b, o, ph, pos)); ans.append(f"{'ABCDEFGHIJK'[pos[1]]}{pos[0] + 1}")
    answers[n] = ans
    d = f"{n:02d}-find-the-odd-emoji-{n}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/script.py", "w").write(f'''RATE = "+12%"
SAME = dict(rate="+12%", pitch="+12Hz")
N = SAME
VOICE = [
 [("Each level gets harder.", .05, N), ("Bet you can't find all four.", .1, N), ("Level one. {levels[0][2]}", 6.7, N)],
 [("Level two. {levels[1][2]}", 6.7, N)],
 [("Level three. {levels[2][2]}", 6.7, N)],
 [("Final level. {levels[3][2]}", 6.7, N)],
 [("Comment where the final one was.", .1, N), ("Bonus if you got all four.", .1, N), ("Follow for more puzzles.", .8, N)],
]
''')
    open(f"{d}/spec.py", "w").write(f'''exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 3; MUSIC_ROOT = {58 + n % 5}; MUSIC_BPM = {112 + (n * 3) % 14}; MOOD = "happy"
exec(open("/home/user/hi-shorts/emoji/findkit.py").read())
BGR = {PAL[n]!r}
BG_FINAL = ("#2a0a2e", "#5a1040")
LEVELS = {L!r}
SCENES = build_scenes()
''')
json.dump(answers, open("answers.json", "w"), ensure_ascii=False, indent=0)
print(answers)
