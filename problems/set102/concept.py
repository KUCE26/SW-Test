from itertools import permutations

# 두 개 고르기
for i in range(n):
    for j in range(i + 1, n):
        pass  # a[i], a[j]

# 모든 부분집합 (n 은 20 이하)
for mask in range(1 << n):
    for i in range(n):
        if mask & (1 << i):
            pass  # i 번을 골랐어요

# 모든 순서 (itertools, 처음에 오름차순이면 사전 순으로 나와요)
for p in permutations([0, 1, 2, 3]):
    pass  # p 순서대로 계산
