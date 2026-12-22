from bisect import bisect_left, bisect_right

n, q = map(int, input().split())
value = list(map(int, input().split()))
value.sort()  # 이분 탐색 전에 정렬
answers = []  # 출력이 많아 모아서 한 번에
for x in map(int, input().split()):
    first = bisect_left(value, x)
    last = bisect_right(value, x)
    count = last - first  # x 와 같은 값의 개수
    if count == 0:
        answers.append("0 -1")
    else:
        answers.append(f"{count} {first + 1}")
print("\n".join(answers))
