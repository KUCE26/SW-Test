import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n, q = map(int, input().split())
values = list(map(int, input().split()))
total = [0] * (n + 1)  # total[i] = 1번부터 i번까지의 합
for i in range(1, n + 1):
    total[i] = total[i - 1] + values[i - 1]
answers = []  # 출력이 많아 모아서 한 번에
for i in range(q):
    left, right = map(int, input().split())
    answers.append(total[right] - total[left - 1])  # 앞부분 빼기
print("\n".join(map(str, answers)))
