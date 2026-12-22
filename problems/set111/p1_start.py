n, q = map(int, input().split())
parent = [0, 0]  # 0번 칸과 1번 폴더는 부모가 없어요
if n >= 2:
    parent += list(map(int, input().split()))
for x in map(int, input().split()):
    depth = 0
    while x != 1:
        # ① 여기에 한 줄: x 를 부모 번호로 바꾸세요
        depth += 1
    print(depth)
