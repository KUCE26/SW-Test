#include <stdio.h>

// 자식 목록: head[p] 는 p 의 첫 자식, nextChild[c] 는 c 다음 형제 (0 이면 끝)
int head[10001];
int nextChild[10001];
int subSize[10001];

void dfs(int node) {
    subSize[node] = 1; // 자기 자신
    for (int next = head[node]; next != 0; next = nextChild[next]) {
        dfs(next);
        subSize[node] += subSize[next];
    }
}

int main(void) {
    int n, q;
    scanf("%d %d", &n, &q);
    for (int i = 2; i <= n; i++) {
        int p;
        scanf("%d", &p);
        nextChild[i] = head[p];
        head[p] = i;
    }
    dfs(1);
    for (int i = 0; i < q; i++) {
        int x;
        scanf("%d", &x);
        printf("%d\n", subSize[x]);
    }
    return 0;
}
