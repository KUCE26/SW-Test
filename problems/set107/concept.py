n = 0
path = [0] * 20
used = [False] * 20


def solve(depth):
    # 가지치기: 가망이 없으면 여기서 return
    if depth == n:
        # 하나 완성: 세거나, 최솟값을 고치거나, 출력
        return
    for i in range(n):
        if used[i]:              # 쓸 수 없는 선택은 건너뜀
            continue
        used[i] = True           # 고르고
        path[depth] = i
        solve(depth + 1)         # 들어가고
        used[i] = False          # 되돌리기
