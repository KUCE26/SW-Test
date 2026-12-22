import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n = int(input())
booking = []  # (종료 시각, 시작 시각)
for i in range(n):
    s, e = map(int, input().split())
    booking.append((e, s))
booking.sort()  # 일찍 끝나는 신청부터
count = 0
last = 0  # 마지막으로 승인한 신청의 종료 시각
for e, s in booking:
    if s >= last:
        count += 1
        last = e
print(count)
