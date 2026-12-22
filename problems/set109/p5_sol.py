n = int(input())
t = list(map(int, input().split()))
t.sort()  # 처리 시간이 짧은 작업부터
now = 0
total = 0
for i in range(n):
    total += now  # 지금까지 흐른 시간만큼 기다림
    now += t[i]
print(total)
