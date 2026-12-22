from functools import cmp_to_key


# a를 b보다 앞에 둘 때가 더 크면 음수 (a 가 앞으로 와요)
def cmp(a, b):
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    return 0


n = int(input())
num = input().split()
num.sort(key=cmp_to_key(cmp))  # 두 수를 비교하는 함수로 정렬
if num[0] == "0":  # 맨 앞이 0이면 전부 0
    print(0)
else:
    print("".join(num))
