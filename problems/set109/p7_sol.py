import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요


def main():
    n, length = map(int, input().split())
    light = [tuple(map(int, input().split())) for i in range(n)]
    light.sort()
    covered = 0  # 0부터 여기까지 비춤
    count = 0
    i = 0
    while covered < length:
        far = covered
        # 빈틈없이 이어지는 조명 중 가장 멀리 비추는 것
        while i < n and light[i][0] <= covered:
            far = max(far, light[i][1])
            i += 1
        if far == covered:
            print(-1)
            return
        covered = far
        count += 1
    print(count)


main()
