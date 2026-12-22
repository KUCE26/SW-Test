n = int(input())
v = []
for i in range(n):
    name, score = input().split()
    v.append((-int(score), name))  # 점수에 -를 붙이면 높은 점수가 앞으로
v.sort()
for score, name in v:
    print(name, -score)
