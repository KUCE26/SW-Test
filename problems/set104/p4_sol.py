n = int(input())
text = []
history = []  # (명령, 글자)
for i in range(n):
    line = input().split()
    cmd = line[0]
    if cmd == "W":
        c = line[1]
        text.append(c)
        history.append(("W", c))
    elif cmd == "D":
        if not text:  # 바뀐 것이 없으면 기록하지 않아요
            continue
        history.append(("D", text[-1]))
        text.pop()
    else:
        if not history:
            continue
        kind, c = history.pop()
        if kind == "W":
            text.pop()
        else:
            text.append(c)
if not text:
    print("EMPTY")
else:
    print("".join(text))
