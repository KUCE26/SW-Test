from collections import deque

n = int(input())
q = [deque() for i in range(6)]  # 우선순위별 대기열
done = False
for i in range(n):
    line = input().split()
    cmd = line[0]
    if cmd == "C":
        x = int(line[1])
        p = int(line[2])
        q[p].append(x)
    elif cmd == "G":
        p = int(line[1])
        if p == 5:
            continue
        while q[p]:  # 앞에서부터 옮겨야 순서가 유지돼요
            q[p + 1].append(q[p].popleft())
    else:
        for p in range(5, 0, -1):
            if not q[p]:
                continue
            print(q[p].popleft(), end=" ")
            done = True
            break  # 하나만 처리해요
if not done:
    print(-1, end="")
print()
