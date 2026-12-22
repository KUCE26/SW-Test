# 정렬 기준: 돌려준 값이 작은 것이 앞에 와요
def cmp(x):
    s, e = x
    return (e, s)    # 첫째 기준, 같으면 둘째 기준


n = int(input())
item = [tuple(map(int, input().split())) for i in range(n)]  # (s, e)
item.sort(key=cmp)
count = 0
last = 0
for s, e in item:
    if s >= last:    # 고를 수 있으면 바로 고름
        count += 1
        last = e
print(count)
