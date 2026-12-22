struct Node { long long d; int v; } heap[200005];  // 배열 힙, heap[1] 이 맨 위
int size, head[100005], link[200005], to[200005], cost[200005];  // 간선 목록
long long dist[100005];
void push(long long d, int v) {
    int i = ++size;
    for (; i > 1 && d < heap[i / 2].d; i /= 2) heap[i] = heap[i / 2];
    heap[i] = (struct Node){d, v};
}
void pop(void) {
    struct Node last = heap[size--];
    int i = 1, c;
    for (; (c = i * 2) <= size; i = c) {
        if (c < size && heap[c + 1].d < heap[c].d) c++;
        if (heap[c].d >= last.d) break;
        heap[i] = heap[c];
    }
    heap[i] = last;
}
// 다익스트라: (거리, 정점) 을 작은 거리부터 꺼냄
for (int i = 1; i <= n; i++) dist[i] = -1; // -1 은 아직 모름
dist[start] = 0; push(0, start);
while (size > 0) {
    long long d = heap[1].d; int now = heap[1].v; pop();
    if (d > dist[now]) continue; // 옛 기록은 버림
    for (int i = head[now]; i != 0; i = link[i]) {
        int next = to[i];
        long long nd = d + cost[i];
        if (dist[next] == -1 || nd < dist[next]) {
            dist[next] = nd; push(nd, next);
        }
    }
}
