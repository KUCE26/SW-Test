#include <stdbool.h>

int parent[100005]; // 처음에는 parent[i] = i

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]); // 경로 압축
}

bool unite(int a, int b) {
    a = findRoot(a);
    b = findRoot(b);
    if (a == b) return false; // 이미 같은 무리
    parent[a] = b;
    return true;
}
// 트리 돌기: 자식 목록을 만들고 재귀
// p 에 자식 c 달기: nextChild[c] = head[p]; head[p] = c;  (0 은 없음)
int head[100005], nextChild[100005];
int subSize[100005];

void dfs(int node) {
    subSize[node] = 1;
    for (int next = head[node]; next != 0; next = nextChild[next]) {
        dfs(next);
        subSize[node] += subSize[next];
    }
}
