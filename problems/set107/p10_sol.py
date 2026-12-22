from functools import lru_cache

h, w, k = map(int, input().split())
board = [list(map(int, input().split())) for i in range(h)]  # 1이면 기둥

# 판을 정수 하나로 나타내요. (r, c) 칸이 차 있으면 r * w + c 번째 비트가 1
start = 0
for i in range(h):
    for j in range(w):
        if board[i][j] == 1:
            start |= 1 << (i * w + j)

# 첫 칸(읽는 순서로 가장 앞) 말고 더 덮는 칸들: 막대 2가지, ㄱ자 4가지
shapes = [
    [(1, 0)],
    [(0, 1)],
    [(1, 0), (0, 1)],
    [(1, 0), (1, 1)],
    [(0, 1), (1, 1)],
    [(1, 0), (1, -1)],
]


# lru_cache: 같은 값으로 다시 부르면 저장해 둔 답을 바로 돌려줘요.
# 판(filled)이 같으면 남은 방법 수도 같으니까요. 파이썬은 이렇게 해야 시간 안에 끝나요
@lru_cache(maxsize=None)
def solve(pos, single, filled):
    while pos < h * w and filled >> pos & 1:
        pos += 1
    if pos == h * w:
        return 1
    r = pos // w
    c = pos % w
    filled |= 1 << pos
    answer = 0
    if single < k:  # 한 칸 타일
        answer += solve(pos + 1, single + 1, filled)
    for shape in shapes:
        ok = True
        tile = 0
        for dr, dc in shape:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < h and 0 <= nc < w) or filled >> (nr * w + nc) & 1:
                ok = False
                break
            tile |= 1 << (nr * w + nc)
        if not ok:
            continue
        answer += solve(pos + 1, single, filled | tile)
    return answer


print(solve(0, 0, start))
