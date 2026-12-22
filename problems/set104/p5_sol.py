from collections import deque

n = int(input())
belt = [deque(), deque()]
turn = 0  # 다음에 우선인 벨트 (0: A, 1: B)
checked = False
for i in range(n):
    line = input().split()
    cmd = line[0]
    if cmd == "S":
        pick = turn
        if not belt[pick]:
            pick = 1 - pick
        if not belt[pick]:
            continue
        print(belt[pick].popleft(), end=" ")
        turn = 1 - pick  # 실제로 검사한 벨트의 반대
        checked = True
    else:
        x = int(line[1])
        belt[ord(cmd) - ord("A")].append(x)
if not checked:
    print(-1, end="")
print()
