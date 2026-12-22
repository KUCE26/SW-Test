#include <stdbool.h>
#include <stdio.h>

bool isOffice[10001];
// 도로 목록: first[a] 부터 nextRoad 를 따라가요 (0 이면 끝). 양방향이라 칸이 2배
int first[10001];
int nextRoad[200001];
int to[200001];
int toll[200001];
int edgeCount = 0;
long long dist[30005];

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
struct Item {
    long long d;
    int state;
};

struct Item heap[800005];
int size = 0;

// (d, state) 순서로 x 가 y 보다 작은지
bool before(struct Item x, struct Item y) {
    if (x.d != y.d) return x.d < y.d;
    return x.state < y.state;
}

void push(long long d, int state) {
    struct Item value = {d, state};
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

void addEdge(int a, int b, int c) {
    edgeCount++;
    to[edgeCount] = b;
    toll[edgeCount] = c;
    nextRoad[edgeCount] = first[a];
    first[a] = edgeCount;
}

int main(void) {
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    for (int i = 0; i < k; i++) {
        int office;
        scanf("%d", &office);
        isOffice[office] = true;
    }
    for (int i = 0; i < m; i++) {
        int a, b, c;
        scanf("%d %d %d", &a, &b, &c);
        addEdge(a, b, c);
        addEdge(b, a, c);
    }
    // 상태 번호 = 도시 * 3 + 할인권 (0: 없음, 1: 가짐, 2: 씀)
    for (int i = 0; i < (n + 1) * 3; i++) dist[i] = -1;
    int start = 1 * 3 + (isOffice[1] ? 1 : 0);
    dist[start] = 0;
    push(0, start);
    while (size > 0) {
        long long d = heap[1].d;
        int node = heap[1].state / 3;
        int coupon = heap[1].state % 3;
        pop();
        if (d > dist[node * 3 + coupon]) continue;
        for (int i = first[node]; i != 0; i = nextRoad[i]) {
            int next = to[i];
            int price = toll[i];
            for (int use = 0; use <= 1; use++) {
                if (use == 1 && coupon != 1) continue; // 가지고 있어야 사용
                long long nd = d + (use == 1 ? price / 2 : price);
                int after = (use == 1) ? 2 : coupon;
                if (after == 0 && isOffice[next]) after = 1; // 발급소에서 받기
                int state = next * 3 + after;
                if (dist[state] == -1 || nd < dist[state]) {
                    dist[state] = nd;
                    push(nd, state);
                }
            }
        }
    }
    long long answer = -1;
    for (int c = 0; c < 3; c++) {
        long long d = dist[n * 3 + c];
        if (d != -1 && (answer == -1 || d < answer)) answer = d;
    }
    printf("%lld\n", answer);
    return 0;
}
