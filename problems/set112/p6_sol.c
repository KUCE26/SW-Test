#include <stdbool.h>
#include <stdio.h>

int n;
// 도로 목록: first[a] 부터 nextRoad 를 따라가요 (0 이면 끝)
int first[10001];
int nextRoad[100001];
int to[100001];
int cost[100001];
long long dist[10001];

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
struct Item {
    long long d;
    int node;
};

struct Item heap[100005];
int size = 0;

// (d, node) 순서로 x 가 y 보다 작은지
bool before(struct Item x, struct Item y) {
    if (x.d != y.d) return x.d < y.d;
    return x.node < y.node;
}

void push(long long d, int node) {
    struct Item value = {d, node};
    int i = ++size;
    while (i > 1 && before(value, heap[i / 2])) {  // 부모보다 작으면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    struct Item value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
    int i = 1;
    while (i * 2 <= size) {
        int child = i * 2;
        if (child < size && before(heap[child + 1], heap[child])) child++;
        if (!before(heap[child], value)) break;
        heap[i] = heap[child];
        i = child;
    }
    heap[i] = value;
}

long long shortest(int start, int goal) {
    for (int i = 1; i <= n; i++) dist[i] = -1;
    size = 0;
    dist[start] = 0;
    push(0, start);
    while (size > 0) {
        long long d = heap[1].d;
        int now = heap[1].node;
        pop();
        if (d > dist[now]) continue; // 옛 기록
        for (int i = first[now]; i != 0; i = nextRoad[i]) {
            int next = to[i];
            long long nd = d + cost[i];
            if (dist[next] == -1 || nd < dist[next]) {
                dist[next] = nd;
                push(nd, next);
            }
        }
    }
    return dist[goal];
}

int main(void) {
    int m, depot, store;
    scanf("%d %d %d %d", &n, &m, &depot, &store);
    for (int i = 1; i <= m; i++) {
        int a, b;
        scanf("%d %d %d", &a, &b, &cost[i]);
        to[i] = b; // 한 방향
        nextRoad[i] = first[a];
        first[a] = i;
    }
    long long go = shortest(depot, store);
    long long back = shortest(store, depot);
    if (go == -1 || back == -1) printf("-1\n");
    else printf("%lld\n", go + back);
    return 0;
}
