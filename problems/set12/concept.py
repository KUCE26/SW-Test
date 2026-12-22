import sys

input = sys.stdin.readline                 # 입력이 많아도 빠르게

t = int(input())                           # 테스트의 수
for tc in range(1, t + 1):
    n = int(input())
    a = list(map(int, input().split()))    # 테스트마다 새로 만들기

    total = 0                              # 합계도 테스트마다 0부터
    for x in a:
        total += x
    print(f"#{tc} {total}")
