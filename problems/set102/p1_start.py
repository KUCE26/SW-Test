n, s = map(int, input().split())
a = list(map(int, input().split()))
count = 0
for i in range(n):
    # ① 여기에 한 줄: j 를 도는 for 문을 : 까지 쓰세요
        if a[i] + a[j] == s:  # 쌍 하나당 한 번
            count += 1
print(count)
