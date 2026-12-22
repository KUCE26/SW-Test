from itertools import permutations

n = int(input())
first = list(map(int, input().split()))
t = [list(map(int, input().split())) for i in range(n)]

best = 1000000
answer = []
for order in permutations(range(n)):  # 오름차순에서 시작
    total = first[order[0]]
    for i in range(n - 1):
        total += t[order[i]][order[i + 1]]
    if total < best:  # 사전순으로 보므로 처음 것이 남아요
        best = total
        answer = order

print(best)
print(*[x + 1 for x in answer])
