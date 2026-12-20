import sys; sys.argv = ['x']
src = open('render.py').read().replace('if __name__ == "__main__":', 'if False:')
exec(src)
bad = 0
for i, sc in enumerate(SCENES):
    for it in sc['items']:
        for key in ('at', 'until', 'end', 'move_at', 'shrink_at'):
            if isinstance(it.get(key), str):
                try: A(i, it[key])
                except Exception as e: bad += 1; print("BAD", i, it['k'], it.get('ch', it.get('text')), key, it[key], repr(e))
        for ja in it.get('jump_at', []):
            try: A(i, ja)
            except Exception as e: bad += 1; print("BAD", i, it['k'], 'jump_at', ja, repr(e))
    for s_ in sc.get('sfx', []):
        try: A(i, s_[1])
        except Exception as e: bad += 1; print("BAD sfx", i, s_, repr(e))
print("anchors ok" if not bad else f"{bad} bad anchors")
