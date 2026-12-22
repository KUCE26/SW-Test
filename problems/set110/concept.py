from bisect import bisect_left

# 1) 답을 이분 탐색: ok(x) 가 참, 참, 참, 거짓, 거짓 꼴일 때 마지막 참 찾기
low = 0
high = 1000000000
answer = -1
while low <= high:
    mid = (low + high) // 2
    if ok(mid):
        answer = mid       # 일단 기억하고 더 큰 쪽 보기
        low = mid + 1
    else:
        high = mid - 1
# 2) 투 포인터: 오른쪽 끝을 늘리고, 조건이 깨지면 왼쪽 끝 당기기
left = 0
for right in range(n):
    # a[right] 를 구간에 넣기
    while False:  # 조건이 깨짐
        # a[left] 를 빼고
        left += 1
    # 지금 구간 [left, right] 로 답 갱신
# 3) x 이상인 첫 자리
index = bisect_left(a, x)
