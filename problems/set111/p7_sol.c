#include <stdio.h>

// 이웃 목록: head[a] 부터 nextEdge 를 따라가면 a 에 달린 케이블이 차례로 나와요 (0 이면 끝)
int head[10001];
int nextEdge[20001];
int to[20001];
long long weight[20001];
int edgeCount = 0;
long long dist[10001];

void addEdge(int a, int b, long long w) {
    edgeCount++;
    to[edgeCount] = b;
    weight[edgeCount] = w;
    nextEdge[edgeCount] = head[a];
    head[a] = edgeCount;
}

void dfs(int node, int from) {
    for (int i = head[node]; i != 0; i = nextEdge[i]) {
        int next = to[i];
        if (next == from) continue; // 되돌아가지 않기
        dist[next] = dist[node] + weight[i];
        dfs(next, node);
    }
}

int farthest(int start, int n) {
    dist[start] = 0;
    dfs(start, 0);
    int best = start;
    for (int i = 1; i <= n; i++) {
        if (dist[i] > dist[best]) best = i;
    }
    return best;
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        long long w;
        scanf("%d %d %lld", &a, &b, &w);
        addEdge(a, b, w);
        addEdge(b, a, w);
    }
    int one = farthest(1, n);   // 한쪽 끝
    int two = farthest(one, n); // 반대쪽 끝
    printf("%lld\n", dist[two]);
    return 0;
}
