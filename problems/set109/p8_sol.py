a, b, limit = map(int, input().split())
boxA = list(map(int, input().split()))
boxB = list(map(int, input().split()))
boxA.sort()
boxB.sort()
pairs = 0
i = 0      # 1번 창고의 가장 가벼운 상자부터
j = b - 1  # 2번 창고의 가장 무거운 상자부터
while i < a and j >= 0:
    if boxA[i] + boxB[j] <= limit:
        pairs += 1
        i += 1
        j -= 1
    else:
        j -= 1  # 짝이 없는 2번 창고 상자는 혼자
print(a + b - pairs)  # 짝 하나마다 한 번 덜 올라가요
