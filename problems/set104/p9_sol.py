from collections import deque


def main():
    n, d = map(int, input().split())
    h = list(map(int, input().split()))
    mx = deque()  # 번호 저장: 맨 앞이 구간의 최댓값 / 최솟값
    mn = deque()
    left = 0
    best = 0
    start = 0
    for r in range(n):
        if h[r] == 0:  # 측정 실패 지점 다음부터 새로 시작
            mx.clear()
            mn.clear()
            left = r + 1
            continue
        while mx and h[mx[-1]] <= h[r]:
            mx.pop()
        while mn and h[mn[-1]] >= h[r]:
            mn.pop()
        mx.append(r)
        mn.append(r)
        while h[mx[0]] - h[mn[0]] > d:
            left += 1
            if mx[0] < left:
                mx.popleft()
            if mn[0] < left:
                mn.popleft()
        if r - left + 1 > best:  # 더 길 때만 바꾸면 앞의 것이 남아요
            best = r - left + 1
            start = left + 1
    print(best, start)


main()
