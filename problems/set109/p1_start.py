# 정렬 기준: 돌려준 값이 작은 응시자가 앞에 와요
def cmp(student):
    num, score = student
    # ① 여기에 한 줄: (점수 높은 순, 번호 작은 순) 이 되는 정렬 기준 돌려주기


n = int(input())
s = [tuple(map(int, input().split())) for i in range(n)]  # (번호, 점수)
s.sort(key=cmp)
print(*[num for num, score in s])
