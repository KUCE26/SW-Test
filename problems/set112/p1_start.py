import heapq
import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

q = int(input())
pq = []  # heapq 로 다루면 작은 값부터 나오는 우선순위 큐가 돼요
answers = []  # 출력이 많아 모아서 한 번에
for i in range(q):
    command = list(map(int, input().split()))
    if command[0] == 1:
        value = command[1]
        # ① 여기에 한 줄: 작은 값부터 나오도록 heapq 로 pq 에 value 를 넣으세요
    elif len(pq) == 0:
        answers.append(-1)
    else:
        answers.append(heapq.heappop(pq))
print("\n".join(map(str, answers)))
