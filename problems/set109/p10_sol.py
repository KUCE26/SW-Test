# 정렬 기준: 돌려준 값이 작은 부품이 앞에 와요
def cmp(part):
    a, b, q = part
    if a < b:
        return (-q, 0, a)  # 긴급 먼저, 0: 절삭이 짧은 모둠 (앞)은 절삭이 짧은 순
    return (-q, 1, -b)     # 뒤 모둠은 도장이 긴 순


n = int(input())
part = [tuple(map(int, input().split())) for i in range(n)]
part.sort(key=cmp)
cut = 0    # 절삭이 끝난 시각
paint = 0  # 도장이 끝난 시각
for a, b, q in part:
    cut += a
    paint = max(paint, cut) + b
print(paint)
