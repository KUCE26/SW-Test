#include <stdio.h>

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
int heap[100005];
int size = 0;

void push(int value) {
    int i = ++size;
    while (i > 1 && value < heap[i / 2]) {  // 부모보다 작으면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    int value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
    int i = 1;
    while (i * 2 <= size) {
        int child = i * 2;
        if (child < size && heap[child + 1] < heap[child]) child++;
        if (heap[child] >= value) break;
        heap[i] = heap[child];
        i = child;
    }
    heap[i] = value;
}

// 뒤에 오는 부품 목록: first[a] 부터 nextRule 을 따라가요 (0 이면 끝)
int first[100001];
int nextRule[100001];
int to[100001];
int indegree[100001];
int order[100001];

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 1; i <= m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        to[i] = b;
        nextRule[i] = first[a];
        first[a] = i;
        indegree[b]++;
    }
    // 힙에서는 번호가 작은 것이 먼저 나와요
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) push(i);
    }
    int count = 0;  // order 에 담은 부품의 수
    while (size > 0) {
        int now = heap[1];
        pop();
        order[count++] = now;
        for (int i = first[now]; i != 0; i = nextRule[i]) {
            int next = to[i];
            indegree[next]--;
            if (indegree[next] == 0) push(next);
        }
    }
    if (count < n) {
        printf("-1\n");
        return 0;
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", order[i]);
    }
    printf("\n");
    return 0;
}
