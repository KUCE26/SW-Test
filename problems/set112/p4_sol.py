import heapq

n = int(input())
blocks = list(map(int, input().split()))
heapq.heapify(blocks)  # 목록을 한 번에 힙으로 만들어요
total = 0
while len(blocks) > 1:
    first = heapq.heappop(blocks)  # 가장 작은 둘
    second = heapq.heappop(blocks)
    total += first + second
    heapq.heappush(blocks, first + second)  # 합친 블록도 다시 후보
print(total)
